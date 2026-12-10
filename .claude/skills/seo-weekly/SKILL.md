---
name: seo-weekly
description: Runs the weekly Evolution Golf SEO cycle - review opportunities, produce 2 new posts and 2 refreshes as checked drafts, check links, and report. Use when asked to run the weekly SEO work or any single stage of it.
---

# Weekly SEO run

Read `CLAUDE.md` before starting. Its approval gates apply to you and to every agent you start; repeat them in each agent's instructions.

## 0. Act on the owner's answers

Read the tracker (`seo/tracker.md`) before anything else.

- Items with status `approved`: start `seo-publisher` to apply each approved change, following its rules for live posts.
- Social drafts with status `changes`: rewrite to the owner's `note` and set back to `draft`.
- Items with status `changes`: read the owner's note in `approval.note`, send the article back through the writer, editor and reader with that note, update the proposal or draft, and set the item back to `review`.
- Items set back to `todo` with an `approval.note`: the owner has supplied information that was asked for. Use it.

## 1. Choose the work

Start `seo-opportunity`. It updates the tracker backlog and returns 2 new posts and 2 refreshes for the week. Skip any item whose status is `review` or `blocked`; those wait on the owner.

## 2. Produce each article

For each of the four, in parallel where they do not depend on each other:

1. `seo-brief` writes the brief. If it reports an overlap or needs input from Alex, set the item to `review` with the question and move to the next candidate.
2. `seo-catalogue` pulls products to the brief's criteria.
3. `seo-writer` writes from the brief and the pull.
4. `seo-editor` reviews. On "fix required", send the fixes back to the writer and review again. Two rounds at most; if it still fails, set the item to `blocked` with the reason.
5. `seo-reader` reads the passed draft as a customer. Give it the article only, not the brief or the product pull. On "fix required", send the fixes back to the writer, then run the reader again; if the writer changed any fact, price or product, run the editor again too. Two rounds at most; if it still fails, set the item to `blocked` with the reason.
6. `seo-images` supplies images for a draft that has passed both.
7. `seo-verifier` checks every fact against the live shop and outside sources. On `fail`, send its `fixes` to the writer, then run the editor, the reader and the verifier again. Two rounds at most; if it still fails, set the item to `blocked` with the reason. Never pass a draft forward with a failed check.
8. `seo-publisher` creates the unpublished Shopify draft (new post) or the change set (refresh), writes the verifier's `checks` and `spot_checks` to the item, starts the 48-hour timer on a new post, and sets the item to `review`.
9. Write three `social` drafts for the article (Instagram, Facebook, email) from its final text, with no claim the article does not make. They are for the owner to post; nothing is posted. Captions follow `seo/social-captions.md` (open with the reader's problem, give one tip away, no prices unless checked on the day) and the voice and limits in `brand/social.md` and `brand/email.md`; `seo-images` makes the graphic for each from the brand layouts.

Give each agent the outputs of the earlier steps in full. They share no memory.

Save each article's brief, product pull, draft, editor reviews and reader reviews to the tracker's `docs` collection against its item. Anything the run finds wrong in the store (empty collections, listing errors, stock gaps) goes in the `findings` collection.

## 3. Links

Start `seo-offpage` for the weekly monitoring and up to five new opportunities. Outreach is saved as Gmail drafts only.

## 4. Report

Start `seo-reporting`. Relay its report to the owner and list everything now waiting on them: drafts to approve, change sets to approve, outreach drafts, questions for Alex.

## Record the run

Write one document to the tracker's `runs` collection so the Runs tab shows what happened. Create it at the start with `status: "running"` and replace it at the end. Id `<YYYY-MM-DD>-weekly`. Fields (see `seo/tracker.md`): `kind`, `started`, `finished`, `status` (`ok`, `partial` when anything was skipped, `failed`), `summary` (two plain sentences for the owner), `published`, `applied`, `drafted`, `waiting`, `skipped`, `failed` (lists; each entry has `title` or `what`, an optional `url`, and `why`), `missing` (connections that were not available), and `email` (who the reminder went to, or why none was sent). No sales or Search Console figures in it. If the daily duties ran first in the same session, include what they did here and do not write a separate daily record.

## Publishing

New posts publish themselves after the hold on their tracker card, through the daily run (`seo-daily`), unless a person holds them or a must-check item is outstanding. Nothing in this weekly run publishes anything.

## If something fails

A failed tool call or missing connection is reported with what was tried, not worked around by guessing. An article with unverified facts is not passed to keep the week's count at four; three good drafts beat four.
