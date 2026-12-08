# Article specification

How an article is built so that it ranks in Google and is quotable by AI search. Read with `house-style.md`.

## Structure

1. **Title (H1).** The target query in natural words, under 60 characters where possible. Year only on annual buying guides.
2. **Answer first.** Two or three sentences that answer the query outright and name the top pick where there is one. This is what AI answers and featured snippets lift.
3. **Quick picks table** for buying guides: product, best for, price, link. Real HTML `<table>`.
4. **Sections under H2s** that each answer one question a searcher has. Take them from the brief's query list and the "People also ask" results, not from a template.
5. **Product entries.** Name, price from Shopify, who it suits, who it does not, one concrete reason. Link to the product page. Use the product's own photo.
6. **How to choose.** The decision factors, with numbers where they exist (lofts, weights, compression, waterproof ratings).
7. **FAQ.** Three to six real questions from the query data, each answered in two to four sentences.
8. **Author line.** Alex Whittle, with his role, and the date last updated. Use the wording in `seo/author.md`.

Skip any section that has nothing to say for the topic.

## On-page requirements

- Meta title up to 60 characters; meta description 140 to 155 characters, written for the click and not copied from the intro.
- URL handle: short, the query, no year, no "blog-" prefix, no numeric suffix. Refreshes keep their existing URL.
- One H1. H2 and H3 in order.
- Internal links: the main collection for the topic in the first third, every featured product, two or three related guides. Descriptive anchor text.
- At least one outbound link to a primary source where a fact needs one (R&A rules, manufacturer specification).
- Images: descriptive file names and alt text that says what is shown. Featured image 1200 x 675 or larger.
- Summary (excerpt) of one or two sentences.

## Products

- Only products that are active, published to the online store and in stock at the time of writing.
- Prefer products with depth of stock and a spread of prices.
- If fewer than four suitable products are in stock, the brief changes or the article waits.

## Refreshes

- Keep the URL. Change the year in the title and body, not the handle.
- Replace discontinued or out-of-stock products.
- Compare against the queries the page already gets impressions for in Search Console and cover the ones it answers badly.
- Record what changed and the date.

## Editor's checklist

The editor rejects a draft that fails any of these:

- [ ] Every price, specification and product name matches Shopify or the manufacturer today.
- [ ] Every product link resolves and the product is in stock.
- [ ] No testing or first-hand claim without Alex's confirmation in the brief.
- [ ] At least two of the "worth publishing" elements from the house style are present.
- [ ] The first two sentences answer the query.
- [ ] No other live page targets the same query.
- [ ] None of the banned phrases from the house style.
- [ ] Written for the shopper: no stock depth, unit sales, reporting periods, "listing says" or other shop-side language (house style, "Write for the shopper, not the shop").
- [ ] Meta title, meta description, handle, summary and alt text all present and within limits.
- [ ] Reads as British English throughout.
