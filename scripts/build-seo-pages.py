#!/usr/bin/env python3
"""Builds the static landing pages (one per popular PDF task), sitemap.xml and robots.txt.

Run from the repo root:  python3 scripts/build-seo-pages.py
Each page is plain HTML (fast, crawlable) with its own title, description, FAQ and structured data,
and a button that opens the matching tool in the app (index.html?tool=<id>).
"""
import html, json, os, datetime

BASE = "https://sernajm-jmserna.github.io/PDF44LL/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = datetime.date.today().isoformat()

# slug, tool id, short name (link text), title, description, h1, lead, steps, points, limits, faq
PAGES = [
 dict(slug="compress-pdf", tool="compress", name="Compress PDF",
  title="Compress PDF Free Online – Reduce PDF File Size (No Upload)",
  desc="Make a PDF smaller for free. Three levels: lossless repack, smaller images, or smallest file. Runs in your browser, so your file is never uploaded.",
  h1="Compress PDF online, free and private",
  lead="Shrink a PDF to email it, upload it to a form or save space. PDF Slimmer works inside your browser, so the file never leaves your device, and it shows you the new size before anything changes.",
  steps=["Click <strong>Open PDF Slimmer</strong> and choose your PDF.", "Pick <strong>Light</strong> (no quality loss), <strong>Medium</strong> (shrinks big images) or <strong>Strong</strong> (smallest file).", "Check the before and after size, then press <strong>Apply</strong> and <strong>Export</strong>."],
  points=["Light repacks the file and removes unused data. Text and images stay identical.", "Medium shrinks large images to about 1600 px, so text stays sharp and selectable. It works best on scans and photo-heavy files.", "Strong turns each page into a picture for the smallest file. Use it when size matters more than selectable text."],
  limits="If a setting can't make your file any smaller, PDF Slimmer tells you and changes nothing. Strong removes selectable text, links and form fields; Medium only touches plain RGB or gray JPEG and Flate images.",
  faq=[("Is it safe to compress a confidential PDF here?", "Yes. Everything runs locally in your browser. Your PDF is not uploaded to any server."), ("How much smaller will my PDF get?", "It depends on the file. Scans and photo-heavy PDFs shrink the most; PDFs that are mostly text may only shrink a little with Light. You see the exact new size before you apply it."), ("Can I undo it?", "Yes. After you apply a setting you can undo with Ctrl+Z, and nothing is saved until you export.")]),
 dict(slug="merge-pdf", tool="combine", name="Merge PDF",
  title="Merge PDF Files Free Online – Combine PDFs (No Upload)",
  desc="Combine several PDFs into one for free. Reorder files, sort by name, and download the result. Everything happens in your browser, nothing is uploaded.",
  h1="Merge PDF files into one, free",
  lead="Join contracts, scans, receipts or chapters into a single PDF. Drag in your files, put them in order and download. Nothing is uploaded: the merge happens on your device.",
  steps=["Click <strong>Open Combine</strong>, or drop two or more PDFs on the page.", "Set the order with the arrows, or press <strong>Sort A → Z</strong> to order by file name (numbers sort correctly, so 2 comes before 10).", "Press <strong>Combine</strong>, then <strong>Export</strong> to download the merged PDF."],
  points=["No account, no file limit set by us, and no watermark added.", "You can include the document you already have open.", "Combine keeps page content and links."],
  limits="Combining keeps pages and links but not bookmarks or fillable form fields. Very large files are limited only by your device's memory.",
  faq=[("How do I merge PDFs without uploading them?", "Use PDF44LL: the merge is done by your browser, so the files stay on your device."), ("Can I change the order of the files?", "Yes. Move files up and down, or sort them by name in one click."), ("Will merging reduce quality?", "No. Pages are copied as they are, so text and images keep their quality.")]),
 dict(slug="split-pdf", tool="split", name="Split PDF",
  title="Split PDF Free Online – Divide a PDF into Pages (No Upload)",
  desc="Split a PDF into separate files for free: every N pages, one file per page, or custom page ranges. Works in your browser, files stay private.",
  h1="Split a PDF into separate files, free",
  lead="Break a big PDF into smaller ones: one file per page, a new file every few pages, or exactly the ranges you choose. You see the resulting files before you download.",
  steps=["Click <strong>Open Split</strong> and choose your PDF.", "Choose <strong>every N pages</strong>, <strong>one file per page</strong>, or type ranges like <code>1-3, 5, 8-</code>.", "Review the list of files, then download them as one ZIP."],
  points=["Page ranges accept <code>odd</code>, <code>even</code>, <code>last</code> and open ranges like <code>8-</code>.", "Several files download together as a single ZIP.", "Your PDF is never uploaded."],
  limits="Splitting keeps page content and links but not bookmarks or fillable form fields.",
  faq=[("Can I split a PDF by page range?", "Yes. Type ranges such as 1-3, 5, 8- and each range becomes its own file."), ("Do I get one download or many?", "Multiple files are packed into a single ZIP so you only download once."), ("Is there a page limit?", "No limit from PDF44LL. Very large PDFs depend on your device's memory.")]),
 dict(slug="pdf-to-word", tool="pdf-to-docx", name="PDF to Word",
  title="PDF to Word Converter Free – Editable DOCX (No Upload)",
  desc="Convert PDF to an editable Word document (.docx) for free. Keeps fonts, headings, lists and columns. Runs in your browser, your PDF is never uploaded.",
  h1="Convert PDF to Word (DOCX), free and private",
  lead="Turn a PDF into a Word document you can edit. PDF44LL rebuilds paragraphs, headings, lists, columns, links, headers and footers from the page layout, right in your browser.",
  steps=["Click <strong>Open PDF → Word</strong> and choose your PDF.", "Pick <strong>Editable text</strong> (flowing paragraphs), <strong>Exact layout</strong> (every line stays in place) or <strong>Pictures only</strong>.", "Press <strong>Convert &amp; download</strong> and open the .docx in Word, Google Docs or LibreOffice."],
  points=["Keeps font, size, colour, bold, italic, alignment and line spacing.", "Large type becomes Heading 1–3, so Word's navigation pane works.", "Scanned PDFs: run <a href=\"../ocr-pdf/\">OCR</a> first to get editable text."],
  limits="A PDF stores where each letter goes, not paragraphs, so complex layouts may need some tidying. Tables become tab-aligned text over a picture of the lines, forms lose their fields, and text inside charts stays part of the picture.",
  faq=[("Is this PDF to Word converter really free?", "Yes. There is no account, no watermark and no page limit set by PDF44LL."), ("Is my PDF uploaded anywhere?", "No. The conversion runs in your browser, so the file stays on your device."), ("Why does my Word file look slightly different?", "Fonts are matched by name. If a font isn't installed, Word substitutes a similar one, so lines can break a little differently. Try the Exact layout option for designed pages.")]),
 dict(slug="word-to-pdf", tool="docx-to-pdf", name="Word to PDF",
  title="Word to PDF Converter Free – DOCX to PDF (No Upload)",
  desc="Convert a Word document (.docx) to PDF for free, right in your browser. Keeps styles, tables, headers, footnotes and pictures. Nothing is uploaded.",
  h1="Convert Word (DOCX) to PDF, free and private",
  lead="Save a .docx as a PDF without installing Word and without uploading your document. PDF44LL lays out the document itself and draws it in your browser, with searchable text and clickable links.",
  steps=["Click <strong>Open Word → PDF</strong> and choose a .docx file (or drop it on the page).", "Check the preview of the first page.", "Press <strong>Convert &amp; open</strong>, then <strong>Export</strong> to download the PDF."],
  points=["Handles styles, themes, lists, tables, headers and footers, footnotes, pictures, shapes and common charts.", "The PDF text can be searched and selected, and hyperlinks stay clickable.", "Works with .docx, .docm and .dotx files."],
  limits="Fonts must be installed on your computer to match Word exactly. Tracked changes appear as accepted, equations draw as plain text, and old .doc files or password-protected documents aren't supported; save them as .docx first.",
  faq=[("Do I need Microsoft Word?", "No. PDF44LL reads the .docx file itself."), ("Is my document uploaded?", "No. The conversion runs entirely in your browser."), ("Can I convert an old .doc file?", "Not directly. Open it in Word or LibreOffice and save it as .docx first.")]),
 dict(slug="ocr-pdf", tool="ocr", name="OCR PDF",
  title="OCR PDF Free Online – Make Scanned PDFs Searchable",
  desc="Turn a scanned PDF into a searchable one with free OCR in your browser. Select, copy and search the text. English. Your file is never uploaded.",
  h1="OCR a scanned PDF: make it searchable, free",
  lead="Scanned pages are just pictures, so you can't search or copy them. PDF44LL reads the text with OCR and adds it as an invisible layer. The pages look exactly the same, but now you can search, select and copy.",
  steps=["Click <strong>Open OCR</strong> and choose your scanned PDF.", "Choose the pages and the quality (200 or 300 dpi). Pages that already have text can be skipped.", "Press <strong>Recognize text</strong>, check the result, then <strong>Apply</strong> and <strong>Export</strong>."],
  points=["Runs on your device with Tesseract. The scan is never uploaded.", "Works on rotated and cropped pages.", "After OCR, <a href=\"../extract-text-from-pdf/\">extract the text</a> or <a href=\"../pdf-to-word/\">convert to Word</a>."],
  limits="OCR reads English only, expects upright pages (sideways scans aren't turned automatically) and is less accurate on handwriting, small print and poor scans. The first run takes a few extra seconds while the engine loads.",
  faq=[("Is this OCR free?", "Yes, with no page limit set by PDF44LL and no account."), ("Is my scanned document sent to a server?", "No. Recognition runs in your browser using files served from this site."), ("Which languages are supported?", "English for now.")]),
 dict(slug="pdf-to-jpg", tool="export-img", name="PDF to JPG",
  title="PDF to JPG / PNG Converter Free – Save PDF Pages as Images",
  desc="Convert PDF pages to JPG or PNG images for free. Choose the resolution up to 600 dpi. Several pages download as a ZIP. Runs in your browser.",
  h1="Convert PDF to JPG or PNG, free",
  lead="Save pages of a PDF as images. Pick PNG or JPEG, choose the resolution, and download one image or a ZIP of many. The conversion runs in your browser, so the PDF is never uploaded.",
  steps=["Click <strong>Open PDF → Images</strong> and choose your PDF.", "Select the pages, the format (PNG or JPEG) and the resolution (72 to 600 dpi).", "Press <strong>Export</strong>. Several pages download as a ZIP."],
  points=["72 dpi for screens, 150 dpi for good quality, 300 dpi for print, 600 dpi for very large images.", "JPEG quality is adjustable.", "Works with password-protected PDFs once you enter the password."],
  limits="Very high resolutions on large pages use a lot of memory; if it fails, lower the dpi.",
  faq=[("How do I convert only some pages?", "Type a page range such as 1-3, 5 and only those pages are exported."), ("PNG or JPG?", "PNG is sharper for text and graphics; JPG makes smaller files for photos."), ("Is it private?", "Yes. Pages are drawn by your browser and nothing is uploaded.")]),
 dict(slug="jpg-to-pdf", tool="images-to-pdf", name="JPG to PDF",
  title="JPG to PDF Converter Free – Images to PDF (No Upload)",
  desc="Turn JPG, PNG, WebP and GIF images into one PDF for free. Choose page size, orientation and margins. Works in your browser; nothing is uploaded.",
  h1="Convert JPG and other images to PDF, free",
  lead="Make a PDF from photos, receipts or screenshots. Add as many images as you like, put them in order and choose the page size. One image per page, all on your device.",
  steps=["Click <strong>Open Images → PDF</strong>, or drop your images on the page.", "Arrange the order and pick the page size, orientation and margin.", "Press <strong>Create &amp; open</strong>, then <strong>Export</strong>."],
  points=["Supports JPG, PNG, WebP and GIF.", "JPEG photos are embedded without re-compression, so quality stays the same.", "Phone photos with EXIF rotation come out the right way up."],
  limits="Each image becomes one page. Many large photos make a large PDF; use <a href=\"../compress-pdf/\">Compress PDF</a> afterwards if you need it smaller.",
  faq=[("Can I put several photos in one PDF?", "Yes. Add as many as you like and set the order."), ("Does it reduce photo quality?", "No. JPEG photos are embedded as they are."), ("Are my photos uploaded?", "No. Everything stays in your browser.")]),
 dict(slug="pdf-to-powerpoint", tool="pdf-to-pptx", name="PDF to PowerPoint",
  title="PDF to PowerPoint Converter Free – PDF to PPTX (No Upload)",
  desc="Convert PDF to PowerPoint (.pptx) for free: editable text, movable pictures, scanned pages read with OCR. Runs in your browser, nothing is uploaded.",
  h1="Convert PDF to PowerPoint (PPTX), free",
  lead="Turn each PDF page into a slide, laid out like the page: editable text boxes with the original font, size and colour, photos and charts as separate pictures you can move, and the page background behind them. Scanned pages are read with OCR first. Done in your browser, nothing is uploaded.",
  steps=["Click <strong>Open PDF → PowerPoint</strong> and choose your PDF.", "Pick <strong>Editable</strong> or <strong>Pictures only</strong>, and the picture quality. Scanned pages are read with OCR first (you can switch this off).", "Press <strong>Convert &amp; download</strong> and open the .pptx in PowerPoint, Keynote or Google Slides."],
  points=["One slide per page, with pages of different sizes handled.", "Boxes, lines, circles and ruled tables become real PowerPoint shapes and tables.", "Works with password-protected files you can open.", "Scanned pages are read with OCR automatically, so their text is editable too."],
  limits="This tool is in beta. Gradients, curves and detailed drawings stay part of the slide background, tables need ruled lines to become PowerPoint tables, and justified text comes out left-aligned. Rotated text and text drawn as outlines stay in the picture, and fonts are matched by name. OCR reads English.",
  faq=[("Can I edit the text in the slides?", "Yes. Each paragraph or list becomes one text box you can change, with its original line breaks."), ("Can I move the pictures?", "Yes. Photos, logos and charts become separate pictures, and boxes, lines and circles become PowerPoint shapes, at their original place. Ruled tables become real PowerPoint tables."), ("Is it free?", "Yes, with no watermark and no account.")]),
 dict(slug="powerpoint-to-pdf", tool="pptx-to-pdf", name="PowerPoint to PDF",
  title="PowerPoint to PDF Converter Free – PPTX to PDF (No Upload)",
  desc="Convert a PowerPoint presentation (.pptx) to PDF for free in your browser. Keeps themes, shapes, tables and charts. Nothing is uploaded.",
  h1="Convert PowerPoint (PPTX) to PDF, free and private",
  lead="Make a PDF of your slides without PowerPoint and without uploading the deck. PDF44LL draws every slide itself, in your browser, with searchable text.",
  steps=["Click <strong>Open PowerPoint → PDF</strong> and choose a .pptx file (or drop it on the page).", "Check the preview of the first slide and choose the picture quality; hidden slides are optional.", "Press <strong>Convert &amp; open</strong>, then <strong>Export</strong>."],
  points=["Themes, masters, backgrounds, shapes, pictures, tables, SmartArt and common charts.", "Text in the PDF can be searched and selected.", "Works with .pptx, .ppsx, .potx and .pptm."],
  limits="Animations, transitions and video aren't reproduced, and EMF/WMF/TIFF pictures (common in decks pasted from Excel or Visio) are left blank. Fonts must be installed on your computer to look identical. Old .ppt files aren't supported; save them as .pptx.",
  faq=[("Do I need PowerPoint installed?", "No."), ("Is my presentation uploaded?", "No. The slides are drawn locally in your browser."), ("Can I convert an old .ppt file?", "Save it as .pptx first, then convert.")]),
 dict(slug="rotate-pdf", tool="rotate", name="Rotate PDF",
  title="Rotate PDF Pages Free Online – Permanently, No Upload",
  desc="Rotate PDF pages 90° left, 90° right or 180° and save the result, free. Rotate all pages or only chosen ones. Runs in your browser.",
  h1="Rotate PDF pages and save them, free",
  lead="Fix sideways or upside-down pages permanently. Rotate every page or just the ones you choose, then download the corrected PDF. Your file never leaves your device.",
  steps=["Click <strong>Open Rotate</strong> and choose your PDF.", "Enter the pages (blank means all) and choose <strong>Right 90°</strong>, <strong>Left 90°</strong> or <strong>180°</strong>.", "Press <strong>Rotate</strong>, then <strong>Export</strong>."],
  points=["The page's rotation is set directly; nothing is re-rendered, so quality is unchanged.", "Use ranges like <code>2-4, 7</code>, <code>odd</code> or <code>even</code>.", "You can also rotate single pages in <a href=\"../reorder-pdf-pages/\">Organize pages</a>."],
  limits="Rotating a scanned page that is already sideways inside the picture won't change how it reads for OCR until you rotate it upright first.",
  faq=[("Is the rotation permanent?", "Yes, once you export. Until then you can undo it."), ("Can I rotate only one page?", "Yes. Type the page number in the Pages box."), ("Does it lower quality?", "No. Only the page's rotation setting changes.")]),
 dict(slug="delete-pdf-pages", tool="delete-pages", name="Delete PDF pages",
  title="Delete Pages from a PDF Free Online (No Upload)",
  desc="Remove unwanted pages from a PDF for free. Type page numbers or ranges, then download the cleaned PDF. Runs in your browser, nothing is uploaded.",
  h1="Delete pages from a PDF, free",
  lead="Remove blank pages, cover sheets or anything you don't want to share. Type the pages to delete and download the result. It all happens in your browser.",
  steps=["Click <strong>Open Delete pages</strong> and choose your PDF.", "Type the pages to remove, such as <code>1, 4-6, last</code>.", "Confirm, then <strong>Export</strong> the new PDF."],
  points=["Accepts ranges, <code>odd</code>, <code>even</code> and <code>last</code>.", "You can also click pages in <a href=\"../reorder-pdf-pages/\">Organize pages</a> and press Delete.", "Undo works until you export."],
  limits="Deleting pages also removes any form fields that were on them. Keep your original file if you might need the pages back.",
  faq=[("Can I delete several pages at once?", "Yes, use ranges like 2-5, 9."), ("Is the original file changed?", "No. You download a new PDF; your original stays as it is."), ("Is it private?", "Yes. Nothing is uploaded.")]),
 dict(slug="extract-pdf-pages", tool="extract", name="Extract PDF pages",
  title="Extract Pages from a PDF Free Online (No Upload)",
  desc="Pull selected pages out of a PDF into a new file for free. Use page numbers or ranges. Works in your browser, so nothing is uploaded.",
  h1="Extract pages from a PDF into a new file, free",
  lead="Need only part of a PDF? Choose the pages and get them as a new PDF, leaving the original untouched. Done locally in your browser.",
  steps=["Click <strong>Open Extract pages</strong> and choose your PDF.", "Type the pages you want, for example <code>3-5, 9</code>.", "Press <strong>One PDF</strong> to download the new file."],
  points=["Ranges, <code>odd</code>, <code>even</code> and <code>last</code> are supported.", "Great for sending just one chapter or one signed page.", "To make several files at once, use <a href=\"../split-pdf/\">Split PDF</a>."],
  limits="Extracting keeps page content and links but not bookmarks or fillable form fields.",
  faq=[("Does extracting change my original PDF?", "No, it creates a new file."), ("Can I extract non-consecutive pages?", "Yes. Separate them with commas."), ("Is there a size limit?", "None from PDF44LL; very large files depend on your device.")]),
 dict(slug="add-watermark-to-pdf", tool="watermark", name="Add watermark to PDF",
  title="Add a Watermark to PDF Free Online (Text, No Upload)",
  desc="Stamp text across PDF pages for free: choose the angle, colour, size and opacity with a live preview. Runs in your browser, nothing is uploaded.",
  h1="Add a text watermark to a PDF, free",
  lead="Mark a document as CONFIDENTIAL, DRAFT or with your name. Choose the text, angle, colour and transparency, see a live preview and apply it to all or some pages.",
  steps=["Click <strong>Open Watermark</strong> and choose your PDF.", "Type the text and adjust the angle, size, colour and opacity while watching the preview.", "Press <strong>Apply watermark</strong>, then <strong>Export</strong>."],
  points=["Works correctly on rotated and cropped pages.", "Apply to every page or a range, with the text shrunk to fit each page if you like.", "Your PDF is never uploaded."],
  limits="Text uses the standard PDF fonts, which cover Latin characters only (no emoji, Cyrillic, Greek or Chinese). A watermark is part of the page once exported, so keep your original.",
  faq=[("Can I add an image watermark?", "Not yet. Use <em>Sign / add image</em> to place a logo or picture on a page."), ("Can I make it transparent?", "Yes, set the opacity."), ("Is it free?", "Yes, with no limit set by PDF44LL.")]),
 dict(slug="add-page-numbers-to-pdf", tool="page-num", name="Add page numbers to PDF",
  title="Add Page Numbers to PDF Free Online (No Upload)",
  desc="Number the pages of a PDF for free: choose position, format like “Page 1 of 9”, start number and skip the cover. Runs in your browser.",
  h1="Add page numbers to a PDF, free",
  lead="Number your pages in any corner or the centre, with formats like “Page 1 of 9”. You can skip the cover, start from any number and use outside-edge numbering for printed books.",
  steps=["Click <strong>Open Page numbers</strong> and choose your PDF.", "Pick the position, format and which pages to number.", "Press <strong>Add numbers</strong>, then <strong>Export</strong>."],
  points=["Formats such as 1, Page 1, Page 1 of N.", "Skip the cover page or start counting later.", "Also available: a running header or footer, a text watermark and free-placed text, all in the same toolbox."],
  limits="Numbers use the standard PDF fonts (Latin characters). They are drawn onto the page, so keep your original if you may need unnumbered pages.",
  faq=[("Can I start numbering at page 3?", "Yes. Choose the pages to number and the starting number."), ("Does it work on landscape or rotated pages?", "Yes, numbers appear upright where you expect them."), ("Is my PDF uploaded?", "No.")]),
 dict(slug="sign-pdf", tool="add-image", name="Sign PDF",
  title="Sign PDF Free Online – Draw or Add Your Signature (No Upload)",
  desc="Sign a PDF for free: draw your signature or upload an image, then click to place it on the page. Private, runs in your browser.",
  h1="Sign a PDF online, free and private",
  lead="Draw your signature with a mouse or finger, or upload an image of it, then click on the page to place and resize it. Your document is never uploaded.",
  steps=["Click <strong>Open Sign</strong> and choose your PDF.", "Draw your signature or upload an image, and choose the page.", "Click where it should go, then <strong>Export</strong>."],
  points=["Works for signatures, stamps and logos.", "Choose the page and the width, then click to place it, with a live preview.", "You can also stamp the same signature on other pages, and add typed text with the Add text tool."],
  limits="This places a picture of your signature on the page. It is a visual signature, not a cryptographic digital signature, so it isn't suitable where a certified e-signature is legally required.",
  faq=[("Is this a legally binding e-signature?", "It is a visual signature. Whether it is accepted depends on the receiver and local rules; it is not a certified digital signature."), ("Can I use my phone?", "Yes, you can draw with your finger."), ("Is my document private?", "Yes. It stays in your browser.")]),
 dict(slug="extract-text-from-pdf", tool="export-text", name="Extract text from PDF",
  title="Extract Text from PDF Free Online – Copy or Download .txt",
  desc="Pull all the text out of a PDF for free, with a word count. Copy it or download a .txt file. Runs in your browser, nothing is uploaded.",
  h1="Extract text from a PDF, free",
  lead="Get the text of a PDF as plain text you can copy or save as a .txt file, with word and character counts. It runs in your browser, so the file stays private.",
  steps=["Click <strong>Open Extract text</strong> and choose your PDF.", "Choose whether to mark where each page starts.", "Press <strong>Copy all</strong> or <strong>Download .txt</strong>."],
  points=["Shows words, characters and pages without text.", "Page markers are optional.", "Scanned PDFs: run <a href=\"../ocr-pdf/\">OCR</a> first, then extract."],
  limits="Scanned pages have no text until you run OCR. Text drawn as outlines can't be extracted.",
  faq=[("Why is the text empty?", "The PDF is probably a scan (pictures of pages). Run OCR first."), ("Does it keep formatting?", "It gives plain text. For formatted text, use PDF to Word."), ("Is it private?", "Yes, nothing leaves your device.")]),
 dict(slug="reorder-pdf-pages", tool="organize", name="Reorder PDF pages",
  title="Reorder, Rotate and Delete PDF Pages Free (Drag and Drop)",
  desc="Organize PDF pages for free: drag to reorder, rotate, duplicate, delete and insert blank pages. Runs in your browser, nothing is uploaded.",
  h1="Reorder PDF pages with drag and drop, free",
  lead="See every page as a thumbnail and rearrange them: drag to reorder, rotate, clone, delete or insert blank pages. Export when it looks right. Nothing is uploaded.",
  steps=["Click <strong>Open Organize pages</strong> and choose your PDF.", "Drag pages into order; use the hover buttons to rotate or delete a page.", "Press <strong>Export</strong> to download the rearranged PDF."],
  points=["Select several pages (Ctrl+A selects all) and delete them with one key.", "Undo and redo for every change.", "Pages are rearranged in place, so the document title and form fields are kept."],
  limits="Very long documents show many thumbnails and can be slow on older phones.",
  faq=[("Can I move a page to the end?", "Yes. Drag it, or use Reverse order for the whole document."), ("Can I undo a mistake?", "Yes, with Ctrl+Z."), ("Is my file uploaded?", "No.")]),
]

