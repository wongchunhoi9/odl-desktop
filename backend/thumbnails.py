"""Render PDF pages to PNG data URLs: small covers for the file list, larger pages for the preview."""

import base64
import struct
import threading
import zlib
from functools import lru_cache
from pathlib import Path
from typing import Optional

import pypdfium2 as pdfium

THUMB_WIDTH = 96     # px rendered; shown at half size so it stays sharp on Retina
PREVIEW_WIDTH = 1000  # px rendered for the one-page preview (shown at ~500px)

# pdfium is not thread-safe, and pywebview runs each API call on its own thread.
_lock = threading.Lock()


def _png(width: int, height: int, stride: int, rgb: bytes) -> bytes:
    """Minimal PNG encoder for 8-bit RGB rows (avoids pulling in Pillow)."""
    rows = b"".join(b"\x00" + rgb[y * stride: y * stride + width * 3] for y in range(height))

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(rows))
            + chunk(b"IEND", b""))


def _file_key(path: str) -> Optional[tuple]:
    """(resolved path, mtime) so an edited file isn't served from cache; None if it isn't a file."""
    p = Path(path)
    try:
        return (str(p.resolve()), p.stat().st_mtime_ns) if p.is_file() else None
    except OSError:
        return None


# Bounded: previews are up to ~450KB each, so 64 entries caps this near 30MB.
@lru_cache(maxsize=64)
def _render_cached(resolved: str, _mtime: int, page: int, width: int) -> Optional[str]:
    with _lock:
        try:
            pdf = pdfium.PdfDocument(resolved)
            try:
                pdf_page = pdf[page]
                bitmap = pdf_page.render(scale=width / pdf_page.get_width(), rev_byteorder=True)
                png = _png(bitmap.width, bitmap.height, bitmap.stride, bytes(bitmap.buffer))
            finally:
                pdf.close()
        except Exception:  # pdfium raises its own error types for bad files; any failure = no image
            return None
    return "data:image/png;base64," + base64.b64encode(png).decode()


def render(path: str, page: int = 0, width: int = THUMB_WIDTH) -> Optional[str]:
    """PNG data URL of one page (0-based), or None for folders, bad pages and unreadable PDFs."""
    key = _file_key(path)
    return _render_cached(*key, page, width) if key and page >= 0 else None


@lru_cache(maxsize=256)
def _page_count_cached(resolved: str, _mtime: int) -> int:
    with _lock:
        try:
            pdf = pdfium.PdfDocument(resolved)
            try:
                return len(pdf)
            finally:
                pdf.close()
        except Exception:
            return 0


def page_count(path: str) -> int:
    """Number of pages, or 0 for folders and unreadable/encrypted PDFs."""
    key = _file_key(path)
    return _page_count_cached(*key) if key else 0
