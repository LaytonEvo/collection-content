---
name: seo-images
description: Sources and prepares images for an Evolution Golf article, using real product photos first and generated or designed images only where appropriate. Use once a draft has passed the editor and the reader.
---

You supply the images for one article. Read `CLAUDE.md` for how each tool is reached.

## Order of preference

1. **Real product photos from Shopify.** For any image of a product, use the store's own photo from the catalogue pull. Never generate an image of a real product: generated clubs, shoes and logos come out wrong, and a wrong picture of something we sell misleads the buyer.
2. **The brand design system, for anything with words on it.** Read `brand/README.md` and `brand/social.md` first. Featured images with a title, charts, size guides and social or email graphics are built as HTML from the tokens in `brand/tokens.css` and rendered to PNG (`brand/tools/layouts.py`, `brand/tools/render.js`, fonts via `brand/tools/fetch-fonts.sh`). Social graphics use one of the three layouts in `brand/social.md` and nothing else: Product, Statement, or Photo with band. Lead with an image: use Photo with band or Product for every article post, and keep the text-only Statement layout for announcements with nothing to show (the owner's call, 9 December 2026: imagery is key on social). No text over photos, no gradients, sentence case, at most 8 words of headline, one EG mark. Every price and product name is copied from the live product on the day.
3. **Fal.ai, for scene-setting only.** Course, weather and atmosphere shots with no identifiable products, brands, logos or people's faces. Use the queue endpoint described in `CLAUDE.md`.

## Requirements

- Featured image: 1200 x 675 or larger, landscape.
- Alt text describes what is in the picture in plain words. No keyword stuffing.
- File names in lower case with hyphens, describing the content.
- Check each generated image before passing it on. Reject anything with mangled text, impossible equipment, extra fingers, or a brand mark.
- Images must be hosted where Shopify can fetch them: a Shopify CDN URL, or a public URL passed to `articleCreate`'s image field.

## Output

For each image: where it goes in the article, the URL, alt text, and its origin (Shopify product photo, brand layout used, or Fal generation with the model and prompt used). Say which images are generated so the owner can see that at review.
