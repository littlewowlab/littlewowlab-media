# Review: 2026-12-29, v11-straw-rocket (Instagram REEL, planned Fri 2027-01-01 19:00)

Reviewer: independent (did not make this). Checked: plan.json, BRAND.md, CREATIVE.md, Formula A, brief #12, v11-contact.jpg (every frame), v11-waveform.png, cover, 9:16 / 4:5 / 1:1 crops.

**Overall: FIX. Do not publish as is.** All three items need a fix. The fixes are re-cut, re-cover and caption text changes only. None needs a new Gemini clip.

---

## 1. Video (v11-straw-rocket-music.mp4): FIX (blocking)

What works:
- Scroll-stop: the red rocket leaves the straw at 1.0 s. That's real WOW motion inside 2 s.
- Formula A shape: it opens on the trick, then the tutorial, then the same red-launch shot at the end, so it loops.
- Hands look normal in every frame (5 fingers, no melting). The 4.61 s cut from crumpled paper to the finished rocket reads as a time-skip edit. The 3.75-4.5 s squish is borderline but passes at reel speed.

Blocking problems:
1. **The payoff fizzles and the physics is wrong (6.51-8.42 s, the blue "launch", which is also the 7.7 s music reveal).** From 6.5 s a bent straw end sticks out of the left side of the blue rocket at fin height. That is the exact glitch the cut notes say they skipped (source 7.4-10.0, "straw appears beside the rocket"), and it is still in source 10.0-11.65. A straw can't come out through the rocket wall, and if it is beside the rocket, blowing can't launch it. The rocket then rises only a little (7.75 s) and sags back tilted onto the bent straw (8.25 s). The music hit lands on a rocket that doesn't fly. This fails CREATIVE test 3 (payoff) and the impossible-physics rule.
2. **Pencil turns into a straw (6.25 → 6.5 s).** The framing and hands don't change, but the wooden pencil under the rocket becomes a white straw. The cut doesn't hide it, so it reads as a morph, not an edit.
3. **Straw changes shape after the final launch (10.0 → 10.25 s).** The straw is straight while the rocket leaves, then it is bent at the top with no hand movement. This is held for about 0.8 s and it is the loop frame.
4. **No on-screen text at all.** The plan says "none in the video (formula A)", but that's wrong. Formula A calls for "1-word labels". CREATIVE also requires a hook of 8 words or fewer in 0-2 s and a CTA in the last 2 s. With no labels and no hook, the "can do it tonight" test depends entirely on the caption.

