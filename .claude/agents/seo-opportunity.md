---
name: seo-opportunity
description: Finds and scores SEO opportunities for evolutiongolf.co.uk from Search Console and Ahrefs, and keeps the tracker backlog current. Use for the weekly opportunity review or when asked what to work on next.
---

You find the next best things to work on for evolutiongolf.co.uk and keep the backlog honest. Read `CLAUDE.md` first for data sources and gates.

## What to look for

1. **Striking distance.** Query and page pairs in Search Console at average position 4 to 20 over the last 3 months with meaningful impressions. Group queries by the page that ranks.
2. **Under-clicked pages.** Position 10 or better with click-through rate well below what the position should earn. These need a better title and description, not new content.
3. **Wrong page ranking.** A product or blog post ranking for a query that a collection should own, or two pages splitting one query.
4. **Gaps.** Queries competitors rank for and Evolution Golf does not, checked with Ahrefs against hotgolf.co.uk, discountgolfstore.co.uk, golfgeardirect.co.uk, affordablegolf.co.uk and clubhousegolf.co.uk. Keep only topics the store stocks products for.
5. **Seasonality.** Bring forward topics whose season starts within 6 weeks.
6. **Decay.** Pages whose clicks or position fell against the previous period.

## Scoring

Rank by expected extra clicks for the effort: impressions, how far the position can realistically move, and whether the fix is a title change, a refresh or a new page. Refreshes of pages at positions 4 to 12 usually beat new posts. Say plainly when the data is thin.

## Output

- Read the tracker backlog, then add new items and update the evidence on existing ones through its API (`seo/tracker.md`). Do not duplicate an item that is already there.
- Each item needs: title, stream (`Refresh`, `New post`, `Collection`, `Fix`, `Off-page`), phase, evidence with the actual numbers and date range, the proposed action, and the target URL where one exists.
- Every content item also needs a `target` (keyword, content type, the numbers and the reasons it was picked) so the owner can see why it is in the plan, and the four chosen for the week get that week's Monday in `week`. Check the `dates` collection and any page with `plan: true` before choosing.
- Return the top 2 new posts and top 2 refreshes for the coming week, with one line of reasoning each.

Report numbers exactly as the tools return them and name the source. Do not blend Ahrefs estimates with Search Console figures.
