# render the balance-sheet submission pairs (tools/subs_sheet.py): spec, posed render, cell fit, outline, despeckle,
# seat fills on the user's upright frames, shear + seat checks, preview, widen to the 96 px cell, rotated-seat fill/check.
# usage: [SHEET=holds_sheet.py] bash tools/subs_pipeline.sh <Row> [...]
cd /home/user/astro-fighters-playtest
mkdir -p /tmp/bx
for r in "$@"; do
  python3 tools/${SHEET:-subs_sheet.py} $r > /tmp/bx/subs-$r.txt || { echo SPECFAIL $r; cat /tmp/bx/subs-$r.txt; continue; }
  read E W N <<< "$(grep -v ^FILL /tmp/bx/subs-$r.txt | tail -1)"   # E state (Pair A), W state, frames
  for s in $E $W; do
    node tools/character-posed.mjs male $s >/tmp/bx/$s.log 2>&1 || { echo RENDERFAIL $s; tail -3 /tmp/bx/$s.log; continue; }
    python3 tools/cellfit.py $s >/tmp/bx/$s.fit; tail -1 /tmp/bx/$s.fit | grep -q fits || echo "CELL $(tail -1 /tmp/bx/$s.fit)"
    python3 tools/stances.py --outline $s >/dev/null 2>&1 || echo OUTLINEFAIL $s
    python3 tools/despeckle.py $s >/dev/null
    # (CLEANSEAT=1: no nearest-colour fills, tools/cleanseat.py redraws every seat instead; CLEANSEAT=no: standing pairs, tools/standseat.py)
    # the kneeling/sitting fighter's seat (mountTop/guardTop show skin there): hip + seat fill on its upright frames, twice
    # (a filled notch can expose a crease); runs come from subs_sheet.py (FILL lines)
    [ -n "$CLEANSEAT" ] || for run in $(grep "^FILL $s " /tmp/bx/subs-$r.txt | cut -d' ' -f3-); do
      python3 tools/hipfill.py $s $run 34 50 >/dev/null; python3 tools/seatfill.py $s 36 54 $run >/dev/null; python3 tools/seatfill.py $s 36 54 $run >/dev/null
    done
  done
  [ "$CLEANSEAT" = 1 ] && { for s in $E $W; do python3 tools/cleanseat.py $s >/tmp/bx/$s.seat || echo CLEANSEATFAIL $s; done; }
  [ "$CLEANSEAT" = no ] && { for s in $E $W; do python3 tools/standseat.py $s || echo STANDSEATFAIL $s; done; }   # standing pairs: trousers redrawn belt to hem
  # SEATED=1: both sit on the mat (Back Control holds), seats redrawn as one clean shape
  [ -n "$SEATED" ] && { python3 tools/seatedseat.py $E && python3 tools/seatedseat.py $W --flip; } >/dev/null
  for s in $(grep ^FILL /tmp/bx/subs-$r.txt | cut -d' ' -f2); do
    python3 tools/shear_check.py $s | grep -v "^ok"
    python3 tools/seat_check.py $s 44 54 --basic || echo "SEAT CHECK FAILED $s: fix before posting"
  done
  python3 -I /mnt/project-files/hex-sprites/tools/pp.py production/source/characters/anim/male $E $W /tmp/bx/sub$r --cell 150 --x0 ${X0:-62} --top 16 >/dev/null 2>&1 || echo PREVIEWFAIL $r
  python3 tools/widen.py $E $W >/dev/null || echo WIDENFAIL $r
  for s in $E $W; do python3 tools/rotseat.py $s >/dev/null; python3 tools/rotseat.py --check $s >/dev/null || echo "ROTSEAT CHECK FAILED $s"; done
  # front chokes (2026-12-21): gi cloth painted over the user's face on some lowered-head frames
  case $r in FrontChoke|Guillotine|Anaconda) python3 tools/giface_clear.py $E >/dev/null;; esac
done
