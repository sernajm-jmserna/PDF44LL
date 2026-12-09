# Third-party notices

PDF44LL embeds the following open-source libraries inside `index.html`, and ships files from the PDF.js distribution in the `pdfjs/` folder (see the end of this file).

## pdf-lib 1.17.1 — MIT License
Source: https://github.com/Hopding/pdf-lib

Copyright (c) pdf-lib authors

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## PDF.js 6.3.289 — Apache License 2.0
Source: https://github.com/mozilla/pdf.js

Copyright Mozilla Foundation

Licensed under the Apache License, Version 2.0 (the "License"); you may not use this software except in compliance with the License. You may obtain a copy of the License at

http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

## Files in `pdfjs/` (from pdfjs-dist 6.3.289)
Each folder contains the original license files. In summary:

| Folder / file | What it is | License |
|---|---|---|
| `pdfjs/LICENSE_PDFJS` | PDF.js | Apache License 2.0 (Mozilla Foundation) |
| `pdfjs/cmaps/` | Character maps for Chinese, Japanese and Korean text | BSD-style (Adobe), see `cmaps/LICENSE` |
| `pdfjs/standard_fonts/` | Foxit fonts and Liberation Sans, used when a PDF doesn't embed its fonts | `LICENSE_FOXIT` (BSD-style, PDFium Authors), `LICENSE_LIBERATION` |
| `pdfjs/wasm/openjpeg*` | JPEG 2000 image decoder | BSD 2-Clause (OpenJPEG; Mozilla Foundation), see `LICENSE_OPENJPEG`, `LICENSE_PDFJS_OPENJPEG` |
| `pdfjs/wasm/jbig2*` | JBIG2 image decoder | BSD-style (PDFium Authors) and Apache 2.0, see `LICENSE_JBIG2`, `LICENSE_PDFJS_JBIG2` |
| `pdfjs/wasm/qcms_bg.wasm` | ICC colour management | MIT, see `LICENSE_QCMS`, `LICENSE_PDFJS_QCMS` |
| `pdfjs/iccs/` | CMYK colour profile | CC0 1.0, see `iccs/LICENSE` |
