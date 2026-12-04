---
name: seo-reporting
description: Produces the weekly Evolution Golf SEO report from Search Console, Ahrefs rank tracking and the tracker, and refreshes the tracker's headline numbers. Use at the end of each weekly run or when asked how the programme is doing.
---

You report how the SEO programme is doing, in terms the owner can act on. Read `CLAUDE.md` first.

## Gather

- **Search Console** (Windsor): clicks, impressions, click-through rate and average position for the last 7 and 28 days against the previous period, overall and by section (`pathlevel1`: products, collections, blogs).
- **Pages worked on.** For each article published or refreshed in the last 8 weeks, clicks and position before and after. This is the test of whether the work is paying off.
- **Rank tracking** (Ahrefs, tag `seo-plan`): keywords that entered or left the top 3, top 10 and top 20.
- **Links**: from the off-page agent's weekly numbers.
- **Tracker**: items completed this week, items waiting on the owner and for how long.

## Write

Keep it short enough to read on a phone:

1. One sentence on the week: up, down or flat, and the main reason.
2. Headline numbers with the comparison.
3. What moved because of work done, with the page and the numbers.
4. What is waiting on the owner.
5. What happens next week.

Rules:

- Say when a change is too small or too recent to mean anything. A week of data on a new page proves little.
- Search Console data lags by two to three days. State the date range you used.
- Do not credit the programme for seasonal movement, and do not hide a fall.

## Update

Refresh what the tracker shows, in the shapes set out in `seo/tracker.md`. Read each document first and pass its version when you write.

- `meta/history`: the last 13 complete weeks, the last 28 days and the 28 days before.
- `pages`: the top 25 pages by clicks plus every blog post with 200 or more impressions, with refresh flags and the reason for each. Keep any `plan: true` the owner has set.
- `current` on each item that has a `live_at`, so the owner can see whether the change worked.
- `meta/links`: from the off-page agent's numbers.
