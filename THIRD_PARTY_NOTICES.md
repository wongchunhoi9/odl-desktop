# Third-party notices

ODL Desktop is an unofficial, unaffiliated wrapper UI. It depends on and redistributes the
[`opendataloader-pdf`](https://pypi.org/project/opendataloader-pdf/) Python package (bundled into
the packaged `.app` by `setup.py`), reproduced here per the terms of Apache License 2.0 §4.

The full license text is at [THIRD_PARTY_LICENSE.txt](THIRD_PARTY_LICENSE.txt) (a copy of
`opendataloader-pdf`'s own `LICENSE`, fetched from its GitHub repo).

## NOTICE (reproduced from opendataloader-pdf)

```
OpenDataLoader PDF
Copyright 2025-2026 Hancom, Inc.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.

This product includes 'OpenDataLoader PDF' distributed under the Apache
License 2.0, along with various third-party software components. For the
complete source code and detailed copyright notices and license information
for each third-party component, please visit:

    https://github.com/opendataloader-project/opendataloader-pdf
```

## Trademarks

Apache License 2.0 covers `opendataloader-pdf`'s source code — it does **not** grant any rights to
the OpenDataLoader name, logo, or other trademarks (License §6). ODL Desktop's own icon and UI
therefore use original artwork, not OpenDataLoader's marks. This project is not endorsed by or
affiliated with the OpenDataLoader project or Hancom, Inc.

## pypdfium2 and PDFium

File-list thumbnails are rendered with [`pypdfium2`](https://github.com/pypdfium2-team/pypdfium2)
(licensed Apache-2.0 or BSD-3-Clause, at your option), which bundles Google's
[PDFium](https://pdfium.googlesource.com/pdfium/) library (BSD-3-Clause, plus the licenses of its
own third-party components). Both are redistributed inside the packaged `.app`; their full license
texts ship in the `pypdfium2` package's `LICENSES/` folder.
