import { chromium } from 'playwright';
const file = process.argv[2], enemy = process.argv[3] || 'BanditThug', rounds = +(process.argv[4] || 6), mode = process.argv[5] || 'grapple';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const p = await b.newPage({ viewport: { width: 1500, height: 1000 } });
const errs = []; p.on('pageerror', e => errs.push(e.message));
await p.goto('file://' + file); await p.waitForTimeout(1500);
await p.selectOption('#enemy1', enemy).catch(() => {});
await p.click('#start'); await p.waitForTimeout(1500);
const setup = await p.evaluate((mode) => {
  const B = __S.B, pl = __S.player, en = B.all.find(f => f !== pl && f.faction !== pl.faction);
  // put them adjacent
  const nb = AF.neighbors ? AF.neighbors(pl.cell) : null;
  if (AF.hdist(pl.cell, en.cell) > 1 && nb) { const c = nb.find(c => !B.all.some(f => f.cell && f.cell.q === c.q && f.cell.r === c.r)); if (c) en.cell = c; }
  if (mode === 'mount') AF.enterMount(B, pl, en, { forced: true }); else AF.enterStandingGrapple(B, en, pl, 9);
  return { pl: pl.name, en: en.name, dist: AF.hdist(pl.cell, en.cell), roles: [AF.relRole(pl), AF.relRole(en)] };
}, mode);
console.log('setup', JSON.stringify(setup));
await p.evaluate(() => { if (window.__render) window.__render(); });
const ALLOWED = /^(clinch|mount|prone|getUp|downed)/;
const viol = new Set(), seen = new Set();
for (let r = 0; r < rounds; r++) {
  const over = await p.evaluate(() => !!(__S.B && __S.B.over));
  if (over) break;
  await p.evaluate(() => { const bs=[...document.querySelectorAll('#abilities button.ability:not(:disabled)'),...document.querySelectorAll('#focusAbilities button:not(:disabled)')]; if(window.__pick==='focus'){bs.reverse();} (bs[0]||{click(){}}).click(); });
  await p.click('#resolve').catch(() => {});
  const t0 = Date.now();
  while (Date.now() - t0 < 9000) {
    const v = await p.evaluate(() => { const out = []; for (const sp of AFSprites._sprites.values()) { if (sp.anim) out.push([sp.f && sp.f.name, !!sp.pair, sp.anim.state]); } return out; });
    for (const [n, pr, st] of v) { seen.add(`${n}:${pr ? 'P' : '-'}:${st}`); if (pr && !ALLOWED.test(st)) viol.add(`${n}:${st}`); }
    await p.waitForTimeout(30);
  }
  const roles = await p.evaluate(() => __S.B.all.map(f => f.name + '=' + (AF.relRole(f) || 'Free') + (AF.alive(f) ? '' : '(dead)')).join(' '));
  console.log('round', r + 1, roles);
}
const log = await p.evaluate(() => document.getElementById('log').innerText.split('\n').slice(-40).join('\n'));
console.log('LOG\n' + log);
console.log('seen', [...seen].join(' | '));
console.log('VIOLATIONS', [...viol].join(', ') || 'none', 'errors', errs.slice(0, 3));
await b.close();