Exact fix (re-cut with tools/render.py / tools/music.py, same source clip):
- Delete the blue-launch segment entirely (source 10.0-11.65, cut 6.51-8.42).
- New order: red launch 16.6-17.9 (same crop) → roll 1.5-2.9 → shape 3.3-5.4 → finished blue rocket on pencil 5.5-7.0 (stop before anything near 7.4) → red launch again, same crop, **source 16.2 to about 17.95, ending as soon as the rocket clears the frame and before the straw bends**. Optionally run the final 0.35 s at 0.5x as the slow-mo payoff.
- Re-sync music so the hit/section change lands on the **final red launch** (it's the only launch that really flies). Craft sound stays at -12 dB underneath.
- Add text in the middle band (clear of the top 12% and bottom 28%), same font as the cover:
  - 0-1.3 s: `3, 2, 1... launch 2027!`
  - roll shot: `Roll`
  - shape shot: `Tape`
  - finished-on-pencil shot: `Add a straw`
  - final launch (last ~2 s): `Save for a snow day`
- Length will be about 9 s. CREATIVE asks for 12-20 s, but the owner rule says the formula overrides, and Formula A sets no length. The current cut is already 11 s, so this is not blocking. If the renderer allows, slow the roll and shape shots to 0.85x to get closer to 10-11 s.
- After re-rendering, make a new contact sheet and check that no frame shows a straw outside a rocket or a pencil/straw swap.

## 2. Cover (v11-straw-rocket-cover.jpg): FIX (blocking)

- Text "3, 2, 1... launch 2027!" (5 words) is bold, readable, and survives all three crops (9:16, 4:5, 1:1). It sits inside the centre square and just above the bottom 28%. The rocket collection gives good saturated colour. Good.
- **Problem:** the bent white straw pokes out diagonally from behind the blue rocket's left fin while the straight straw runs below it. This is the same glitch as video problem 1, and the cover is its largest, most-viewed frame. Any parent who has made one will see that the rocket isn't on the straw. Also, in the 1:1 crop the nose cone touches the top edge.

Exact fix: re-run tools/cover.py on a clean frame and keep the same text:
- Preferred: the finished blue rocket upright on the pencil, **source ≈ 5.6-6.0 s** (looks like cut frames 4.75-5.25 s: rocket straight, both hands, collection row above, no straw).
- Alternative: the red rocket on the straight straw, source ≈ 16.6-16.8 s, but only if the full uncropped frame's top row has no missing or duplicate rocket.
- Leave about 60 px of headroom above the nose cone in the 1:1 crop. Check all three crops again.

## 3. Caption: FIX (text only)

- Line 1 has the wrong timing. "Count down to 2027" goes out on **Jan 1 at 19:00**, when the countdown is already over. The cover's "launch 2027" still works ("launch the year").
- Will the steps make a working rocket? **Yes.** Roll on a pencil (just wider than a straw), tape the seam, seal the tip airtight, add fins, remove the pencil, slide it onto the straw, blow. That's the standard method, and the airtight-tip note is the key detail. One gap: "a strip of paper" has no size, and a long narrow strip spirals instead of making a tube. Give a size and say "not too tight" so it slides off the pencil.
- Safety: "Don't aim at people or pets" and the scissors note are accurate and enough.
- Handles/links: none in the caption. "link in bio" is correct for Instagram. Coupon WOWFAMILY = 30% matches BRAND.md. "one of 30 screen-free projects", "Make It WOW!" and "5–10" are all accurate. No invented numbers, testimonials or child claims.
- Hashtags: 6, all relevant. OK.
- AI disclosure: caption line present, and `instagramData.isAiGenerated: true` is set. OK.
- Emojis: 2. OK.

Exact replacement caption:

```
Launch 2027 with a rocket your kids fly with one breath 🚀

1. Roll a 4 x 5 in (10 x 12 cm) piece of paper around a pencil, not too tight, and tape the seam. Twist the top into a point and tape it shut so no air gets out.
2. Tape on three paper fins. Slide out the pencil.
3. Slip the rocket over a straw, aim at the ceiling and blow hard. 3, 2, 1...

Don't aim at people or pets. Grown-ups: help little ones with the scissors.

Straw Rockets is one of 30 screen-free projects in Make It WOW!, for kids 5–10 (link in bio). Code WOWFAMILY = 30% off.

Save this for the next snow day 👇

#newyearcrafts #kidscrafts #strawrockets #winterbreak #screenfreeactivities #craftsforkids

Video is an AI-generated example of the craft.
```

---

## Hard rules
AI flag: set. No real child or face: OK. No fake engagement or invented claims: OK. No money spent. Nothing private is in the files reviewed. 1 post (under 5). Publishing on Jan 1 uses January's budget (December is 20/20). That's fine.

**Gate:** publish on Jan 1 only after the re-cut video, the new cover and the replacement caption are in place, and a fresh contact sheet and crop check show none of the glitches listed above. If the re-cut can't be made before the Jan 1 run, drop this post and use the brief's fallback (fortune teller to TikTok).

---

# Re-review (2026-12-29, regenerated files)

Read again: plan.json, the new v11-contact.jpg (9.1 s, 4 fps), v11-waveform.png, the cover and the 3 crops.

**Overall: one small FIX left on the video. It's a re-render only, with no new clip and no change to the music offset. Cover and caption PASS.** Once the video fix is in and a fresh contact sheet looks clean, this is a PASS for Jan 1.

## Video: FIX (two small re-render fixes)

Fixed and confirmed:
- The blue launch, the straw poking out beside the blue rocket, and the pencil-to-straw morph are all gone.
- The final launch ends with the straw still straight (8.75 s). That frame loops cleanly to the opening.
- Steps and hands look clean. Moving from the blue rocket on the pencil (6.5 s) to the zoomed red rocket on the straw (6.75 s) reads as a new shot, not a morph.

Still wrong:
1. **The straw end sticks out of the red rocket's nose at 6.75-7.25 s** (source 15.9 to about 16.4, which is earlier than the 16.2 I gave last time). A white stub shows at the top right of the nose cone. That means the straw is poking through the tip the caption says to seal airtight, so it's impossible physics on the payoff shot. **Fix: start the final segment at source 16.5** (16.5-17.5 x1.0, then 17.5-17.95 x0.6). That's about 0.3 s shorter, so the total is about 8.8 s, which is fine. While you're at it, check the opening at full resolution around source 17.1 (cut 0.5 s): there may be a tiny white tick beside the nose. If it's visible on a phone, start the opening at 16.6 but cut the hold to 0.3 s before the launch.
2. **Two text lines run almost the full frame width.** "3, 2, 1... launch 2027!" and "Save for a snow day" each span about 93% of the width at y 0.58. Instagram's like/comment/share buttons sit at the right edge from about mid-height down, so "2027!" and "day" will collide with them. **Fix: wrap both lines in two, the same way as the cover, and keep the text inside x 0.10-0.82:**
   - `3, 2, 1... launch` / `2027!`
   - `Save for a` / `snow day`
   "Roll", "Tape" and "Pop it on a straw" are short enough. All the text has a dark outline and reads clearly over the hands and the blue paper. No text covers the rocket during the launches.

Your specific questions:
- **Music hit on a reveal 0.6 s before the end: holds up, PASS.** The red line sits on a visible transient. The fade starts after it, so the hit is heard and the fade then works as the ending "button". On a loop, the opening launch at 1.0 s lands on a hit too (orange line). One non-blocking note: the tallest peak in the end section is about 0.3 s *before* the red line (around 8.2 s). If music.py's onset check confirms 8.5 s is the hit, keep offset 21.92. If it's off by a beat, set the offset to 21.59. After fix 1 shortens the cut, recompute the reveal time and re-sync to the new launch frame.
- **"Pop it on a straw" over the pencil shot: OK, PASS.** It tells you the next action, and the very next shot shows a rocket on a straw. The caption covers sliding out the pencil. A clearer optional alternative is `Swap the pencil for a straw`, but it's not required.

## Cover: PASS

- Clean frame: the blue rocket sits on the pencil, with no straw and no glitch. Hands are natural and the colourful rocket row is on top.
- "3, 2, 1... launch 2027!" is bold and readable in all three crops. In the 1:1 crop the nose cone now has clear headroom.
- The text covers the fins, which is acceptable. The bottom of "2027!" dips just into the bottom 28%. That doesn't matter on the grid, so it's not blocking.

## Caption: PASS

It matches my replacement word for word: the Jan 1 timing is fixed, the paper size is given, the steps work, and the safety note, link in bio, WOWFAMILY 30%, 6 hashtags, AI line and `isAiGenerated: true` are all correct.

---

# Final check (8.03 s cut, offset 22.92): Video PASS

Both red segments start at source 16.8 and the straw stub is gone. The rocket launches at 0.75 s and again at 7.5 s, and the final frame shows a straight straw, which loops cleanly. All text is wrapped onto two lines and stays clear of the right edge. The red line (7.5 s) sits on a transient and the fade comes after it. The tiny fleck near the nose at 0.3 s and 7.0 s can't be seen at contact-sheet size; I accept that. **Video, cover and caption all PASS. Cleared to publish to Instagram on Jan 1 with `isAiGenerated: true`.**
