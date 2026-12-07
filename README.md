# PDF44LL — Robotic PDF Tools

A free PDF toolbox that runs entirely in your browser. No uploads, no account, no tracking. Your files never leave your device.

**Open the website:** https://YOUR-USERNAME.github.io/YOUR-REPO/  (replace with your GitHub Pages address)

## How to use
1. Open the website in Chrome, Edge or Firefox.
2. Click **INITIALIZE · OPEN PDF**, or drag and drop a PDF onto the page.
3. Pick a tool from the left sidebar, then click **EXPORT** (or press Ctrl+S) to save.

Every edit can be undone with Ctrl+Z and redone with Ctrl+Y.

## Tools
- **View:** continuous viewer, zoom, fit width, thumbnails, text search
- **Pages:** organize (rotate, move, clone, delete), combine, split, insert blank page, extract pages, reverse order, crop
- **Export:** pages as PNG or JPEG images (ZIP for several pages), extract text
- **Edit:** watermark, page numbers, header and footer, add text, document info

## Known limitations
- Password-protected PDFs cannot be opened yet.
- To combine files, pick all the PDFs to merge in the Combine panel, even if one is already open.
- Very large or scanned PDFs may be slow on older phones.

## Privacy
All processing happens locally in your browser. The page makes no network requests and has no analytics or telemetry.

## Run it yourself
`index.html` is the whole app. Host it on any static web server (GitHub Pages, Netlify, Cloudflare Pages) over HTTPS. Opening it by double-click may not work in every browser, because PDF.js needs a web origin for its worker.

## Credits and licenses
Built with [pdf-lib](https://github.com/Hopding/pdf-lib) (MIT) and [PDF.js](https://github.com/mozilla/pdf.js) by Mozilla (Apache-2.0), both embedded in `index.html`. Full notices are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
