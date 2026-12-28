# PDF44LL — Robotic PDF Tools

A free PDF toolbox that runs entirely in your browser. No uploads, no account, no tracking. Your files never leave your device.

**Open the website:** https://sernajm-jmserna.github.io/PDF44LL/

## How to use
1. Open [the website](https://sernajm-jmserna.github.io/PDF44LL/) in Chrome, Edge, Firefox or Safari.
2. Click **INITIALIZE · OPEN PDF**, or drop files anywhere on the page:
   - one PDF opens it,
   - several PDFs open **Combine**,
   - images (JPG, PNG, WebP…) open **Images → PDF**,
   - a Word document (.docx) opens **Word → PDF**,
   - a PowerPoint file (.pptx) opens **PowerPoint → PDF**.
3. Pick a tool from the left sidebar, then click **EXPORT** (or press Ctrl+S) to download the result.

Every edit can be undone with Ctrl+Z and redone with Ctrl+Y. Press **?** in the editor to see all keyboard shortcuts.

## Tools
- **View:** continuous viewer, zoom (buttons or Ctrl+wheel), fit width or fit page, thumbnails, selectable text, search with highlighted matches
- **Pages:** organize (drag to reorder, rotate, clone, delete, insert blank), combine (reorder with ▲ ▼, or **Sort A → Z** by file name, with numbers in order: 2 before 10), split (every N pages, one per page, custom ranges), extract, delete, rotate, insert blank pages, reverse order, crop with live preview
- **Convert:** PDF → Word (.docx, with editable text), Word → PDF, PDF → PowerPoint (.pptx, built in layers: editable text, real shapes and tables, movable pictures, scanned pages read with OCR; beta), PowerPoint → PDF (beta), images → PDF, PDF → PNG or JPEG images (several pages download as a ZIP), extract text, **OCR** (read scanned pages, English, adds a searchable invisible text layer), **PDF Slimmer** (Light: lossless repack; Medium: shrink large images, text stays selectable; Strong: pages become pictures, smallest file; you see the new size before applying, and undo works)
- **Edit:** watermark (with preview), page numbers, header and footer, add text (click to place), sign or add an image (draw a signature or upload one), flatten form fields
- **Info:** edit document info, strip all metadata, properties

### PDF ⇄ Word
- **PDF → Word** reads each page and rebuilds it as a normal Word document. Text becomes paragraphs you can edit, keeping the font, size, colour, bold, italic, underline, alignment, indents and line spacing. Large type becomes Heading 1–3, so the document gets a navigation pane outline. It also keeps:
  - bulleted and numbered lines, with hanging indents;
  - two- and three-column layouts, as real Word columns;
  - links;
  - superscripts and subscripts;
  - a header and footer repeated on every page (a changing page number becomes a page-number field).

  Photos and drawn charts become pictures in the text. Boxes, shading and table lines are kept as pictures behind the text, so the page still looks the same. Pages that are mostly a form, a table or a sidebar layout keep each line of text in place, in a small text frame you can edit.

  There are three options:
  - **Editable text** (the default) builds flowing paragraphs, as described above.
  - **Exact layout** keeps every line in place on every page. Use it for forms, flyers and other designed pages.
  - **Pictures only** gives an exact copy of each page, but its text can't be edited.

  Scanned pages with a text layer from OCR keep the scan as a picture, with the recognised words moved off it into editable text.
- **Word → PDF** lays out the .docx and draws it right in the browser. Word itself isn't needed, and nothing is uploaded. It handles:
  - styles, themes and fonts, with page, column and section breaks;
  - headers and footers (first-page and odd/even too) and page numbers;
  - lists and numbering, footnotes and endnotes;
  - tables, including table styles, merged cells, repeated header rows and rows split across pages;
  - tab stops with leaders, borders and shading;
  - pictures, shapes and text boxes, inline or floating with text wrapping;
  - charts, hyperlinks and multi-column sections.

  The PDF's text can be searched and selected, and links stay clickable.

Page ranges accept `1-3, 5, 8-`, `odd`, `even` or `last`. A blank range means all pages.

## Known limitations
- Password-protected PDFs open after you enter the password, but only for viewing, searching and exporting images or text. They can't be edited.
- Text is added with the standard PDF fonts, which only cover Latin characters (no emoji, Cyrillic, Greek, Chinese and so on).
- Combining keeps page content and links, but not bookmarks or fillable form fields.
- Signatures are visual (an image on the page), not cryptographic digital signatures.
- Scanned PDFs have no text layer until you run **OCR**. OCR reads English only, expects upright pages (sideways scans aren't turned automatically) and is less accurate on handwriting, small print and poor scans. The recognized text is invisible and in the standard Latin font, so accents are kept only where that font has them.
- PDF Slimmer: Medium only touches plain RGB/gray JPEG and Flate images (others are left alone), and Strong removes selectable text, links and form fields. If a setting can't make the file smaller, nothing is changed.
- Everything runs on your own device, so very large PDFs (about 100 MB or more, or 40 MB on phones) can be slow, and running heavy jobs in several tabs at once makes each slower. PDF44LL shows a note when you open a big file, when a job takes long, and when another tab is busy.
- Undo keeps up to 25 steps, but fewer for big files (it has a memory budget of about 384 MB on computers and 144 MB on phones), so the browser doesn't run out of memory.
- **PDF → PowerPoint (beta):** works in two steps. First, pages that are scans (a picture and no text) are read with OCR into a temporary copy (English; you can switch this off). Then each page becomes a slide, one page at a time, built in layers at the same positions as on the page: the page background at the back; boxes, lines and circles with a plain colour as PowerPoint shapes; tables with ruled grids as PowerPoint tables (merged cells, borders and shading kept; tables with only horizontal rules stay lines and text boxes); photos, logos and charts as separate pictures you can move, stacked in the page's order; and the text as editable text boxes on top (a paragraph or a list is one box and keeps its original line breaks, so nothing reflows or moves). Gradients, curves, shapes with holes, detailed drawings (many tiny pieces) and anything drawn underneath something that stays a picture remain part of the background picture. Justified text comes out left-aligned; underlines are drawn as lines. Table cells wrap text, so a font much wider than the original can make a row taller. Rotated text and text drawn as outlines stay in the picture. Fonts are matched by name, so if a font isn't installed PowerPoint substitutes one and lines can come out slightly wider or narrower. Text read from scans is sized to span the same width as on the page, and OCR can make mistakes. **Pictures only** makes each slide a single picture of the page.
- **PowerPoint → PDF:** slides are drawn by PDF44LL itself (PowerPoint isn't needed), as a high-resolution picture per page with invisible text on top for search and selection. Searchable text covers Western European characters only. Animations, transitions, video, 3D effects and WordArt effects aren't reproduced. Images in EMF/WMF/TIFF format (often found in decks pasted from Excel or Visio) can't be drawn by browsers and are left blank. Charts support the common types (bar, column, line, area, pie, doughnut, scatter). Fonts the presentation uses must be installed on your computer to look identical; otherwise a similar font is used. Old binary `.ppt` files aren't supported; save them as `.pptx` first.

- **PDF → Word:** a PDF stores where each letter goes, not paragraphs or tables, so PDF44LL works the structure out from the layout. Simple documents (reports, letters, papers, books) come out cleanly. Complex layouts may need some tidying, or the **Exact layout** option:
  - Tables become tab-aligned lines over a picture of the table's lines, not Word tables.
  - Text inside charts and diagrams stays part of the picture.
  - Bullets drawn as graphics stay as small pictures.
  - Forms lose their fields.

  Fonts are matched by name (embedded TeX fonts map to Times New Roman, Arial or Courier New). If a font isn't installed, Word substitutes a similar one, so lines and pages can break slightly differently. Rotated text and text drawn as outlines stay in the pictures. Scanned pages without a text layer come across as pictures; run **OCR** first to get editable text. PDFs made by Word → PDF and PowerPoint → PDF are treated like scans with OCR, because their pages are pictures with invisible text.
- **Word → PDF:**
  - Fonts must be installed on your computer to match Word exactly; otherwise a similar font is used and line or page breaks can shift.
  - Tracked changes are shown as accepted.
  - Comments, form-field shading and macros aren't shown, and equations are drawn as plain text.
  - WordArt effects, SmartArt layouts that aren't saved with a drawing, and EMF/WMF/TIFF pictures (common in documents pasted from Visio or older Office) can't be drawn and are left blank.
  - Searchable text covers Western European characters only.
  - Old binary `.doc` files and password-protected documents aren't supported; save them as `.docx` (without a password) first.

## Privacy
All processing happens locally in your browser. Your files are never sent anywhere, and there are no analytics or telemetry. While a document has unexported changes, PDF44LL keeps a copy in your browser's own storage (IndexedDB) so it can offer to restore it if the tab or browser closes unexpectedly. That copy never leaves your device and is deleted when you export, discard your changes or open a clean document, or after 7 days. The only network requests are for the page itself and, when needed, the decoder files in `pdfjs/` (for some scanned or non-Latin documents) and the OCR engine in `ocr/` (when you use OCR), all from the same site. To work offline, the site keeps a copy of those site files in the browser (a service worker, `sw.js`); your PDFs are never part of it.

## Run it yourself
Upload `index.html`, `sw.js` **and the `pdfjs` and `ocr` folders** to any static web server (GitHub Pages, Netlify, Cloudflare Pages).

- `index.html` is the app itself, with pdf-lib and PDF.js built in.
- `sw.js` keeps an offline copy of the site in the browser. It always asks the network first, so updates arrive at once. It's optional: without it everything works, but not after a reload while offline.
- `ocr/` holds the OCR engine (Tesseract.js, WebAssembly) and the English language data. It loads only when you use OCR, and it needs the site to be served over the web (OCR doesn't work from a file on disk).
- `pdfjs/` holds decoders and data that PDF.js loads only when a document needs them: JPEG 2000 and JBIG2 images (common in scanned documents), Chinese/Japanese/Korean character maps, standard fonts and CMYK colour. They come from your own site, never from a third party. Without the folder, most PDFs still work, but those documents show blank images or missing text.

- Landing pages (`compress-pdf/`, `merge-pdf/`, ...), `sitemap.xml`, `robots.txt` and `og-image.png` are for search engines and link previews. The pages are generated: edit `scripts/build-seo-pages.py` and run `python3 scripts/build-seo-pages.py` to rebuild them. If you host somewhere other than GitHub Pages, change `BASE` at the top of that script first.

You can also open `index.html` straight from your disk by double-clicking it. Everything works except the extras in `pdfjs/` and OCR (browsers block those for local files), and rendering is a little slower.

## Testing
Before each release, PDF44LL is checked against the [break-it checklist](docs/BREAK-IT-CHECKLIST.md): back button, offline, slow network, double taps, empty and huge inputs, emoji and Arabic, time zones, foldables, two tabs and more.

## Credits and licenses
Built with [pdf-lib](https://github.com/Hopding/pdf-lib) (MIT), [PDF.js](https://github.com/mozilla/pdf.js) by Mozilla (Apache-2.0), [fflate](https://github.com/101arrowz/fflate) (MIT), all embedded in `index.html`, and [Tesseract.js](https://github.com/naptha/tesseract.js) (Apache-2.0, in `ocr/`), plus the preset shape geometry from the ECMA-376 (Office Open XML) standard. The `pdfjs/` folder contains files from the pdfjs-dist 6.3.289 package (OpenJPEG, PDFium, QCMS, Foxit and Liberation fonts and others); each folder includes its license files. Full notices are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
