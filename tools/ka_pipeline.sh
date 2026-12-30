# render balance-sheet Karate clips (tools/ka_sheet.py). usage: bash tools/ka_pipeline.sh <state> [...]
# same stages as sheet_pipeline.sh; defence clips have no smear. Safe to run several states in parallel only when
# no other state is inside hand_masks (it rewrites the shared reference sheets for a moment): run one state at a time per clone.
cd "$(dirname "$0")/.."; mkdir -p /tmp/bx
for s in "$@"; do
  read side sw act on tt < <(python3 -c "import sys;sys.path.insert(0,'tools');import ka_sheet as b;l,w,*t=b.SMEAR.get('$s',('-',0));print(l,w,b.CLIPS['$s'][1],','.join(map(str,b.ONION.get('$s',[]))) or '-',(':%s'%t[0]) if t else '')" 2>/dev/null)
  case $side in leg-*) limb=$side;; *) limb=arm-$side;; esac
  python3 tools/ka_sheet.py $s >/tmp/bx/$s.spec 2>&1 || { echo SPECFAIL $s; tail -3 /tmp/bx/$s.spec; continue; }
  python3 -c "import sys;sys.path.insert(0,'tools/fight-gear');from add_state_config import add;add('$s')" >/dev/null 2>&1 || echo ADDFAIL $s
  node tools/character-posed.mjs male $s >/tmp/bx/$s.log 2>&1 || { echo RENDERFAIL $s; tail -3 /tmp/bx/$s.log; continue; }
  python3 tools/stances.py --outline $s >/dev/null 2>&1; python3 tools/ka_sheet.py --fx $s >/tmp/bx/$s.fx 2>&1 || { echo FXFAIL $s; tail -2 /tmp/bx/$s.fx; }
  python3 -c "
import sys;sys.path.insert(0,'tools/fight-gear');from pathlib import Path;import hand_masks,glove_states,close_seams
A=Path('production/source/characters/anim/male');hand_masks.run('$s');glove_states.run(A/'$s');close_seams.run(A/'$s')" >/dev/null 2>&1 || echo GLOVEFAIL $s
  [ "$on" != "-" ] && python3 tools/onion.py $s $on >/dev/null
  [ "$side" != "-" ] && python3 tools/smear.py $s --insert $act:$limb$tt $([ "$sw" = 1 ] && echo --swing) 2>&1 | tail -1
  # close the buttock notch on lifted-knee frames and any outfit skin gap at the seat
  nf=$(python3 tools/shear_check.py $s | sed -n 's/^SHEAR .* frame \([0-9]*\) .*/\1/p' | paste -sd,)
  if [ -n "$nf" ] || ! python3 tools/seat_check.py $s 44 54 --basic >/dev/null; then python3 tools/seatfill.py $s 38 47 $nf >/dev/null || echo SEATFILLFAIL $s; fi
  python3 tools/shear_check.py $s | grep -v "^ok"
  python3 tools/seat_check.py $s 44 54 --basic
  python3 -c "import sys;sys.path.insert(0,'tools');import ka_sheet as b;sys.exit(0 if '$s' in b.WIDE else 1)" 2>/dev/null && python3 tools/widen.py $s
done
