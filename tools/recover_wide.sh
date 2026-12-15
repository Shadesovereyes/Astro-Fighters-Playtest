# Give approved states a wide draw cell and recover the pixels the 64 px frame cut (tools/widen.py), without changing
# a pixel inside the 64 px frame: set spec.cell, render (for the .wide/ cell), put the committed 64 px sheets back,
# merge. Usage: bash tools/recover_wide.sh <size> <state> [...]
set -e  # a failing state stops the run
cd "$(dirname "$0")/.."
D=production/source/characters/anim/male
size=$1; shift
for s in "$@"; do
  [ -z "$FORCE" ] && grep -q "\"cellOrigin\"" "$D/$s/animation.json" && { echo "$s: already wide"; continue; }
  python3 -c "import json,sys;p='$D/$s.json';s=json.load(open(p));s['cell']={'size':$size};open(p,'w').write(json.dumps(s,indent=2,ensure_ascii=False)+'\n')"
  schema=$(python3 -c "import json;print(json.load(open('$D/$s.json'))['schema'])")
  # a spec that no longer renders (written for an older renderer) is padded only
  case $schema in *posed*) node tools/character-posed.mjs male $s >/dev/null 2>&1 || echo "$s: spec does not render, padded only";; *) echo "$s: not a posed spec, padded only";; esac
  git checkout -q -- "$D/$s"; git clean -fq "$D/$s"
  python3 tools/widen.py $s
done
