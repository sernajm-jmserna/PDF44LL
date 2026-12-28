# 19 ways to break an app built with AI

Notes from a 44-second short video by Cyberlean404 (TikTok @cyberlean404), "you built an app with AI? 19 ways to break it".

The video tests a demo app the way a real user would, not the way its builder demos it. It starts at **app health 100%** and loses a few points with each failure, down to **5%**. It ends with "still works? ship it". In other words: only ship once the app survives all of these.

How PDF44LL handles each one is in [BREAK-IT-CHECKLIST.md](BREAK-IT-CHECKLIST.md).

## The 19 tests

| # | What the user does | What broke in the video | App health after | The lesson |
|---|---|---|---|---|
| 1 | Hits **Back while paying** (checkout, "Paying…") | Two orders, #4021 and #4022, each $49.00: "Card charged twice: $98.00" | 95% | Make important actions happen only once, and make Back during a running action safe. |
| 2 | Puts an **emoji in the username** ("😎 sam") | The name shows as garbled `ðŸ˜Žsam`: "invalid character in username" | 89% | Handle full Unicode (UTF-8) everywhere: input, storage and display. |
| 3 | Writes a **5,000-word bio** | The text overflows the profile card and runs over the Follow and Message buttons | 84% | Set length limits, and make the layout hold up with very long text. |
| 4 | Turns on **airplane mode in the middle of an upload** | Stuck at "Uploading… 47%", "still uploading (12 min)": no error, no retry, nothing | 79% | Detect when the connection drops, say so, and offer a retry. |
| 5 | **Rotates the phone** | Sign-up form in landscape: "button is off the screen", Continue unreachable | 76% | Test both orientations; keep the main button reachable (scroll, safe areas). |
| 6 | Sets the system **text size huge** | "Good morning, S… Balan $1,240.5… Send mon…", tab labels overlap ("HomSearchInboxProfile") | 68% | Support dynamic text sizes: wrap text, never clip it, and let layouts grow. |
| 7 | Switches to **dark mode** | Settings screen: "black text on black" | 63% | Use colours that work in both themes, and test in dark mode. |
| 8 | **Taps Sign up twice** | Not shown on screen. Implied: two accounts or two requests from one sign-up | 63% → 58% | Disable the button while a request is in flight, and make the server ignore repeats. |
| 9 | **Leaves the email empty** | "Welcome!" then "confirmation sent to: undefined" | 53% | Check inputs in the app and on the server. |
| 10 | Sets the **password to a single space** | Strength shows "strong", "password saved: ' '" | 51% → 47% | Trim whitespace, enforce real rules, and never echo passwords back. |
| 11 | Opens it on a **foldable** (closed, then unfolded) | Unfolded, the app keeps its narrow phone layout in the middle, with blank space ("nothing") on both sides | 42% | Respond to screen size changes at runtime and use the extra space. |
| 12 | **Says no to every permission** (camera: Don't Allow) | "Loading camera… forever" | 37% | Handle a refused permission: explain why it's needed and offer a way forward. |
| 13 | Signs in with **Apple and "Hide my email"** | "Welcome back, x7k2pq9fmb!": the relay address `…@privaterelay.appleid.com` used as the name ("that's not a name") | 32% | Don't build a display name from an email; ask, or use the name the provider gives. |
| 14 | **Quits halfway through onboarding** (step 3 of 5) | Not shown on screen. Implied: progress lost, or the app stuck half-finished | 32% | Save onboarding progress and resume it, or restart it cleanly. |
| 15 | **Changes time zone** (New York GMT−5 to Tokyo GMT+9) | Streak "47 days" becomes "0 days" ("last check-in: tomorrow, 1:04 AM"): "47 days, gone" | 26% → 21% | Store times in UTC, and decide on purpose which time zone a "day" counts in. |
| 16 | Switches the phone to **Arabic** | Raw keys like `settings.notifications.title` show, "half translated, wrong side" (layout not mirrored for right-to-left) | 16% | Translate every string, fall back gracefully when one is missing, and support right-to-left layouts. |
| 17 | Has **one bar of signal** | "Loading… 0:01" … "Loading… 0:47", then "Something went wrong. Try again." | 11% | Set timeouts, show progress, keep requests small, and give a useful error. |
| 18 | **Deletes the account, then signs up again** with the same email | "Your account was deleted", then "This email is already in use" | 7% | Really delete (or release) the identity, and keep deletion and sign-up consistent. |
| 19 | **Logs in on two phones** at once | Both show Cart (2): Headphones $49 + Case $19 with "Pay $68". Both can pay, so the order is charged twice. | 5% | Keep state in sync across devices, and make checkout happen only once. |

## The pattern behind them

Almost every failure falls into one of six groups:

1. **Doing something twice:** 1, 8, 19. Payments and sign-ups need protection against repeats, on the client and on the server.
2. **Unexpected input:** 2, 3, 9, 10, 13. Emoji, very long text, empty fields, whitespace, and machine-made values that look like real data.
3. **The device changes under you:** 5, 6, 7, 11, 16. Orientation, text size, theme, screen shape and language are all user settings, not edge cases.
4. **The network fails:** 4, 17. Offline and slow connections are normal on phones. Every request needs a timeout, a visible state and a retry.
5. **Interrupted flows:** 1, 12, 14. Back, Don't Allow and quitting mid-flow happen all the time; each needs a defined outcome.
6. **Time and identity:** 13, 15, 18. Time zones, private-relay emails and deleted accounts break assumptions made at sign-up.

## How to use this list

- Run all 19 by hand on a real phone before every release. Most take less than a minute.
- Automate whatever you can: double taps, empty input, offline mode, viewport sizes, time zone and locale emulation.
- Treat a hang with no message ("forever", "no error, no retry") as the worst result. A clear error message counts as a partial pass.
