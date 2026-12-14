# Daily run (automatic, no owner involvement)

Owner's standing instruction (2026-12-14): "make a workflow that you can reproduce yourself to post every day viral content (including posts, carousels, pins and pictures) and videos with music", with no action needed from him. This replaces the weekly "approve" step: the independent Reviewer is the gate. Everything in BRAND.md hard rules still applies.

A scheduled task runs this every day at 10:40 Asia/Jerusalem. `<date>` = today, `<week>` = ISO week of today. Work in `content/<week>/<date>/`.

## 0. Setup (5 min)
- Repo: `/home/claude/littlewowlab-media` (if missing: add_repo littlewowlab/littlewowlab-media with push access, clone, `git pull`). Commit as "Little WOW Lab".
- `pip install --break-system-packages -q librosa playwright pypdf && python3 -m playwright install chromium` if imports fail. ffmpeg must exist.
- Read BRAND.md, CREATIVE.md, research/viral-formulas-*.md, music/LIBRARY.md, and the last 7 days of `content/*/*/log.md` (what was posted, which tracks, which projects).
- Check the PC is reachable (mcp__remote-devices__get_device_info). If not: do only cloud work (carousel, pins from existing photos/clips), note "PC offline, no new video" in the log.

## 1. Budget (Metricool)
- Plan is in BRAND.md ("Metricool plan"). Free = 20 published network-posts per calendar month, and one post sent to 5 networks counts 5.
- getScheduledPosts for the whole month (blogId 8034858, Asia/Jerusalem) and count network-posts already published or pending. `left = 20 - used`; `today = floor(left / days_left_in_month)` (at least 1 if left > 0 and it has been 2+ days since the last post).
- Spend in this priority: video to Instagram, then TikTok, then YouTube, then Facebook, then Pinterest; then carousel to Instagram, then Facebook; then pins.
- On a paid plan (no cap): every day 1 video (IG Reel, TikTok, YouTube Short, FB Reel, Pinterest video pin) + 1 carousel (IG, FB, TikTok photo post) + 2 Pinterest image pins. Max 4 Metricool posts a day.

## 2. Pick today's content
- Follow `content/<week>/brief.md` if the Strategist wrote one (Sundays: run scout -> analyst -> strategist first, see PLAYBOOK.md).
- Otherwise choose yourself: a project not featured in the last 10 days, a formula (A, B or C) not used yesterday, the season (Christmas until Dec 25, New Year / winter break until Jan 10, Valentine's Feb 1-14, Easter, back-to-school...).
- Each video, carousel and pin names its formula and reference in `plan.json`. No formula, no post.

## 3. Video (needs the PC: Gemini in the owner's Chrome, Pro plan, never pay or upgrade)
1. gemini.google.com, new chat, Upload & tools > Create video > Aspect ratio Portrait 9:16. Prompt: overhead shot of adult hands (no faces, no text, no logos) making the project on a dark grey mat, a finished collection of 5-6 colourful versions along the top edge (formula C) or the finished trick first (A), daylight, real paper texture, smooth continuous motion.
2. When it finishes, send in the same chat: "Continue the same video: [next steps], ending with the finished craft held up / used." This extends it to ~20 s with the same scene. One extension only (quota).
3. Download (goes to C:\Users\ra_zi\Downloads\gemini_generated_video_*.mp4), stage with device_stage_files, copy to brand/clips/<project>.mp4.
4. Frame-check with a contact sheet (`fps=2,tile=8x3` with timestamps). Cut out any glitch: colour jumps, objects teleporting, warped hands, duplicated pieces, garbled text. Speed up the boring parts (setpts/atempo 1.3-1.6x). Target 11-15 s, 1080x1920 30 fps. See content/2026-W50/v6-santa-bookmark.md for the exact ffmpeg.
5. Note the reveal second (finished craft first shown or used) and the cut seconds.
6. Music: pick a track from music/LIBRARY.md by mood, not used in the last 2 videos. Stage it from `C:\Users\ra_zi\Downloads\Little WOW Lab\music\`. Run
   `python3 tools/music.py IN.mp4 TRACK.mp3 OUT-music.mp4 --reveal R --cuts c1,c2`
   Check the printed choice by drawing the waveform (showwavespic) with the reveal marked: a loud section or hit must start on the reveal, and there must be no dead air. If not, try `--offset` on another candidate or another track.
7. Cover: `tools/cover.py` (3-5 word hook, check the 9:16/4:5/1:1 crops).
8. If Gemini refuses or the quota is used up: no new video today. Never fall back to slideshows or stills.

## 4. Carousel / picture post
- "Save this" tutorial carousel (CREATIVE.md): slide 1 = finished craft + hook, then every step, last slide = CTA. 1080x1350 with `tools/render.py`. Photos: brand/photos/p01-p26 or a still from today's clip (`ffmpeg -ss`). Extra step images may be generated with Gemini image (hands only, no text in the image).
- A single picture post is fine on days the budget allows only one IG/FB post: the best slide, caption carries the steps.

## 5. Pins
- `tools/pins.py` (1000x1500): kicker "FREE PRINTABLE" / "5-MINUTE CRAFT", keyword-rich title ("Monster Corner Bookmarks Kids Can Make"), photo of the finished craft. pinLink = sampler for sampler projects (#3, #7, #22), otherwise the shop. Board "Kids Crafts & Printables" (249457335549313417).

## 6. Review (separate agent)
Run the `reviewer` agent on today's folder. It must look at every image, the video's contact sheet and waveform, and the captions. Fix every FIX and re-review. Anything still failing is dropped, not posted.

## 7. Publish
- `git add` today's media (never the workbook PDF, templates or mp3s), commit, push, check each raw URL returns 200.
- createScheduledPost with `draft: false`, at today's best time 18:00-21:00 Israel (getBestTimeToPostByNetwork), videos and carousels at least 90 min apart.
- Flags on every post: instagramData.isAiGenerated, tiktokData.isAigc (video), youtubeData {type "short", madeForKids false, isAiGeneratedContent true, category HOWTO_STYLE}, pinterestData.isAiGenerated. Caption ends "Video/Images are AI-generated examples of the craft."
- Music is already in the file: never send instagramData.audioConfiguration (double audio, no sync). Don't send videoThumbnailUrl to YouTube until the channel is phone-verified (BRAND.md).
- Save ids/uuids in `content/<week>/<date>/scheduled.json`.

## 8. Log and report
- Write `content/<week>/<date>/log.md`: what was posted where and when, formula, project, track + offset, budget used/left, anything skipped and why.
- Commit and push.
- Send the owner ONE short message (SendUserMessage, plus PushNotification if available): what goes out today and when. It is information only; he doesn't need to reply.
- If something needs him (Gemini signed out, Metricool disconnected, budget used up, PC offline 2 days running), say so in one line in that message.
