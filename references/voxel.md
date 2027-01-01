# Make a voxel song reel

Start with a close view of two people. In the final shot, pull back until the flowers around them form a heart. Keeping the shape hidden until the last shot gives the camera move a purpose.

## Create a shot list

From the Reel Studio repository, run the following in a directory where the output name is unused.

```sh
python3 scripts/voxel_plan.py --seconds 36.55 --keyword GUIDE > timeline.json
```

The script writes a plan. A coding assistant or animator builds the visuals. Omit `--keyword` for a clean ending. Change `--seconds` to fit your music and `--fps` to match the project. The eight shots scale proportionally. Listen to your own track and move each boundary to the nearest phrase, changing the previous end and next start together. Each end frame is exclusive.

## Give this prompt to a coding assistant

> Read timeline.json and build a portrait Three.js scene using original box geometry, two recurring characters and a pastel sky. Give each character a recognizable hairstyle and outfit. Group the arms and legs at their joints. Alternate planted feet as they walk. Use instanced cubes for the blossom trees. Draw the final heart with x = 16 sin³(t) and z = 13 cos(t) − 5 cos(2t) − 2 cos(3t) − cos(4t), sampling t from zero to 2π. Orient the point toward the bottom of the final frame. Start near eye level and crane up to show the whole shape. Keep the couple in the center. Use a seeded scatter for petals and a seek(frame) function for camera, poses, lighting and text. Render one still per shot for review before rendering the full clip. Keep audio and assets local.

Check the silhouette at phone size. If the heart reads as a circle, increase the notch between the two lobes and tilt closer to overhead. If the characters slide, reduce travel per step or lengthen the stride.

## Add lyrics and a closing prompt

Mark vocal onsets in seconds from the trimmed audio. Convert each onset to the nearest frame and reveal one word at a time. Leave the top 220 pixels clear on a 1080 × 1920 canvas. Test the longest complete line against the brightest sky. Keep the lyrics clear of faces and the right-side controls.

If the plan has a closing cue, use the same typeface and one accent color for the keyword. Fade in over six frames at 30 fps and hold through the last frame. Put the prompt in open sky. If the last lyric fills that space, let it finish first and extend the final shot. Prepare the promised tutorial and a reply before posting. A visual prompt does not send messages.

## Render and verify

Have the assistant serve the scene locally and use Playwright to wait for assets and fonts, seek each frame and capture the canvas at 1080 × 1920. Number PNGs from zero. A 36.55-second plan at 30 fps rounds half up to 1,097 frames. For a different plan, use its frame rate and counts. Use music cleared for the intended release.

```sh
ffmpeg -n -framerate 30 -i frames/%05d.png -i music.wav -map 0:v -map 1:a -af apad -shortest -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart reel.mp4
python3 scripts/check_export.py reel.mp4 --seconds 36.5667 --frames 1097 --audio present
```

Watch the opening muted, then play the whole clip with sound. Verify every word, the final shape, prompt readability and any required credits. Save the editable scene and the timing file alongside the export.
