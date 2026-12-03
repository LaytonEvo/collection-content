---
name: seo-weekly
description: Runs the weekly Evolution Golf SEO cycle - review opportunities, produce 2 new posts and 2 refreshes as drafts for approval, check links, and report. Use when asked to run the weekly SEO work or any single stage of it.
---

# Weekly SEO run

Read `CLAUDE.md` before starting. Its approval gates apply to you and to every agent you start; repeat them in each agent's instructions.

## 1. Choose the work

Start `seo-opportunity`. It updates the tracker backlog and returns 2 new posts and 2 refreshes for the week. Skip any item whose status is `review` or `blocked`; those wait on the owner.

## 2. Produce each article

For each of the four, in parallel where they do not depend on each other:

1. `seo-brief` writes the brief. If it reports an overlap or needs input from Alex, set the item to `review` with the question and move to the next candidate.
2. `seo-catalogue` pulls products to the brief's criteria.
3. `seo-writer` writes from the brief and the pull.
4. `seo-editor` reviews. On "fix required", send the fixes back to the writer and review again. Two rounds at most; if it still fails, set the item to `blocked` with the reason.
5. `seo-images` supplies images for a passed draft.
6. `seo-publisher` creates the unpublished Shopify draft (new post) or the change set (refresh) and sets the item to `review`.

Give each agent the outputs of the earlier steps in full. They share no memory.

## 3. Links

Start `seo-offpage` for the weekly monitoring and up to five new opportunities. Outreach is saved as Gmail drafts only.

## 4. Report

Start `seo-reporting`. Relay its report to the owner and list everything now waiting on them: drafts to approve, change sets to approve, outreach drafts, questions for Alex.

## If something fails

A failed tool call or missing connection is reported with what was tried, not worked around by guessing. An article with unverified facts is not passed to keep the week's count at four; three good drafts beat four.
