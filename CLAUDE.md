# ODL Desktop

macOS app (pywebview + vanilla JS) around `opendataloader-pdf`, which runs a bundled Java CLI.
README.md is the user guide and holds the build and release steps; ROADMAP.md holds planned phases.

## How the pieces talk

- Every public method on `backend/api.py:Api` is callable from JS as `window.pywebview.api.<name>()`.
  Long work runs on a thread and reports back through `Api._emit` (window events).
- The hybrid/OCR backend is a **separate subprocess** (`opendataloader-pdf-hybrid`, managed by
  `backend/hybrid_server.py`); its docling/torch stack is never imported in-process.
  - OCR engine, languages, Force OCR and enrichments are *startup* flags (restart to change);
    hybrid on/off and Mode are *per-run* flags passed to `convert()`.
  - The UI language picker always holds EasyOCR codes; `_ENGINE_LANG_CODES` translates them per
    engine. A new engine also goes in the allow-list in `Api.hybrid_start` (it becomes a subprocess argument).
- A Finder-launched app gets launchd's minimal PATH. Anything found on disk or spawned from the app
  goes through `_candidate_bin_dirs` / `_child_env`, never bare `shutil.which`.
- Removing a saved option means a migration in `prefs.load()` so old prefs.json files keep working.

## Packaging (py2app) — verify in the bundle

The packaged `.app` fails in ways running from source never shows. A feature that touches
packaging is done only after it runs through the bundle's own interpreter:

```bash
R="dist/ODL Desktop.app/Contents/Resources"
PYTHONHOME="$R" PYTHONPATH="$R/lib/python311.zip:$R/lib/python3.11:$R/lib/python3.11/lib-dynload:$R" \
  "dist/ODL Desktop.app/Contents/MacOS/python" -c "<exercise the feature>"
```

- `opendataloader_pdf` stays under `includes`; `packages` would drag in the whole ML stack.
- Packages that ship a native library (e.g. `pypdfium2_raw`) go under `packages`, so the dylib
  sits outside `python311.zip` where it can load.
- Build from a fresh venv with only what the app imports:
  `pip install pywebview opendataloader-pdf pypdfium2 py2app` (skip the `[hybrid]` extra).
- Any new `ui/` file is listed in `setup.py` `DATA_FILES`.

## UI

- No framework and no build step. `app.js` finds elements by `id`; restyling keeps every id.
- Styling is Hoi's design system, hoi-ds. `ui/hoi-ds.css` is a byte-exact copy of
  `~/Desktop/hoi-ds/skill/hoi-ds/assets/hoi-ds.css`: refresh it by copying, edit only `style.css`.
  Every colour, size and gap in `style.css` uses a `--hoi-*` token (dark mode depends on it).
  Square corners, compact density, no animation, yellow (`--hoi-accent`) as a background with
  `--hoi-on-accent` text. Read the hoi-ds skill before UI work.
- To see the real `app.js` run in a browser, serve `ui/` over HTTP and stub `window.pywebview.api`.

## Testing

There is no test suite. New logic gets an assert-based self-check run with `python3 -I`.
Test against real PDFs (e.g. opendataloader-pdf's `samples/pdf/`); a hand-made PDF once gave a
false result. `temp-test/` in the main checkout holds the user's private, copyrighted test books:
read from it, never commit it.

## Git

Squash-merge PRs. Releases use the title `vX.Y.Z: <summary> (#N)` and bump
`CFBundleShortVersionString` in `setup.py` to match the tag. Release assets are arm64-only and
named `ODL-Desktop-macOS-arm64.zip`.
