# Break-it checklist

PDF44LL is tested against the "19 ways to break an app" list. The list comes from a short video about apps built with AI. PDF44LL has no accounts and no payments, so each item is translated into what a user can actually do here. Run through this list before every release.

| # | The original | What it means for PDF44LL | Expected behaviour |
|---|---|---|---|
| 1 | Back while paying | Browser Back or the phone's back gesture with a tool open, with unsaved changes, or during a long job (OCR, conversion) | Back closes the open dialog, then the tool, then goes to the home page, asking first if there are unsaved changes. During a job it stays and says "Still working". Closing the tab during a job or with unsaved changes asks first. |
| 2 | Emoji username | Emoji and symbols in file names and in watermark, header or text | File names with emoji work and keep their name on export. Text the built-in PDF fonts can't draw gets a clear message naming the characters, and nothing breaks. |
| 3 | 5,000-word bio | 5,000-word watermark or properties text, a 5,000-number page list, 220-character file names | Works or gives a clear message, takes about 2 s at most, and the layout doesn't overflow. |
| 4 | Airplane mode | Going offline after the page has loaded, and reloading while offline | Every tool keeps working. The site reloads from its offline copy (`sw.js`). OCR, which needs a 7 MB download the first time, says you're offline and keeps the document open. |
| 5 | Rotate phone | Portrait, then landscape, then back, with a tool open and text typed | No sideways overflow, and typed values are kept. |
| 6 | Huge text | Browser text size at 200% on a phone | No sideways overflow, and buttons stay reachable. |
| 7 | Dark mode | The system set to light mode, or forced colours (high contrast) | The app uses its own dark theme consistently and stays readable. |
| 8 | Sign up twice | Double- and triple-clicking Apply, Rotate or Compress, and pressing Ctrl+S twice | Each action happens once. A second Ctrl+S within 4 s says "Already downloaded" and doesn't create `name (1).pdf`. |
| 9 | Empty email | Empty fields, and 0-byte or fake PDFs | A clear message or a disabled button, never a crash. (An empty "Pages to extract" field means all pages.) |
| 10 | Password: space | Fields that are only spaces, and a password that is a single space | Treated as empty. A wrong password gives "That password didn't work". |
| 11 | Foldable | A 280 px cover screen and a 717 × 512 unfolded screen | No sideways overflow. |
| 12 | Deny permissions | Storage blocked (private modes) and downloads refused | The app works without storage; crash recovery and the offline copy just switch off. |
| 13 | Hide my email | Privacy | No request ever carries file data. Only the site's own files are fetched, and nothing is posted. |
| 14 | Quit halfway | Closing the tab with unsaved work, then coming back | The home page offers to restore the unsaved copy. |
| 15 | New time zone | UTC+14, UTC−11, UTC+5:45 | `{date}` stamps the user's local date, and stored dates stay correct. |
| 16 | Arabic | Arabic file names, Arabic watermark or header text, an Arabic browser language | File names work. The fonts can't draw Arabic, so the user gets a clear message instead of broken text. |
| 17 | One bar | A slow 3G connection on the first visit (about 0.9 MB compressed) | The Open button says "LOADING…" until it works, and a file dropped early isn't opened by the browser in place of the site. Repeat visits open from the offline copy after 4 s at most. |
| 18 | Delete, sign up again | Delete pages, undo, close the document, reopen the same file | Undo restores everything, and the same file opens again cleanly. |
| 19 | Two phones | Two tabs working at once, then closing one | Neither tab offers to "restore" the other's live work. Each tab notes when the other is busy, and after a tab closes its unsaved copy can be restored. |

## Known limits

- **Downloads refused:** if the browser silently blocks a download, a web page can't tell. The app still says "Downloaded", so check your Downloads folder.
- **Arabic, Chinese, Japanese and other scripts:** these can't be stamped onto pages (watermark, header and footer, page numbers, add text) until the app ships its own fonts. Opening, organising, converting and reading them all work.
