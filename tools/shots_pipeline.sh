# render the balance-sheet shot pairs (tools/shots_sheet.py): spec, posed render, outline, onion, shear check
cd /home/user/astro-fighters-playtest
for r in "$@"; do
  python3 tools/shots_sheet.py $r > /tmp/bx/shots-$r.txt || { echo SPECFAIL $r; continue; }
  for s in shot$r shot${r}Hit shot${r}Defended shot${r}DefendedHit; do
    node tools/character-posed.mjs male $s >/tmp/bx/$s.log 2>&1 || { echo RENDERFAIL $s; tail -3 /tmp/bx/$s.log; continue; }
    python3 tools/stances.py --outline $s >/dev/null 2>&1 || echo OUTLINEFAIL $s
    python3 tools/despeckle.py $s >/dev/null
    case $s in *Hit) ;; *) n=$(python3 -c "import json;print(json.load(open('production/source/characters/anim/male/$s.json'))['frames']-1)"); python3 tools/hipfill.py $s 0-$n 34 50 >/dev/null;; esac
  done
  on=$(python3 -c "import sys;sys.path.insert(0,'tools');import shots_sheet as m;m.emit('$r');print(','.join(map(str,m.ONION['shot$r'])))")
  [ -n "$on" ] && python3 tools/onion.py shot$r $on >/dev/null
  for s in shot$r shot${r}Defended; do python3 tools/shear_check.py $s | grep -v "^ok"; done
done
python3 tools/leg_anatomy.py >/dev/null || echo "LEG ANATOMY: see python3 tools/leg_anatomy.py"
