# Changelog

## 4.7

Tested against a "19 ways to break an app" checklist ([docs/BREAK-IT-CHECKLIST.md](docs/BREAK-IT-CHECKLIST.md)).

### Fixed
- **Back button and phone back gesture:**
  - Back now closes the open dialog, then the tool, then returns to the home page, asking first if there are unsaved changes. Before, it left the site.
  - During a running job (OCR, conversion), Back stays on the page and says "Still working", and closing the tab asks first.
- **Works offline after reload:** the site keeps an offline copy of itself (`sw.js`, network first, so updates still arrive at once). It now reopens without a connection, and on a weak signal repeat visits open from the saved copy after 4 s at most. Your PDFs are never stored in it.
- **OCR while offline:** now says you're offline and that it needs a one-time 7 MB download, instead of telling you to "upload the ocr folder".
- **Pressing Save twice:** gives one file, not a second `name (1).pdf`.
- **Slow first load:**
  - The Open button shows "LOADING…" until it works, instead of doing nothing when tapped.
  - A file dropped before the app has loaded is no longer opened by the browser in place of the site.
- **Very narrow screens (foldable cover screens, 280 px):** the viewer's search bar and the watermark angle buttons no longer push the page sideways.

## 4.6

### New
- **PDF → PowerPoint: real shapes and tables (still beta).**
  - Boxes, lines (solid or dashed) and circles with a plain colour (transparency included) become PowerPoint shapes at the same spot, size, colour and line width, instead of part of the background picture.
  - Tables drawn with a ruled grid become **PowerPoint tables**: the text goes into its cells (with its font, size, colour and alignment), merged cells are kept (a missing rule between cells merges them), and so are border widths and colours and cell shading.
  - Shapes and photos are stacked in the same order as on the page.
  - Kept in the background picture, so the slide still looks right: gradients, curves, shapes with holes, drawings made of many tiny pieces, and anything that a picture or gradient is drawn on top of.

## 4.5

