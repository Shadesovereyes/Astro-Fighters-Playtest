# Front Headlock idles (tools/throws_sheet.py emit_front_headlock: the Snap Down's last frames): spec, render, cell fit,
# outline, despeckle, seat fill (top), wide cell, turned-frame seat check
set -e
cd "$(dirname "$0")/.."
python3 tools/throws_sheet.py FrontHeadlock
for s in frontHeadlockTop frontHeadlockBottom; do
  node tools/character-posed.mjs male $s >/tmp/fh-$s.log 2>&1 || echo RENDERFAIL $s
  python3 tools/cellfit.py $s --start 0 | tail -1
  python3 tools/stances.py --outline $s >/dev/null 2>&1 || echo OUTLINEFAIL $s
  python3 tools/despeckle.py $s >/dev/null
  [ $s = frontHeadlockTop ] && { python3 tools/hipfill.py $s 0-3 34 50 >/dev/null; python3 tools/seatfill.py $s 36 54 0-3 >/dev/null; python3 tools/seatfill.py $s 36 54 0-3 >/dev/null;
    python3 tools/seat_check.py $s 44 54 --basic && python3 tools/seat_check.py $s 44 54 || echo "SEAT CHECK FAILED $s"; }
  python3 tools/widen.py $s | tail -1
  python3 tools/rotseat.py $s >/dev/null; python3 tools/rotseat.py --check $s >/dev/null || echo "ROTSEAT CHECK FAILED $s"
done
