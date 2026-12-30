# render the balance-sheet throw pairs (tools/throws_sheet.py): spec, posed render, outline, despeckle, onion, shear check
cd /home/user/astro-fighters-playtest
# frames whose seat notch is closed by seatfill.py (the kneeling mount drop)
declare -A SEAT=([HaraiGoshi]=9-14 [UtsuriGoshi]=11-15 [IpponSeoiNage]=9-14 [MoroteSeoiNage]=8-13 [ArmThrow]=6-11 [OSotoGari]=8-12 [OUchiGari]=7-11 [KoUchiGari]=5-9 [FiremansCarry]=1 [KataGuruma]=1 [GatorRoll]=6-12 [TomoeNage]=2,10-12 [TaniOtoshi]=1,7 [TawaraGaeshi]=10-11 [GrecoSuplex]=8-14 [UraNage]=8-9 [ReverseLift]=7 [AnklePick]=2-9 [SnapDown]=2-8 [ArmSpin]=3-11 [RearDrag]=1-6 [SeoiOtoshi]=4-9)
# a chain clip that opens on another clip's last frame inherits its cell offset
ROTSEAT_HIT='SnapDown RearDrag'
declare -A CHAIN_FROM=([throwYokoWakareArmbar]=throwYokoWakare [throwYokoWakareArmbarHit]=throwYokoWakareHit)
for r in "$@"; do
  python3 tools/throws_sheet.py $r > /tmp/bx/throws-$r.txt || { echo SPECFAIL $r; cat /tmp/bx/throws-$r.txt; continue; }
  for s in throw$r throw${r}Hit; do
    node tools/character-posed.mjs male $s >/tmp/bx/$s.log 2>&1 || { echo RENDERFAIL $s; tail -3 /tmp/bx/$s.log; continue; }
    # turned frames cut flat by the 64 px cell (Christopher 2026-12-15 Yoko Wakare): move them inside, root compensated, render again
    st=0; [ -n "${CHAIN_FROM[$s]}" ] && st=$(python3 -c "import json;print((json.load(open('production/source/characters/anim/male/${CHAIN_FROM[$s]}.json')).get('cellFit') or {'dx':[0]})['dx'][-1])")
    python3 tools/cellfit.py $s --start $st >/tmp/bx/$s.fit; tail -1 /tmp/bx/$s.fit | grep -q fits || echo "CELL $(tail -1 /tmp/bx/$s.fit)"
    python3 tools/stances.py --outline $s >/dev/null 2>&1 || echo OUTLINEFAIL $s
    python3 tools/despeckle.py $s >/dev/null
    # close any bare-skin notch at the back of the seat (kneeling/lunging frames; Christopher 2026-12-14 Harai Goshi)
    case $s in throwFiremansCarry*|throwKataGuruma*) case $s in *Hit) ;; *) python3 tools/hipfill.py $s 0-1 34 50 >/dev/null; python3 tools/seatfill.py $s 36 54 1 >/dev/null;; esac
      python3 tools/cleanseat.py --turned $s /tmp/bx/$s.log >/tmp/bx/$s.seat || echo CLEANSEATFAIL $s;; *Hit) ;; *) n=$(python3 -c "import json;print(json.load(open('production/source/characters/anim/male/$s.json'))['frames']-1)"); python3 tools/hipfill.py $s 0-$n 34 50 >/dev/null; python3 tools/seatfill.py $s 36 54 ${SEAT[$r]} >/dev/null; python3 tools/seatfill.py $s 36 54 ${SEAT[$r]} >/dev/null;; esac   # seatfill twice: a filled notch can expose a crease
  done
  # the ONION list comes from emit, which rewrites the specs: keep the cellfit-adjusted specs (bodyRotation dx + root
  # compensation) or the shifted pixels are drawn without their compensation (bug found 2026-12-16, Snap Down v3)
  on=$(python3 -c "import sys;sys.path.insert(0,'tools');import throws_sheet as m;D='production/source/characters/anim/male/';keep={s:open(D+s+'.json').read() for s in ('throw$r','throw${r}Hit')};m.emit('$r');[open(D+s+'.json','w').write(t) for s,t in keep.items()];print(','.join(map(str,m.ONION['throw${r}Hit'])))")
  [ -n "$on" ] && python3 tools/onion.py throw${r}Hit $on >/dev/null
  python3 tools/shear_check.py throw$r | grep -v "^ok"
  # seat gate: skin/holes on every frame; creases and notches on the kneeling/mount frames (all frames when none are listed)
  { python3 tools/seat_check.py throw$r 44 54 --basic && python3 tools/seat_check.py throw$r 44 54 ${SEAT[$r]:+--frames ${SEAT[$r]}}; } || echo "SEAT CHECK FAILED throw$r: fix before posting"
  # carries: the thrower's front view under the load and the man's roll (tools/carry_front.py; helper state carryFront)
  case $r in FiremansCarry|KataGuruma) python3 tools/carry_front.py --splice $r || echo SPLICEFAIL $r;; esac
  python3 -I /mnt/project-files/hex-sprites/tools/pp.py production/source/characters/anim/male throw$r throw${r}Hit /tmp/bx/throw$r --cell 128 --x0 40 >/dev/null 2>&1 || echo PREVIEWFAIL $r
  # last: merge the 64 px frame sheets into the 96 px draw cell (Christopher 2026-12-15; tools/widen.py)
  python3 tools/widen.py throw$r throw${r}Hit >/dev/null || echo WIDENFAIL $r
  # turned frames (seatfill/seat_check skip them): close the seat beside the belt (Christopher 2026-12-16 North-South "fix the seat")
  python3 tools/rotseat.py throw$r >/dev/null; python3 tools/rotseat.py --check throw$r >/dev/null || echo "ROTSEAT CHECK FAILED throw$r"
  # receivers whose turned frames show the seat (Snap Down v2 all-fours bottom); other receivers' flags are hands at the belt, left alone
  [ $r = SnapDown ] && for i in 1 2 3; do python3 tools/topnotch.py throwSnapDown 5-8 28 50 66 90 >/dev/null; done   # the sprawled top's seat (as fh_pipeline)
  case " $ROTSEAT_HIT " in *" $r "*) python3 tools/rotseat.py throw${r}Hit >/dev/null; python3 tools/rotseat.py --check throw${r}Hit >/dev/null || echo "ROTSEAT CHECK FAILED throw${r}Hit";; esac
done
python3 tools/leg_anatomy.py >/dev/null || echo "LEG ANATOMY: see python3 tools/leg_anatomy.py"
