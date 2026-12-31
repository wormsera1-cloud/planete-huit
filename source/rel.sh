#!/bin/bash
# mise en ligne : rel.sh "message"
set -e
cd /home/user/planete-huit; rm -f d-*.js f-*.js p-*.js; for f in foot ten bas f1 vil; do cp /tmp/w/src/$f/deck.json /tmp/w/build/data/$f.json; done; cp /tmp/w/src/an/decks.json /tmp/w/build/data/animaux.json; cp /tmp/w/src/an/fiches.json /tmp/w/build/data/; for f in geo an sp; do cp /tmp/w/src/fus/$f.json /tmp/w/build/data/fusee-$f.json; done; cp /tmp/w/build/sw.js source/; cp /tmp/w/out/pwa/* .; cp /tmp/w/build/{*.py,app.js,fusee.js,jour.js,undercover.js,challenge.js,supabase-salon.sql,sbprox.js,supabase.sql,db.txt,app.css,icon.js,t*.js,upd.js,rel.sh} source/ 2>/dev/null||true; cp /tmp/w/geo/geo.js source/; rm -f source/app.v*.js source/patch*.py source/chk.py source/probe.py
for f in /tmp/w/build/data/*; do [ -f "$f" ] && mkdir -p source/data && cp "$f" source/data/; done
git add -A; git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_015h7x2F18Nn8faRkCBeZRVi"; git push -q origin main; git log --oneline -1
mkdir -p /home/user/planete /mnt/project-files/planete-huit/source/; rm -f /home/user/planete/*-*.js; cp /tmp/w/out/art/* /home/user/planete/; cp -r source/. /mnt/project-files/planete-huit/source/; (cd /tmp/w/out/pwa && rm -f /tmp/a.zip && zip -q /tmp/a.zip * && cp /tmp/a.zip /mnt/project-files/planete-huit/planete-huit-appli.zip)
