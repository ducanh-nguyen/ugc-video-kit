# Review page (for Claude to set up)

The owner reviews storyboard photos and finished videos on a private Claude artifact.
Set up your own copy once:

1. Publish `review_page/index.html` as a new artifact (claude-artifacts tools, `publish_files`) with these files:
   - `index.html`
   - `manifest.json` (start from `manifest.example.json`)
   - images under `img/<job>/...`, videos under `vid/...`
2. The page keeps the user's picks and flags in its own database:
   - collection `reviews`: photo picks (option tapped, or Redo + note);
   - collection `flags`: video feedback (timestamp + note; set `status` to `done` once fixed).
   Read them with `db_list` / `db_query`.
3. `manifest.json`:
   - `round`, `note`: the current photo round;
   - `videos`: one entry per job with its `photos` (n, src, ver, kind, what), from `tools/review_opts.py`;
   - `finals`: [{id, title, src, meta}], ONLY the current batch;
   - `finalsBatch`: a label for the batch.
4. `tools/review_opts.py` writes the photo options into `/root/review/manifest.json` and `/root/review/img/`. Upload from there.
5. After each upload, send the user a push notification.

Use a 540x960 preview copy for videos on the page (ffmpeg, crf 26). The full-quality final stays on the VPS.
- Videos tab: the artifact holds at most 256 MB in total; remove superseded preview files in the same publish. One publish call sends at most ~64 MB, so upload previews in batches of about 6.
