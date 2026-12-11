# Laf's clip bank

Laf test 1 draws a placeholder gnome. When real clips exist, put them in this
folder and list them in `clips.json`. Any mood or state with a clip plays the
clip instead of the drawing.

Names Laf looks for, best match first:

1. `talking-happy`, `thinking-curious` and so on (a state and a mood together)
2. A state on its own: `talking`, `thinking`, `listening`, `idle`
3. A mood on its own: `happy`, `curious`, `confused`, `sad`, `surprised`, `idle`

Example `clips.json`:

```json
{
  "idle": "idle.mp4",
  "thinking": "thinking.mp4",
  "talking": "talking.mp4",
  "happy": "happy.mp4",
  "sad": "sad.mp4"
}
```

Short looping MP4 (H.264) or WebM clips work best on the phone. Keep each one
small, a few seconds and under about 2 MB, so the page stays quick.