CSS = """
:root{--bg:#060a14;--panel:#0d1424;--line:#1c2742;--ink:#e8f0ff;--muted:#8fa0c4;--accent:#22d3ee}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
a{color:var(--accent)}main,header.top,footer{max-width:860px;margin:0 auto;padding:0 20px}
header.top{display:flex;align-items:center;justify-content:space-between;padding-top:22px;padding-bottom:10px}
.brand{font:700 20px ui-monospace,Menlo,Consolas,monospace;color:var(--ink);text-decoration:none}.brand b{color:var(--accent)}
h1{font-size:clamp(26px,5vw,38px);line-height:1.2;margin:26px 0 12px}h2{font-size:21px;margin:34px 0 10px}
.lead{font-size:18px;color:#c9d6f2}.cta{display:inline-block;margin:18px 0 6px;padding:14px 26px;background:var(--accent);color:#04121a;font-weight:700;border-radius:10px;text-decoration:none}
.sub{color:var(--muted);font-size:14px;margin:0}.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:6px 20px 18px;margin-top:18px}
li{margin:6px 0}code{background:#111a2e;padding:1px 6px;border-radius:5px}details{border-bottom:1px solid var(--line);padding:10px 0}summary{cursor:pointer;font-weight:600}
.tools{display:flex;flex-wrap:wrap;gap:8px;padding:0;list-style:none}.tools a{display:block;padding:6px 12px;border:1px solid var(--line);border-radius:999px;text-decoration:none;font-size:14px}
footer{color:var(--muted);font-size:14px;padding-top:30px;padding-bottom:40px}.note{border-left:3px solid #f5b94a;padding:4px 14px;color:#d9c9a3;background:#14121a;border-radius:4px}
"""

