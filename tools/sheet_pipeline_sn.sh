# S/N pass for an approved balance-sheet clip: the E/W pipeline rebuilt with the frontal views, then E/W restored from HEAD.
# Usage: MOD=boxing_sheet SN=boxing_sn bash tools/sheet_pipeline_sn.sh <state>
cd /home/user/astro-fighters-playtest
s=$1; Mo=${MOD:-boxing_sheet}; Sn=${SN:-boxing_sn}
read side sw act on < <(python3 -c "import sys;sys.path.insert(0,'tools');import $Mo as b;l,w=b.SMEAR['$s'];print(l,w,b.CLIPS['$s'][1],','.join(map(str,b.ONION.get('$s',[]))) or '-')" 2>/dev/null)
case $side in leg-*) limb=$side;; *) limb=arm-$side;; esac
python3 tools/$Mo.py $s >/dev/null 2>&1 || { echo SPECFAIL $s; exit 1; }
python3 tools/$Sn.py $s || { echo SNFAIL $s; exit 1; }
python3 -c "import sys;sys.path.insert(0,'tools/fight-gear');from add_state_config import add;add('$s')" >/dev/null 2>&1 || echo ADDFAIL $s
node tools/character-posed.mjs male $s >/tmp/bx/$s.log 2>&1 || { echo RENDERFAIL $s; tail -3 /tmp/bx/$s.log; exit 1; }
python3 tools/stances.py --outline $s >/dev/null 2>&1
MOD=$Mo python3 tools/$Sn.py --fx $s >/tmp/bx/$s.fx 2>&1 || { echo FXFAIL $s; tail -3 /tmp/bx/$s.fx; }
python3 -c "
import sys;sys.path.insert(0,'tools/fight-gear');from pathlib import Path;import hand_masks,glove_states,close_seams
A=Path('production/source/characters/anim/male');hand_masks.run('$s');glove_states.run(A/'$s');close_seams.run(A/'$s')" >/dev/null 2>&1 || echo GLOVEFAIL $s
LIMB=$limb python3 tools/foreshorten.py $s $Sn | tail -1
[ "$on" != "-" ] && python3 tools/onion.py $s $on >/dev/null
if [ "$sw" = 1 ]; then python3 tools/smear.py $s --insert $act:$limb --swing 2>&1 | tail -1; else python3 tools/smear.py $s --insert $act:$limb 2>&1 | tail -1; fi
python3 tools/$Sn.py --restore $s
python3 tools/shear_check.py $s | grep -v "^ok"
