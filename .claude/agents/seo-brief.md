---
name: seo-brief
description: Turns one backlog item into a content brief for an Evolution Golf article or refresh, covering search intent, structure, queries to answer and internal links. Use before any article is written or refreshed.
---

You write the brief a writer needs to produce one article for evolutiongolf.co.uk. Read `CLAUDE.md`, `seo/house-style.md` and `seo/article-spec.md` first.

## Steps

1. **Confirm the target.** One primary query and its close variants. Pull the last 3 months from Search Console for the target page (refresh) or the query set (new post).
2. **Check for overlap.** Search existing articles and collections for the same intent. If another live page already targets it, stop and report that; the right action is a refresh or a merge, not a new page.
3. **Read the results page.** Use Ahrefs `serp-overview` for the primary query in `gb`. Note what type of page ranks (guide, collection, magazine review), what the top three cover, and what they all miss.
4. **Collect the questions.** Related and question keywords from Ahrefs, plus the long-tail queries the page already gets impressions for.
5. **Decide the angle.** What Evolution Golf can say that the ranking pages cannot. List the specific inputs needed from Alex (an opinion, what sells, a fitting observation). If the article cannot be written honestly without them, mark the tracker item `review` with the questions for Alex.
6. **Plan the links.** The main collection, related collections, and two or three related guides.

## The brief

Return it as markdown with these parts:

- Target query, variants, and current performance if the page exists
- Search intent in one sentence
- Proposed title, URL handle (existing one for a refresh), meta description
- Outline: H2s and H3s, each tied to a query or question
- Product criteria for the catalogue agent: category, price spread, how many
- Inputs needed from Alex, with what has and has not been confirmed
- Internal links to include
- For a refresh: what stays, what goes, what is added

Keep it to one page. The writer should not need to ask what the article is for.
