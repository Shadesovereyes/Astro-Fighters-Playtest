# front/back views of the approved Karate clips: the E/W pipeline rebuilt with tools/ka_sn.py, then E/W restored from HEAD.
# usage: bash tools/ka_sn_pipeline.sh <state> [...]   (one state at a time per clone, as ka_pipeline.sh)
cd "$(dirname "$0")/.."; mkdir -p /tmp/bx
for s in "$@"; do
  read side sw act on tt < <(python3 -c "import sys;sys.path.insert(0,'tools');import ka_sheet as b;l,w,*t=b.SMEAR.get('$s',('-',0));print(l,w,b.CLIPS['$s'][1],','.join(map(str,b.ONION.get('$s',[]))) or '-',(':%s'%t[0]) if t else '')" 2>/dev/null)
  case $side in leg-*) limb=$side;; *) limb=arm-$side;; esac
  rm -f production/source/characters/anim/male/$s/*.png
  python3 tools/ka_sheet.py $s >/tmp/bx/$s.spec 2>&1 || { echo SPECFAIL $s; tail -3 /tmp/bx/$s.spec; continue; }
  python3 tools/ka_sn.py $s >/tmp/bx/$s.sn 2>&1 || { echo SNFAIL $s; tail -4 /tmp/bx/$s.sn; continue; }
  python3 -c "import sys;sys.path.insert(0,'tools/fight-gear');from add_state_config import add;add('$s')" >/dev/null 2>&1 || echo ADDFAIL $s
  node tools/character-posed.mjs male $s >/tmp/bx/$s.log 2>&1 || { echo RENDERFAIL $s; grep -m1 Error /tmp/bx/$s.log; continue; }
  python3 tools/stances.py --outline $s >/dev/null 2>&1; python3 tools/ka_sn.py --fx $s >/tmp/bx/$s.fx 2>&1 || { echo FXFAIL $s; tail -2 /tmp/bx/$s.fx; }
  python3 -c "
import sys;sys.path.insert(0,'tools/fight-gear');from pathlib import Path;import hand_masks,glove_states,close_seams
A=Path('production/source/characters/anim/male');hand_masks.run('$s');glove_states.run(A/'$s');close_seams.run(A/'$s')" >/dev/null 2>&1 || echo GLOVEFAIL $s
  LIMB=$limb python3 tools/foreshorten.py $s ka_sn >/tmp/bx/$s.fs 2>&1 || { echo FORESHORTENFAIL $s; tail -2 /tmp/bx/$s.fs; }
  [ "$on" != "-" ] && python3 tools/onion.py $s $on >/dev/null
  [ "$side" != "-" ] && { python3 tools/smear.py $s --insert $act:$limb$tt $([ "$sw" = 1 ] && echo --swing) >/tmp/bx/$s.sm 2>&1 || { echo SMEARFAIL $s; tail -2 /tmp/bx/$s.sm; }; }
  python3 tools/ka_sn.py --swap $s >/dev/null || echo SWAPFAIL $s
  python3 -c "import sys;sys.path.insert(0,'tools');import ka_sheet as b;sys.exit(0 if '$s' in b.WIDE else 1)" 2>/dev/null && python3 tools/widen.py $s
  python3 tools/ka_sn.py --final $s 2>&1 | tail -1
  python3 tools/shear_check.py --sn $s | grep "SHEAR.* [SN] "
done
