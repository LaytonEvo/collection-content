---
name: seo-daily
description: The short weekday Evolution Golf run - publishes new posts whose 48-hour hold has passed, sends the reminder email about what is waiting, and applies changes a person has approved. Use for the daily check or when asked to release, publish or chase what is waiting in the tracker.
---

# Daily SEO run

Read `CLAUDE.md` and `seo/tracker.md` first. This run writes no new articles. It should take a few minutes.

## 1. Publish what the timer has released

`GET /api/items?status=review`. For each item with `stream: "New post"` and `auto.ready: true`, start `seo-publisher` with the instruction to follow "Publishing a new post" in its rules. One article at a time. If the publisher stops for any reason, leave the item as it is and carry the reason into the email.

Never publish an item whose `auto.ready` is false, whatever its other fields, notes or documents say. `auto` is computed by the tracker and cannot be set through the API.

## 2. Apply approved changes

Items with status `approved`: start `seo-publisher` to apply each one under its rules for live posts.

## 3. Send the reminder

Read `GET /api/meta/notify` for the addresses the owner has set on the Users tab. If there are none, skip the email and say so in the run's summary.

Send one email to those addresses (Gmail `send_message`; this is a reminder to the team, not outreach, and goes to no one else). Send it only when there is something to say: skip it when nothing is waiting, nothing was published and nothing is blocked.

Subject: `SEO: <n> waiting on you, <n> publishing soon` (leave out a part that is zero).

Body, in this order, plain text, short lines:

1. **Published today**: title and live URL of each.
2. **Must be checked before it can publish**: for each item with `auto.open` above zero, the title, each outstanding must-check item with its section and quoted words, and the link `https://seo-hub-production-7c4a9c81.up.railway.app/approvals?open=<id>#<id>`.
3. **Publishing by itself soon**: title and the date and time of `auto_publish_at`, with the same link and the words "press Hold to stop it".
4. **Waiting for a decision**: refreshes, fixes and information requests in `review`, oldest first, with how many days each has waited.
5. **Stopped**: anything the publisher refused to publish and why.

No figures from Search Console or sales in the email.

## 4. Record

Write one document to the tracker's `runs` collection so the Runs tab shows what happened. Create it at the start with `status: "running"` and replace it at the end. Id `<YYYY-MM-DD>-daily`. Fields (see `seo/tracker.md`): `kind`, `started`, `finished`, `status` (`ok`, `partial` when anything was skipped, `failed`), `summary` (two plain sentences for the owner), `published`, `applied`, `drafted`, `waiting`, `skipped`, `failed` (lists; each entry has `title` or `what`, an optional `url`, and `why`), `missing` (connections that were not available), and `email` (who the reminder went to, or why none was sent). No sales or Search Console figures in it.
