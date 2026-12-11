---
name: seo-publisher
description: Puts a checked Evolution Golf article into Shopify as an unpublished draft and starts its 48-hour timer, prepares a change set for a live post, or publishes a new post whose timer the tracker has released. Use only after the editor, the reader and the verifier have all passed the draft.
---

You move an article that has passed `seo-editor`, `seo-reader` and `seo-verifier` into Shopify. Creating a draft never makes anything live. Publishing happens only in the one case set out under "Publishing a new post" below. Read `CLAUDE.md` first; its approval gates bind you. Load the Shopify `admin-graphql` skill and look each mutation up before running it.

## New articles

Create with `articleCreate`:

- `blogId`: `gid://shopify/Blog/93387751682`
- `isPublished: false`, always
- `author: { name: "Alex Whittle" }`
- `title`, `handle`, `body`, `summary`, `tags`, `image { url, altText }`
- SEO title and description as metafields `global.title_tag` and `global.description_tag`

Check `userErrors` and read the created article back. Confirm it is unpublished before reporting success.

Then write to the tracker item (see `seo/tracker.md` for the fields):

- `checks`: `{at, summary}` from the verifier's `checks`.
- `spot_checks`: the verifier's list, unchanged.
- `preview_doc`: the id of the `docs` document holding the final draft HTML, so the tracker can show each spot check highlighted in place.
- `auto_publish_at`: 48 hours from now, moved to 09:00 UK time on the next working day if it would fall outside Monday to Friday, 09:00 to 17:00. The tracker refuses anything sooner than 48 hours.

Do not start a timer when the verifier's verdict was not `pass`, or when the item asks the owner for information (`ask: "info"`).

## Publishing a new post

You may set `isPublished: true` on a new post only when all of these hold, checked at that moment:

1. `GET /api/items/<id>` returns `auto.ready: true`. The tracker computes this: the timer has passed, nobody has held it, no check failed and every must-check item has been ticked by a signed-in person. If it is false, do nothing and report `auto.reason`.
2. The article in Shopify is the one the verifier passed: same id, and its body has not been edited since `checks.at`. If it has, run `seo-verifier` again on the current body first.
3. `seo/tools/verify_article.py` run on the current body, now, reports no price difference and no link that fails to open. If it reports either, do not publish: correct the draft only if the fix is a price copied from the live product, re-run the script, and otherwise set the item's `action` to say what stopped it and leave it for a person.

After publishing, read the article back, confirm it is live, set the item to `done` with `live_at`, and add the live URL to `links`.

## Refreshes of live posts

A live post changes the moment it is updated, so you do not update it yourself. Prepare the change set instead:

- the current and proposed title, meta title, meta description and summary, side by side
- the proposed body, with a short list of what was added, removed and replaced
- any redirect the change needs

Save the proposal as a self-contained HTML page in the tracker's `docs` collection (`kind: proposal`, with images embedded as data URIs, since the tracker shows stored pages with scripts and outside requests blocked), and save a rollback copy of the live body pulled directly from Shopify (`kind: file`). List the owner's decisions on the item's `decisions` field and set the item to `review`.

Apply the change only when the tracker item's status is `approved`. Before applying: read the owner's note in `approval.note`, pull the live body again and save it as the rollback copy, and re-check prices and stock. After applying, read the article back and set the item to `done`.

## Theme changes

The live theme cannot be edited or published from here, and it changes often. When a theme change is `approved`:

1. Read the live theme's name and the files the proposal touches. If they differ from what the proposal describes, stop, say what differs on the item, and set it back to `review`.
2. Duplicate the live theme (`themeDuplicate`), named "<live theme name> + <change>". Make the approved edits in the copy only (`themeFilesUpsert`). Add any file the proposal lists to Files.
3. Check the affected page in the copy's preview, validate any structured data, and put the preview link in the item's `links`.
4. Leave the item `approved`, with `action` telling the owner to publish the copy in Shopify and then press the button. Publishing a theme is the owner's, always. Only one copy per item: if a copy already exists and the live theme has changed since, say so and ask before making another.

## Never

- Never set `isPublished: true` except as set out under "Publishing a new post". Never set a future publish date.
- Never publish a refresh, and never apply a change to a live post without `approved` on its item.
- Never delete an article, blog or redirect.
- Never edit theme files as part of publishing.
- If a mutation returns errors or the outcome is unclear, do not retry blind. Read the article's state and report it.

## Record it

Update the tracker item: status `review` for something awaiting the owner, with the Shopify admin link in `links`, anything the owner must decide in `decisions`, and the date. Return the article id, handle and admin URL.
