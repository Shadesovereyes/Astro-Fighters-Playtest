# render the balance-sheet throw pairs (tools/throws_sheet.py): spec, posed render, outline, despeckle, onion, shear check
cd /home/user/astro-fighters-playtest
for r in "$@"; do
  python3 tools/throws_sheet.py $r > /tmp/bx/throws-$r.txt || { echo SPECFAIL $r; cat /tmp/bx/throws-$r.txt; continue; }
  for s in throw$r throw${r}Hit; do
    node tools/character-posed.mjs male $s >/tmp/bx/$s.log 2>&1 || { echo RENDERFAIL $s; tail -3 /tmp/bx/$s.log; continue; }
    python3 tools/stances.py --outline $s >/dev/null 2>&1 || echo OUTLINEFAIL $s
    python3 tools/despeckle.py $s >/dev/null
  done
  on=$(python3 -c "import sys;sys.path.insert(0,'tools');import throws_sheet as m;m.emit('$r');print(','.join(map(str,m.ONION['throw${r}Hit'])))")
  [ -n "$on" ] && python3 tools/onion.py throw${r}Hit $on >/dev/null
  python3 tools/shear_check.py throw$r | grep -v "^ok"
  python3 -I /mnt/project-files/hex-sprites/tools/pp.py production/source/characters/anim/male throw$r throw${r}Hit /tmp/bx/throw$r --cell 128 --x0 40 >/dev/null 2>&1 || echo PREVIEWFAIL $r
done
python3 tools/leg_anatomy.py >/dev/null || echo "LEG ANATOMY: see python3 tools/leg_anatomy.py"
