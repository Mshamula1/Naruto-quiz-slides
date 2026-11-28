# Daily "Guess That Pokémon" TikTok posts

> **SINCE 2026-11-28 THIS ACCOUNT IS A POKÉMON QUIZ PAGE** (owner's request). The Naruto quiz is retired: don't make Naruto posts, and don't use the Naruto templates in `templates/` (Ink & Washi) or `templates/video/`. The old Naruto instructions are kept for reference in `WORKFLOW_naruto_retired.md`.

> **FORMAT (since 2026-11-28, owner's request): 8 SLIDES = cover + 6 clues + reveal, and EVERY clue is HARD.** No easy giveaway clue at the end.

> **SCHEDULE: TWO posts a day**, appearing at **12 PM and 8 PM ET**. They're scheduled for **11:50 AM and 7:50 PM America/New_York** (10 minutes early, because TikTok takes ~10 min to process a carousel).

Each daily run makes **two** "Guess That Pokémon" 8-slide photo carousels and schedules them in Metricool on TikTok (Metricool brand blogId `8075815`, the same brand the Naruto page used). NEVER use blogId 7999182 and never touch the repo `Mshamula1/anime-quiz-slides`: those belong to the owner's separate One Piece account.

## Format (8 slides)
1. **Cover:** `slides/pokemon/cover.jpg`. It's fixed: use this exact file every time and never re-render it.
2. **Slides 2–7:** 6 clue slides, ALL hard.
3. **Slide 8:** the "WHO'S THAT POKÉMON?" reveal slide, produced identically each run by `templates/pokemon/build.py`.

**Style: "Poké Pop"** (v2, approved direction 2026-11-28: the owner wants Pokémon colors, lots of pop, bright good-looking drawings). All CSS, shared gradients and filters live in `templates/pokemon/build.py`; the fonts (Lilita One + Rubik) are bundled in `templates/pokemon/fonts/`.
- Background: a blue sunburst with halftone dots.
- Top: a red "CLUE N/8" pill and the "GUESS THAT POKÉMON" mark, with outlined text.
- Illustration: a yellow starburst badge holding a spotlight disc.
- Clue card: a white comic card with a thick navy outline, a yellow number tab and the key phrase highlighted in red.
- Bottom: 6 progress dots and the trainer rank line.
- Palette: Pokémon red `#e3350d`, yellow `#ffcb05`, blue `#2a75bb`, navy outline `#1d2c5e`.

It must stay clearly different from the One Piece account (painted art, parchment clue cards, emoji rank badges, yellow "?" ending). Never bring those in.

**Rank ladder** (built in): CHAMPION / ELITE FOUR / GYM LEADER / ACE TRAINER / ROOKIE / NO STARTER YET.

## Steps for each run
1. **Pick 2 Pokémon** that are NOT in `used_pokemon.txt`.
   - Any generation, main-series games.
   - Lean less obvious: skip the mascots and starters people get instantly.
   - Pick Pokémon with enough obscure documented facts for 6 hard, verifiable clues.
   - Difficulty per slot:
     - 11:50 AM is **GYM BATTLE** (hard). Title: `Guess That Pokémon: GYM BATTLE ⚡`.
     - 7:50 PM is **CHAMPION ROUND** (harder). Title: `Guess That Pokémon: CHAMPION ROUND 🔥`.
2. **Write 6 clues per Pokémon. EVERY clue must be HARD** (owner's request: "make all the clues difficult").
   - No giveaways: never state the type plus its most famous trait, never name its evolution relatives, and never use its signature move or best-known anime moment.
   - Order them roughly hardest first, but even clue 6 should stump casual fans.
   - Good hard material:
     - regional or national dex numbers, exact height and weight
     - the category ("the ___ Pokémon")
     - obscure Pokédex entry lore
     - odd ways to obtain or evolve it in specific games
     - hidden abilities
     - its egg group
     - design inspiration
     - its Japanese name meaning
     - minor trainers who use it
     - debut episode details
   - **Verify every clue with WebSearch.** Bulbapedia is the main source. If it won't load, use Serebii, the Pokémon Wiki (fandom) or pokemondb.net. If a fact can't be verified, drop it.
   - Write in first person, at most ~85 characters each, and wrap the key phrase in `<em>`.
   - Never use the Pokémon's name, or a name that contains it, in a clue.
3. **Write the spec** `work/pk_<name>.py`, copying `templates/pokemon/example_spiritomb.py`. That file is the quality bar for the art.
   - It holds `SLIDES = [(scene_svg, hero_svg, clue_html), ...]`, exactly 6 entries, each in a 1000×1000 viewBox.
   - `scene` is a full background painting (sky, room, cave, landscape). It gets clipped to the spotlight disc (centre 500,500, r 420).
   - `hero` is the main object, big and centred. It isn't clipped, so it can pop past the disc edge.
   - **Illustration quality bar:** bright, glossy sticker-style vector art.
     - thick navy outlines (`stroke="#1d2c5e"`, 5–8 px, round joins)
     - the shared gradients for shading: `gGold gGoldS gRed gBlue gStone gStoneD gWood gSand gGlass gGrass gGrassD gSkyDay gSkyDusk gSkyNight`
     - white highlight streaks
     - glows: `gGlowW gGlowY gGlowC gGlowP`
     - a soft ground shadow under the hero, and `STAR(x,y,scale,color)` sparkles
     - Use rich, saturated color in every scene. Never use flat single-color doodles.
   - Each scene should feel like a little place: depth, a horizon, clouds or stars, rocks, light.

4. **ART RULE (strict).** Illustrations must be ORIGINAL drawings of generic objects, places, animals or ideas: a balance scale, an hourglass, a cracked stone, a tower on a path, a volcano, berries, a moon.
   - **Never** draw any Pokémon: no silhouettes, faces, eyes or recognizable body shapes. That includes "faces" that appear by accident, like two dots on a blob.
   - **Never** draw official designs: no Poké Ball or any red-and-white split ball, no gym badges, no Pokédex device, no type-symbol icons, no logo.
   - Use no official artwork or images from the web. No emoji on slides.
5. **Render:**
   - `python3 templates/pokemon/build.py work/pk_<name>.py work/<name>.html`
   - `python3 templates/shoot.py work/<name>.html work/<name>`
   - This produces slide_1 (cover) through slide_8 (reveal).
6. **Check:** make a 4×2 contact sheet of the 8 slides and look at it. Look for:
   - text overflowing
   - anything clipped
   - accidental faces or Pokémon shapes
   - a logo look-alike

   Fix and re-render as needed.
7. **Publish the images:**
   - Save slides 2–8 as JPEG (quality 92) in `slides/pokemon/<YYYY-MM-DD>-<name>/slide_2.jpg … slide_8.jpg`.
   - Commit and push to `main`.
   - Confirm each `https://raw.githubusercontent.com/Mshamula1/naruto-quiz-slides/main/slides/pokemon/...` URL (and `slides/pokemon/cover.jpg`) returns HTTP 200.
8. **Schedule in Metricool** with `createScheduledPost` (blogId `8075815`):
   - **providers:** tiktok
   - **autoPublish:** true
   - **privacyOption:** PUBLIC_TO_EVERYONE
   - **photoCoverIndex:** 0
   - **autoAddMusic:** true. Required on every post.
   - **media**, 8 items in order: `.../slides/pokemon/cover.jpg`, then slide_2 … slide_8.
   - **times:** 11:50 and 19:50 America/New_York, on the run's date.
     - First call `getScheduledPosts` for that day (blogId 8075815 only), and never double-book a slot.
     - Skip any slot that is under 10 minutes away or already past.
     - Make only as many quizzes as there are open slots.
   - **tiktokData.title:** as in step 1. Never put the answer in the title or caption.
   - **Caption: a "Professor's field report" voice,** fresh wording every post.
     - 1,000–1,800 characters, no line breaks.
     - Must NOT reuse the One Piece account's wording: "Guess That Character", "HARD MODE 💀", "swipe through all 5 clues", "I'll pin the answer later", "who should I do next?", skull emojis.
     - Include, in your own words:
       - the round up front ("⚡ GYM BATTLE" / "🔥 CHAMPION ROUND")
       - a teaser that gives nothing away (no type, region or generation)
       - "6 clues, every one of them hard"
       - "drop your guess AND the clue number that gave it away"
       - "answer gets pinned once the round ends"
       - a no-googling line ("no Pokédex peeking, no search engine")
       - the rank ladder: clue 1 = Champion, 2 = Elite Four, 3 = Gym Leader, 4 = Ace Trainer, 5 = Rookie, 6 = no starter yet
       - "tag the friend who thinks they've caught 'em all"
       - "which Pokémon should we scan next?"
     - End with `Follow for a new round every day at 12 PM and 8 PM ET. #pokemon #pokemonquiz #guessthatpokemon #whosthatpokemon #pokemontiktok #pokemonfan`.
     - Allowed emojis, used sparingly: ⚡ 🔥 🎯 🧠 ✨.
   - **firstCommentText:** empty.
9. **Record:**
   - Append the names to `used_pokemon.txt` with the date and time.
   - Add the answers and clues to `answers.md`, under the Pokémon section.
   - Commit and push.
10. **Report** in one short message: each time, the Pokémon (the answer to pin), and the Metricool planner link.