def esc(s): return html.escape(s, quote=True)
def strip_tags(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s))

FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='20' fill='%230a0f1e'/%3E%3Crect x='22' y='26' width='56' height='44' rx='10' fill='none' stroke='%2322d3ee' stroke-width='6'/%3E%3Ccircle cx='39' cy='48' r='6' fill='%2322d3ee'/%3E%3Ccircle cx='61' cy='48' r='6' fill='%2322d3ee'/%3E%3C/svg%3E"

def page_html(p):
    url = f"{BASE}{p['slug']}/"
    others = "".join(f'<li><a href="../{q["slug"]}/">{esc(q["name"])}</a></li>' for q in PAGES if q["slug"] != p["slug"])
    faq_ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in p["faq"]]}
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "PDF44LL", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": p["name"], "item": url}]}
    app = {"@type": "WebApplication", "name": f"PDF44LL – {p['name']}", "url": url, "applicationCategory": "UtilitiesApplication",
           "operatingSystem": "Any (web browser)", "browserRequirements": "Requires JavaScript",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    ld = json.dumps({"@context": "https://schema.org", "@graph": [app, crumbs, faq_ld]}, ensure_ascii=False)
    steps = "".join(f"<li>{s}</li>" for s in p["steps"])
    points = "".join(f"<li>{s}</li>" for s in p["points"])
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in p["faq"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#060a14">
<link rel="icon" href="{FAVICON}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="PDF44LL">
<meta property="og:title" content="{esc(p['title'])}">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(p['title'])}">
<meta name="twitter:description" content="{esc(p['desc'])}">
<meta name="twitter:image" content="{BASE}og-image.png">
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
</head>
<body>
<header class="top"><a class="brand" href="../">PDF<b>44</b>LL</a><a href="../">All tools</a></header>
<main>
<h1>{esc(p['h1'])}</h1>
<p class="lead">{p['lead']}</p>
<a class="cta" href="../?tool={p['tool']}">Open {esc(p['name'])} →</a>
<p class="sub">Free · no sign-up · your files never leave your device</p>
<div class="card"><h2>How to use it</h2><ol>{steps}</ol></div>
<h2>What you get</h2><ul>{points}</ul>
<h2>Good to know</h2><p class="note">{p['limits']}</p>
<h2>Frequently asked questions</h2>{faq}
<h2>More free PDF tools</h2><ul class="tools">{others}</ul>
</main>
<footer>PDF44LL is a free PDF toolbox that runs entirely in your browser. No uploads, no account, no tracking. <a href="../">See all tools</a>.</footer>
</body>
</html>
"""

def main():
    for p in PAGES:
        d = os.path.join(ROOT, p["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page_html(p))
    urls = [(BASE, "1.0")] + [(f"{BASE}{p['slug']}/", "0.8") for p in PAGES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for u, pr in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
    # list used by the home page content block
    print(len(PAGES), "pages written")

if __name__ == "__main__":
    main()
