# Review 2026-12-18 (independent reviewer)

## v8-poinsettia video (Instagram Reel): **FIX** (do not post as is)

Good: it opens on the real bloom (motion from about 1.0 s), the steps are clear, the bloom is satisfying and it ends on finished flowers. No warped hands, extra fingers, garbled text or duplicated pieces in the frames I checked. The cuts at 3.4 s (wider framing) and 5.46 s (square to star) read as normal jump cuts. Audio: 1080x1920, 30 fps, 13.03 s. No silence (silencedetect at -40 dB found none). The music dips before the reveal (8.8-10.1 s, mean -19.7 dB) and lifts on it (10.1-12.3 s, mean -14.2 dB, the loudest section), so the sync on the reveal works.

Blocking:
1. **Glitch at the 9.4 s cut: the first flower shrinks to about half its size.** At 9.0-9.3 s it fills the plate. At 9.4 s it covers about half the plate, and the hands holding the folded bud vanish in the same frame. This is the size change plan.json says was cut out (15.1-16.4 s in the source), but cutting around it doesn't hide it: every frame after 16.4 s has the small flower, so any cut into that part shows the jump.
   Fix: drop the 16.4-20.0 s second-bloom segment. End with the opening bloom again (source 0.6-3.4 s, x1.0), hard-cut in right after the bud is folded (around 9.2-9.4 s output). This is also what Formula A actually asks for ("last 3 s the trick again, same shot as the opening"), which the current ending doesn't do (it's a wider, cluttered shot with two flowers). Then re-run `tools/music.py` with the new `--reveal` (the first frame where the bloom opens in the end segment) and `--cuts`. Redraw the waveform and check that the hit lands on the reveal and there's no dead air.
2. **The video skips the hardest step (square to 8-point star at 5.46 s), and the caption doesn't explain it either.** That fails CREATIVE test 2 (can you do it tonight from the post alone). Fix in the caption, step 1, replace with:
   `1. Fold a red paper square in half, in half again, then into a triangle. Cut a point across the wide end and unfold: an 8-point star. Glue a little yellow circle in the middle.`

Caption, also fix:
3. Use the product's exact name: "The Blooming Flower template" -> "The Blooming Paper Flowers template".

Caption checks that pass: the sampler link `payhip.com/b/uJxGl` matches BRAND.md. The caption is honest that the poinsettia is #7 printed on red paper, not a separate template. Scissors safety line is there. The AI line is there ("Video is an AI-generated example of the craft."). No claim that a real child made it. No numbers or testimonials. 2 emojis, 5 relevant hashtags. Hook, steps and CTA are in order.

Not blocking (recommended):
- 0-1.0 s is a still bud. Trimming the first 0.5 s would put motion on frame 1. If you do, shift the reveal and cuts to match.
- DAILY.md wants the caption to *end* with the AI line. It currently sits before the hashtags. Either move the hashtags above it, or confirm the hashtags-last order is accepted.
- At publish time: set instagramData.isAiGenerated, don't send audioConfiguration. "Tap the link in our bio" is only true if the IG bio links to the sampler (I couldn't verify this from the repo).

Formula claim (plan.json "A"): the opening matches (payoff first, then a fast how-to). The ending only matches after fix 1.

## v8-poinsettia cover: **PASS**

Finished poinsettia in a white bowl on a plain dark mat, saturated red. One short line, "Drop it in water...", sits inside the centre square and is fully readable in the 9:16, 4:5 and 1:1 crops. No logo or frame. Small water droplets on the petals back up the line. (Nit: the text slightly overlaps the top petal tip. It's still readable.)

## Re-review (after fixes)

### v8-poinsettia video: **PASS**
- **Fix 1 (size jump at the old 9.4 s cut): done.** The file is 1080x1920, 30 fps, 11.60 s. I checked it at 10 fps around 8.56 s. The last build frame (hands folding the bud) hard-cuts to the close opening shot (closed bud in the plate). Because it's a clearly different framing, it reads as a cut, not as an object changing size. The bud stays the same size and nothing teleports through the end bloom (9.0-11.6 s). The second-flower segment is gone.
- **Formula A now matches:** the trick first (bloom from about 0.5 s), then a fast how-to (cut, star, centre, fold), then the same opening shot blooming again. It ends on the open flower, and the loop back to the closed bud is clean. The opening still is now about 0.5 s, which is better.
- **Music:** silencedetect at -40 dB found no silence. Before the reveal (8.56-9.4 s) the mean is -20.2 dB. From the reveal on (9.4-11.6 s) it lifts to -14.8 dB, with peaks of -1.6 dB, the loudest stretch of the video. The hit lands on the 9.4 s reveal. The waveform matches.
- **Fix 2 (caption step 1, star instructions): done.** The wording matches my fix.
- **Fix 3 (template name): done.** It now says "Blooming Paper Flowers".
- **AI line:** it is now the last line of the caption.
- **Caption re-checked:**
  - The sampler link `payhip.com/b/uJxGl` matches BRAND.md.
  - The poinsettia is described honestly as #7 printed on red paper.
  - The scissors safety line is there.
  - There's no claim that a real child made it.
  - 2 emojis, 5 hashtags.
- **plan.json:** cut, reveal_s 9.4, cuts 2.9/4.96/8.56, duration 11.61 and the music offset are all updated and consistent with the file.
- **At publish (unchanged):** set instagramData.isAiGenerated and don't send audioConfiguration. Also make sure the IG bio link goes to the sampler.

### v8-poinsettia cover: **PASS** (unchanged)