### New
- **PDF → PowerPoint, rebuilt (still beta).** It now works in two steps:
  1. **Scanned pages are read first.** Pages with a picture and no text are read with OCR into a temporary copy (your document isn't changed), so their text becomes editable too. A checkbox turns this off.
  2. **Each slide is built in layers, page by page,** with every object where it was on the page: the page background at the back, **photos, logos and charts as separate pictures** you can move or resize, and **text as editable text boxes**. A paragraph or a list is now one text box instead of one box per line, with its original line breaks, bullets and hanging indents, so the slide doesn't get rearranged. Links stay clickable. Text from scans is sized to span the same width as on the page and fit its column.
- The progress box says which step it is on (step 1 of 2: reading scanned pages; step 2 of 2: building slide N).

### Improved
- **OCR finds the page layout** (columns, captions, side notes) the way Tesseract itself does, instead of reading the page as one block. Lines in side-by-side columns are no longer joined, so text copied from an OCR'd page follows the columns.
- **OCR's invisible text** now uses one size and one baseline per line, so selecting text on an OCR'd page highlights even lines. Stray single marks that OCR wasn't sure about are left out.
- PDF → Word: text on scanned pages is rubbed out of the background picture more cleanly.

## 4.4.1

### Changed
- **PDF → PowerPoint** and **PowerPoint → PDF** are now labelled **Beta** (on the tool cards, in the sidebar and in their panels, with a short note on what to expect) while they are being reworked.

### Fixed
- Dropping a PDF together with other files (an image, a Word or PowerPoint file) opened the PDF and skipped the rest without saying so. PDF44LL now tells you which files were skipped and how to open them.
- OCR said "5 pages already had text and was skipped"; it now says "were" for more than one page.
- The home page title was replaced by "PDF44LL — Robotic PDF Tools" as soon as the page loaded, so search engines that run scripts didn't see the real title. The page now keeps its own title while no document is open. The title and description are also shorter (60 and 139 characters), so search results show them in full.

## 4.4

Reliability for heavy, long sessions, based on a load test (45 minutes of nonstop use, about 1,400 actions, plus 135 MB files, OCR and several tabs at once).

### New
- **Crash recovery.** While a document has unexported changes, a copy is kept in this browser's own storage (IndexedDB, never sent anywhere). If the tab or browser closes before you export, the home page offers **Restore it** or **Delete it**. The copy is deleted when you export, discard your changes or open a clean document, and after 7 days. A tab that is still open with its work is never offered to another tab.
- **System notes** on the home page: big files, undo, crash safety, one heavy job at a time, slower devices, and a download link to run PDF44LL offline if the site is unavailable. A matching FAQ entry ("What if my PDF is very large?").
- **Live notes while working:** after about 8 seconds the progress box says a big job can take a few minutes; it also says when PDF44LL is busy in another tab (which makes both slower).
- **Big-file note** when you open a PDF over 100 MB (40 MB on phones and low-memory devices).

### Fixed
- **Big files could make the tab run out of memory.** Every undo step kept a full copy of the file (up to 25 copies), so a 135 MB PDF grew by about 180 MB per edit. Undo now has a memory budget as well (about 384 MB on computers, about 144 MB on phones): big files keep fewer steps, and you're told when that happens. Small files still get 25 steps. In the same test, memory after 8 edits went from 2.7 GB and climbing to 2.1 GB and level.
- Running out of memory now shows a clear message with what to do, instead of a technical error.

## 4.3

### New
- **Search visibility (SEO).** A clearer page title and description, a share preview image, structured data, a readable "about" and FAQ section on the home page, `sitemap.xml` and `robots.txt`.
- **18 landing pages**, one per popular task (for example `compress-pdf/`, `merge-pdf/`, `pdf-to-word/`, `ocr-pdf/`). Each has its own title, steps, honest limits and FAQ, and a button that opens that tool in the app.
- Links like `?tool=compress` start the matching tool as soon as you open a PDF.

## 4.2

### New
- **Buy me a coffee**: an optional tip button in the home footer that shows a payment QR. Nothing is sent anywhere.

## 4.1

### New
- **OCR · Read scans** (Convert group): recognizes the text in scanned pages (English) and adds it as an invisible layer. The pages look exactly the same, but the document becomes searchable and its text can be selected, copied and extracted. Choose the pages and the quality (200 or 300 dpi), skip pages that already have text, and see the result before applying. Works on rotated and cropped pages. Undo works. The engine (Tesseract.js) runs on your device and loads from the new `ocr/` folder only when you use OCR.

## 4.0

### New
- **PDF → Word.** Converts the PDF to an editable Word document (.docx). Text becomes real paragraphs with their fonts, sizes, colours, bold/italic/underline, alignment, indents, line spacing and spacing between paragraphs. It also keeps:
  - headings (Heading 1–3, from the larger type);
  - bulleted and numbered lines;
  - two- and three-column pages, as Word columns;
  - links, and superscripts/subscripts;
  - repeated headers and footers, with the page number as a field;
  - pages of different sizes.

  Photos and charts become pictures in the text. Boxes, shading and table lines become pictures behind the text. Forms, tables and sidebar layouts keep each line of text in place. Scanned pages with OCR keep the scan as a picture behind editable text. There are three options: **Editable text**, **Exact layout** (every line stays where it is) and **Pictures only** (an exact, non-editable copy). Works with read-only (password-protected) files.
- **Word → PDF.** Converts .docx (also .docm, .dotx) to PDF in the browser, with a preview of the first page. It has its own layout engine, which handles:
  - paragraph and character styles, themes and theme fonts;
  - sections with different page sizes, margins and columns;
  - headers/footers (first page, odd/even) and page number fields;
  - numbered and bulleted lists, footnotes and endnotes;
  - tables (table styles, merged cells, repeated header rows, rows split across pages);
  - tab stops with leaders, paragraph borders and shading, page borders;
  - inline and floating pictures, shapes, text boxes and charts, with text wrapping;
  - legacy form checkboxes.

  The PDF's text can be searched and selected, and hyperlinks stay clickable.
- Dropping or opening a .docx file goes straight to Word → PDF. Old .doc files and password-protected documents get a clear message.
- **Sort A → Z** in Combine files: one click orders the files by name (ignores capitals; numbers in order, so "report 2" comes before "report 10").

### Fixed
- PDF → PowerPoint dropped short pieces of text such as commas and other punctuation that came straight after a word.
- The footer showed version 2.0.

## 3.1

### New
- **PDF Slimmer** (Convert group): make a PDF smaller with Light (lossless repack, removes unused data), Medium (shrinks large images, text stays selectable) or Strong (pages become pictures). Shows the before and after size and lets you apply or discard. Undo works.

## 3.0

### New
- **PDF → PowerPoint.** Turns pages into slides in a .pptx file. Choose **Editable text** (text becomes text boxes with the original font, size, colour, bold and italic, over a picture of the rest of the page) or **Pictures only** (each slide looks exactly like the page). Works with rotated and cropped pages, pages of mixed sizes, and read-only (password-protected) files. Invisible OCR text in scanned PDFs is left out, so it doesn't cover the scan.
- **PowerPoint → PDF.** Converts .pptx (also .ppsx, .potx, .pptm) to PDF right in the browser, with a preview of the first slide. Handles themes, slide masters and layouts, backgrounds (solid, gradient, picture, texture), all 187 standard PowerPoint shapes and custom shapes, pictures with cropping, text with wrapping, autofit, bullets and numbering, tables (including the default table style), groups, SmartArt, common charts, and hidden slides (optional). The PDF's text can be searched and selected.
- Dropping or opening a .pptx file goes straight to PowerPoint → PDF. Old .ppt files and other office formats get a clear message instead of "That isn't a PDF file".


## 2.0

### Fixed
- **Edits could silently disappear.** After the first edit, later changes to the same page (for example a watermark followed by page numbers) were missing from the exported file. Every edit is now kept.
- Organizing pages (rotate, move, clone, delete) rebuilt the whole file and threw away the document title, author and form fields. Pages are now rearranged in place, so these are kept.
- Watermarks, page numbers, headers, footers and added text were sideways or off the page on rotated pages, and misplaced on cropped pages. They now appear upright, where you expect them.
- The watermark wasn't centred when drawn at an angle.
- Combine and the other "no document needed" tools did nothing when started from the home page.
- The thumbnail sidebar showed empty boxes.
- Undo history carried over into the next file you opened.
- Pressing Esc in a tool panel left a blank screen.
- Ctrl+Z inside a text box undid a document edit instead of the typing.
- The `{title}` token in headers and footers wasn't replaced.
- Properties always reported PDF version 1.7 and showed "Invalid Date" for dates.
- Delete and Clone reported "0 pages" in their messages.
- The page number in the toolbar lagged behind while scrolling.
- Password-protected files failed to open. They now ask for the password and open read-only.
- Characters the built-in fonts can't draw (emoji and so on) failed silently. You now get a clear message and nothing changes.
- Opening `index.html` directly from disk didn't render PDFs.
- Images inside scanned PDFs that use JPEG 2000 or JBIG2 compression were blank, and Chinese/Japanese/Korean text in non-embedded fonts was missing. The decoders now ship in the `pdfjs/` folder.
- Phone photos with an EXIF rotation came out sideways and squashed in Images → PDF.
- Esc didn't close a tool panel when the cursor was in one of its fields.
- The page previews in tool panels overflowed the screen on phones.
- Flatten failed with "Could not find page for PDFRef" after a page holding a form field had been deleted. Deleting pages now also removes the form fields that were on them, and Flatten copes with files where this happened elsewhere.
- Flattening left the old form fields attached to the page, so other PDF readers could still show live fields on top of the flattened text. They are now removed.

### New
- Images → PDF (JPG, PNG, WebP, GIF, with page size, orientation and margin options)
- Sign / add image: draw a signature or upload an image, then click on the page to place it
- Flatten form fields
- Strip all metadata (privacy)
- Delete pages and Rotate pages by page range
- Drag-and-drop reordering in Organize, plus hover buttons to rotate or delete one page
- Selectable text in the viewer, and search that highlights every match with next and previous buttons
- Live previews for watermark, crop, add text and add image
- Click-to-place positioning for text and images
- Page ranges everywhere (`1-3, 5, 8-`, `odd`, `even`), with live validation
- Split shows the resulting files before you download
- Combine: reorder files, remove files, include the open document
- Page numbers: formats like "Page 1 of 9", outside-edge numbering for books, skipping a cover page
- Header and footer: left, centre and right slots, plus `{file}` and `{title}` tokens
- Fit-page zoom, Ctrl+wheel zoom, and keyboard navigation (press `?` for the list)
- Undo and redo buttons in the top bar, plus an "unsaved" indicator and a warning before closing with unsaved changes
- A progress indicator for long operations
- Accessibility: keyboard-reachable tool cards, labelled buttons and support for reduced motion
