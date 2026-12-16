# North-South idles (tools/north_south.py): spec, posed render, cell fit, outline, despeckle, wide cell
set -e
cd "$(dirname "$0")/.."
python3 tools/north_south.py
for s in northSouthTop northSouthBottom; do
  node tools/character-posed.mjs male $s >/tmp/ns-$s.log 2>&1 || echo RENDERFAIL $s
  python3 tools/cellfit.py $s --start 0 | tail -1
  python3 tools/stances.py --outline $s >/dev/null 2>&1 || echo OUTLINEFAIL $s
  python3 tools/despeckle.py $s >/dev/null
  [ $s = northSouthTop ] && { python3 tools/hipfill.py $s 0-3 34 50 >/dev/null; python3 tools/seatfill.py $s 36 54 >/dev/null; python3 tools/seatfill.py $s 36 54 >/dev/null; }
  python3 tools/widen.py $s | tail -1
  # turned frames: seatfill/seat_check skip them; rotseat.py closes the seat beside the belt (Christopher 2026-12-16 "fix the seat")
  [ $s = northSouthTop ] && { python3 tools/rotseat.py $s; python3 tools/rotseat.py --check $s || echo "SEAT CHECK FAILED $s"; }
done
