#!/bin/bash
# remote_render.sh "<job folder name>": render one job on the render-only server (RENDER_HOST in the settings file), copy edit/ + final/ back.
# The render server has its own folder /root/render (made by install.sh --render-only; tools/render_job.sh is copied over with tools/ on every render); it needs no token and no Flow account. (user, 2026-12-19)
. "$(dirname "$0")/../bin/kitenv"; J="$1"; R=/root/render/ugc-video-kit
[ -n "$RENDER_HOST" ] || { echo "no RENDER_HOST"; exit 1; }
S="ssh -i /root/.ssh/render_key -o BatchMode=yes -o ServerAliveInterval=30"
cd "$KIT" || exit 1
rsync -a -e "$S" tools assets "$RENDER_HOST:$R/" || { echo REMOTE_COPY_FAILED; exit 1; }
rsync -a --exclude final --exclude edit/cache --exclude edit/qcgrid -e "$S" "jobs/$J" "$RENDER_HOST:$R/jobs/" || { echo REMOTE_COPY_FAILED; exit 1; }
# 2026-12-30: a take moved away here stayed on the render server, and the edit uses the highest C01_rN, so the OLD clip was rendered: takes gone here go there too
for d in clips clips_1080p; do [ -d "jobs/$J/$d" ] && [ -n "$(ls -A "jobs/$J/$d")" ] || continue; rsync -a --delete -e "$S" "jobs/$J/$d/" "$RENDER_HOST:$R/jobs/$J/$d/" || { echo REMOTE_COPY_FAILED; exit 1; }; done
$S "$RENDER_HOST" "bash $R/tools/render_job.sh '$J'" || { echo REMOTE_RENDER_FAILED; exit 1; }
mkdir -p "jobs/$J/final"
rsync -a --exclude cache -e "$S" "$RENDER_HOST:$R/jobs/$J/edit/" "jobs/$J/edit/" && rsync -a -e "$S" "$RENDER_HOST:$R/jobs/$J/final/" "jobs/$J/final/" && { rsync -a -e "$S" "$RENDER_HOST:$R/jobs/$J/qc/" "jobs/$J/qc/" 2>/dev/null; echo REMOTE_RENDER_DONE; }
