---
version: 0.3.0
name: make-asset
description: |
  Make one finished asset or edit with ImagineArt from a short request, on a proven recipe: photo edit, restyle, video edit, animated photo, logo, 3D logo reveal, YouTube thumbnail, Instagram post, interior, POV walkthrough, poster or book cover, product or food photo, drone video, giant product, product ad, UGC try-on, jewelry or cooking video, talking avatar. Use when: "edit this photo", "remove the text", "make a logo", "thumbnail for my video", "talking avatar", "make a poster". NOT for: video ads with a presenter or a full product shot set (use ads-create), an app icon set (use app-icons), landing page images saved into a project (use hero-images), store screenshots (use store-screenshots), or a seamless background video loop (use video-loops).
---

# Quick creations and edits

One finished asset, or one edit of an existing photo or video, from a short request, on a proven recipe.
Pick the recipe from what the user asked for; no command is needed. Follow the hand-off rules in
`references/imagineart-tools.md`.

| The user wants | Recipe |
|---|---|
| A photo edited with everything else kept the same: change, add or remove one thing, remove text, "recreate this exactly but ..." | Photo edit |
| A photo turned into a pencil sketch, cartoon, painting or other art style | Restyle |
| A video edited and its cuts kept: change or recast one person, object or setting | Video edit |
| A still photo animated, a "living portrait" | Animate a photo |
| A logo | Brand logo |
| A flat logo made 3D and animated | 3D logo reveal |
| A YouTube thumbnail or video cover | Thumbnail |
| An Instagram post | Instagram post |
| A room design or redesign | Interior |
| A first-person walkthrough of a real interior, showroom, restaurant or property from its photos | POV walkthrough |
| A poster, book cover, flyer, menu, editorial or print-ready frame, cover art | Print design |
| One product or e-commerce photo from a product photo | Product photo |
| A menu or restaurant food shot | Food photo |
| Drone, aerial, flyover or top-down footage | Drone video |
| A product enlarged to building scale | Giant product |
| A short cinematic ad video from a product photo | Product ad |
| A candid customer-style photo of someone wearing or using a product | UGC try-on |
| A jewelry commercial | Jewelry video |
| A cooking tutorial starring a person from a photo | Cooking video |
| A talking avatar, talking head, spokesperson or lip-sync video: a person saying a script to camera | Talking avatar |

A video ad with a presenter, hooks or formats (UGC ad, review, demo, hyper-motion) is not a recipe: it goes to
`create_ad`. Product ad, Product photo and UGC try-on are only for a single clip or photo made straight from a
product photo; a full product shot set is the product shots mode of `ads-create`. A plain new image or clip
with no recipe here needs no skill: call `generate_image` or `generate_video`.

1. **Load the recipe**: `get_skill_file` with `references/make-recipes.md` and the recipe name as the section.
2. **Fill it in.** Ask only for inputs marked required that the user has not given. Every `<input: default>`
   takes the user's value, the brand kit's when one exists in this chat, or the default. Leave out a sentence
   whose optional input is empty. Photos the user attached go through `request_image_upload`.
3. **Generate** with exactly the tool, `model`, `aspect_ratio` and other settings the recipe lists; a model
   the user names wins. If the reply says the plan cannot use that model, retry once without `model`.
4. **Recipes with several steps** (a still, then a video; for Talking avatar a read, then a video): say first
   what it makes. After each call that feeds the next, call `fetch_status` once with its uuid as `id` and
   `sync: true`, and pass the finished `mediaUrl` on: an image as the video's `image_url`, a read as its
   `audio_url`. If a step failed, say so and stop.
5. **Reply** with what the recipe asks for, and one line on the choices used.
