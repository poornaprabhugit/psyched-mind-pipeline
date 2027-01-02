cd /home/claude/psyched-mind-pipeline
for k in gray seven pen table bear long; do echo >> jobs/2027-01-wk1-$k/voice.json; git add jobs; git commit -qm "voice: wk1 $k"; git pull -q --rebase origin main; git push -q; sleep 4; done
for k in ark gray seven pen table bear long; do until [ -n "$(ls assets/voice/2027-01-wk1-$k 2>/dev/null)" ]; do sleep 10; git pull -q --rebase origin main; done; echo voice $k; done
for k in ark gray seven pen table bear long; do date > jobs/mouth/2027-01-wk1-$k.txt; done; git add jobs; git commit -qm "mouth shapes: wk1"; git pull -q --rebase origin main; git push -q
until ls assets/voice/2027-01-wk1-long/*.mouth.json >/dev/null 2>&1; do sleep 10; git pull -q --rebase origin main; done; echo mouths done
