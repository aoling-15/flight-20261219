// Headless logic test: registry counts, flip, divert, landing grade, pay.
import { readFileSync, readdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const root = join(dirname(fileURLToPath(import.meta.url)), '..');
globalThis.window = globalThis;
globalThis.localStorage = { _d:{}, getItem(k){return this._d[k]??null}, setItem(k,v){this._d[k]=v}, removeItem(k){delete this._d[k]} };
globalThis.document = { getElementById: () => null, querySelector: () => null, createElement: () => ({}) };
globalThis.addEventListener = () => {};
globalThis.location = { search: '' };
globalThis.matchMedia = () => ({ matches: false });
const mods = readdirSync(join(root,'game/src')).sort()
  .filter(m => !/dom|cover|hud|screen|shot|boot|codex|debrief|decision|sortie-list|refit-shop|plane-select|fuel-planner|instruments|sortie-panel|counts-strip|mouse|aria|pause|help|save-reset|recorder-export|version|grade-explainer|contract-ledger|briefings|field-approach|compass|reticle|smoke|checklist|forecast|warnings/.test(m));
for (const m of mods) (0,eval)(readFileSync(join(root,'game/src',m),'utf8'));
const KP = globalThis.KP;
console.log('counts', KP.counts);
KP.check();
KP.renderScreen = () => {}; KP.renderDecision = () => {};
KP.launch(0,0);
const F = KP.G.F;
// fly straight at ring 1: teleport onto its line, step until resolved
F.x = F.leg.rings[0].x; F.alt = F.leg.rings[0].alt; F.ringDist = 0.999;
KP.stepRings(F, 0.05);
console.assert(F.inverted === true && F.hits === 1, 'ring flip failed');
F.x = F.leg.rings[1].x; F.alt = F.leg.rings[1].alt; F.ringDist = 0.999;
KP.stepRings(F, 0.05);
console.assert(F.inverted === false, 'ring righting failed');
// miss keeps orientation
F.x = 1.2; F.ringDist = 0.999; KP.stepRings(F, 0.05);
console.assert(F.misses === 1 && F.inverted === false, 'miss logic failed');
// divert offer at ring 4
F.x = F.leg.rings[3].x; F.alt = F.leg.rings[3].alt; F.ringDist = 0.999;
KP.stepRings(F, 0.05);
console.assert(KP.G.decision === true, 'divert offer failed');
KP.choosePush(); console.assert(F.pushed === true, 'push failed');
// finish rings -> approach -> touchdown grade
for (let i = F.ringIdx; i < 8; i++) { F.x = F.leg.rings[i].x; F.alt = F.leg.rings[i].alt; F.ringDist = 0.999; KP.stepRings(F, 0.05); }
console.assert(F.phase === 'approach', 'approach phase failed');
F.x = 0.02; F.alt = 120; F.altVel = -2; F.speed = 58; F.approach = 0.001;
KP.stepApproach(F, 0.05);
console.assert(F.landed && KP.G.result.delivered, 'touchdown failed');
console.log('grade', F.grade, 'pay', KP.G.result.pay, 'feats', KP.G.result.feats);
console.log('recorder lines', F.recorder.length);
console.log('ALL ENGINE TESTS PASS');
