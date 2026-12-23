# PDF44LL — Robotic PDF Tools

A free PDF toolbox that runs entirely in your browser. No uploads, no account, no tracking. Your files never leave your device.

**Open the website:** https://YOUR-USERNAME.github.io/YOUR-REPO/  (replace with your GitHub Pages address)

## How to use
1. Open the website in Chrome, Edge, Firefox or Safari.
2. Click **INITIALIZE · OPEN PDF**, or drop files anywhere on the page:
   - one PDF opens it,
   - several PDFs open **Combine**,
   - images (JPG, PNG, WebP…) open **Images → PDF**,
   - a PowerPoint file (.pptx) opens **PowerPoint → PDF**.
3. Pick a tool from the left sidebar, then click **EXPORT** (or press Ctrl+S) to download the result.

Every edit can be undone with Ctrl+Z and redone with Ctrl+Y. Press **?** in the editor to see all keyboard shortcuts.

## Tools
- **View:** continuous viewer, zoom (buttons or Ctrl+wheel), fit width or fit page, thumbnails, selectable text, search with highlighted matches
- **Pages:** organize (drag to reorder, rotate, clone, delete, insert blank), combine, split (every N pages, one per page, custom ranges), extract, delete, rotate, insert blank pages, reverse order, crop with live preview
- **Convert:** PDF → PowerPoint (.pptx, with editable text), PowerPoint → PDF, images → PDF, PDF → PNG or JPEG images (several pages download as a ZIP), extract text, **OCR** (read scanned pages, English, adds a searchable invisible text layer), **PDF Slimmer** (Light: lossless repack; Medium: shrink large images, text stays selectable; Strong: pages become pictures, smallest file; you see the new size before applying, and undo works)
- **Edit:** watermark (with preview), page numbers, header and footer, add text (click to place), sign or add an image (draw a signature or upload one), flatten form fields
- **Info:** edit document info, strip all metadata, properties

Page ranges accept `1-3, 5, 8-`, `odd`, `even` or `last`. A blank range means all pages.

## Known limitations
- Password-protected PDFs open after you enter the password, but only for viewing, searching and exporting images or text. They can't be edited.
- Text is added with the standard PDF fonts, which only cover Latin characters (no emoji, Cyrillic, Greek, Chinese and so on).
- Combining keeps page content and links, but not bookmarks or fillable form fields.
- Signatures are visual (an image on the page), not cryptographic digital signatures.
- Scanned PDFs have no text layer until you run **OCR**. OCR reads English only, expects upright pages (sideways scans aren't turned automatically) and is less accurate on handwriting, small print and poor scans. The recognized text is invisible and in the standard Latin font, so accents are kept only where that font has them.
- PDF Slimmer: Medium only touches plain RGB/gray JPEG and Flate images (others are left alone), and Strong removes selectable text, links and form fields. If a setting can't make the file smaller, nothing is changed.
- Very large or scanned PDFs may be slow on older phones.
- **PDF → PowerPoint:** each slide is a picture of the page with the text laid on top as editable text boxes, one per line. Images, shapes and tables come across as part of the picture, not as separate objects you can edit. Rotated text, text drawn as outlines and scanned text stay in the picture. Fonts are matched by name, so if a font isn't installed PowerPoint substitutes one and lines can come out slightly wider or narrower.
- **PowerPoint → PDF:** slides are drawn by PDF44LL itself (PowerPoint isn't needed), as a high-resolution picture per page with invisible text on top for search and selection. Searchable text covers Western European characters only. Animations, transitions, video, 3D effects and WordArt effects aren't reproduced. Images in EMF/WMF/TIFF format (often found in decks pasted from Excel or Visio) can't be drawn by browsers and are left blank. Charts support the common types (bar, column, line, area, pie, doughnut, scatter). Fonts the presentation uses must be installed on your computer to look identical; otherwise a similar font is used. Old binary `.ppt` files aren't supported; save them as `.pptx` first.

## Privacy
All processing happens locally in your browser. Your files are never sent anywhere, and there are no analytics or telemetry. The only network requests are for the page itself and, when a document needs them, the decoder files in `pdfjs/` from the same site.

## Run it yourself
Upload `index.html` **and the `pdfjs` and `ocr` folders** to any static web server (GitHub Pages, Netlify, Cloudflare Pages).

- `index.html` is the app itself, with pdf-lib and PDF.js built in.
- `ocr/` holds the OCR engine (Tesseract.js, WebAssembly) and the English language data. It loads only when you use OCR, and it needs the site to be served over the web (OCR doesn't work from a file on disk).
- `pdfjs/` holds decoders and data that PDF.js loads only when a document needs them: JPEG 2000 and JBIG2 images (common in scanned documents), Chinese/Japanese/Korean character maps, standard fonts and CMYK colour. They come from your own site, never from a third party. Without the folder, most PDFs still work, but those documents show blank images or missing text.

You can also open `index.html` straight from your disk by double-clicking it. Everything works except the extras in `pdfjs/` (browsers block those for local files), and rendering is a little slower.

## Credits and licenses
Built with [pdf-lib](https://github.com/Hopding/pdf-lib) (MIT), [PDF.js](https://github.com/mozilla/pdf.js) by Mozilla (Apache-2.0) [fflate](https://github.com/101arrowz/fflate) (MIT), all embedded in `index.html`, and [Tesseract.js](https://github.com/naptha/tesseract.js) (Apache-2.0, in `ocr/`), plus the preset shape geometry from the ECMA-376 (Office Open XML) standard. The `pdfjs/` folder contains files from the pdfjs-dist 6.3.289 package (OpenJPEG, PDFium, QCMS, Foxit and Liberation fonts and others); each folder includes its license files. Full notices are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
