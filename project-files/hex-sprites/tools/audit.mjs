import { chromium } from 'playwright';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const p = await b.newPage();
await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
const out = await p.evaluate(() => {
  const roles = ['Grappling', 'Grappled', 'Mounting', 'Mounted'];
  const CC = { Grappling: ["Uppercut","Knee Strikes","Elbow Strike","Body Shot","Hip Toss","Rolling Throw","Sweeping Shoulder"], Grappled: ["Uppercut","Knee Strikes","Elbow Strike","Rolling Throw"] };
  const rows = [];
  for (const k of AF.ENEMY_KEYS) {
    const E = AF.ENEMIES[k]; let f;
    try { f = AF.makeFighter({ name: E.name, stats: E.stats, faction: 1, cell: AF.hx ? AF.hx(0, 0) : { q: 0, r: 0 }, abilities: AF.enemyLoadout ? AF.enemyLoadout(k, 20) : E.moves() }); } catch (e) { rows.push({ k, err: String(e) }); continue; }
    const abs = f.abilities || [];
    for (const ab of abs) {
      const legal = {};
      for (const r of roles) legal[r] = AF.positionalLegality(f, ab, r).ok;
      const m = AF.posMeta(ab);
      rows.push({ npc: E.name, key: k, move: ab.name, base: ab.baseName || ab.srcName || ab.orig || '', cat: ab.cat || ab.category || '', type: ab.type || '', dmg: ab.dmg || '', focus: !!(AF.isFocusAbility && AF.isFocusAbility(ab)), access: m.access, req: m.req, legal, glyph: E.glyph });
    }
  }
  return rows;
});
console.log(JSON.stringify(out));
await b.close();
