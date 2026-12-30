#!/bin/bash
# mise en ligne : rel.sh "message"
set -e
cd /home/user/planete-huit; cp /tmp/w/out/pwa/* .; cp /tmp/w/build/{*.py,app.js,app.css,icon.js,t*.js,upd.js,rel.sh} source/ 2>/dev/null||true; cp /tmp/w/geo/geo.js source/; rm -f source/patch.py source/chk.py source/probe.py
for f in /tmp/w/build/data/*; do [ -f "$f" ] && mkdir -p source/data && cp "$f" source/data/; done
git add -A; git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_015h7x2F18Nn8faRkCBeZRVi"; git push -q origin main; git log --oneline -1
mkdir -p /home/user/planete /mnt/project-files/planete-huit/source/; cp /tmp/w/out/art/index.html /home/user/planete/index.html; cp -r source/. /mnt/project-files/planete-huit/source/; (cd /tmp/w/out/pwa && rm -f /tmp/a.zip && zip -q /tmp/a.zip * && cp /tmp/a.zip /mnt/project-files/planete-huit/planete-huit-appli.zip)
