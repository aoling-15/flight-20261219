#!/usr/bin/env python3
"""Generate KESTREL POST modules. Data tables here become real registry
modules under game/src; engine modules are authored in ENGINE below."""
import os, json
ROOT = os.path.join(os.path.dirname(__file__), '..', 'game', 'src')
os.makedirs(ROOT, exist_ok=True)
FILES = {}
def add(name, code): FILES[name] = code.strip() + '\n'
def js(v): return json.dumps(v, ensure_ascii=False)

add('00-kestrel-hook-and-registry.js', """
// KESTREL POST — every ring flips the world upside down.
// Fly the dawn mail across the Vesperine Narrows while a storm front
// closes the fields behind you. Original place, job, names and art.
window.KP = {
  title: 'KESTREL POST',
  hook: 'Every ring flips the world upside down — fly the dawn mail through a closing storm.',
  place: 'the Vesperine Narrows',
  fields: [], planes: [], refits: [], hazards: [], feats: [],
  sorties: [], contracts: [], fronts: [], cargoKinds: [],
  counts: null,
  check() {
    const c = this.counts, bad = [];
    const eq = (label, a, b) => { if (a !== b) bad.push(label + ' ' + a + '!=' + b); };
    eq('fields', this.fields.length, 12);
    eq('planes', this.planes.length, 4);
    eq('refits', this.refits.length, 18);
    eq('hazards', this.hazards.length, 8);
    eq('feats', this.feats.length, 24);
    eq('sorties', this.sorties.length, 9);
    eq('contracts', this.contracts.length, 36);
    eq('fronts', this.fronts.length, 3);
    eq('legs', c.legs, 27); eq('rings', c.rings, 216);
    const ids = new Set();
    for (const list of [this.fields, this.planes, this.refits, this.feats, this.sorties, this.contracts])
      for (const x of list) { if (ids.has(x.id)) bad.push('dup ' + x.id); ids.add(x.id); }
    if (bad.length) throw new Error('registry check: ' + bad.join(', '));
    return true;
  },
};
""")

add('01-seeded-rng-and-clamp.js', """
// Deterministic rng so shot-director scenes and leg layouts repeat exactly.
KP.rng = (seed) => { let s = seed >>> 0 || 1; return () => {
  s ^= s << 13; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; };
KP.clamp = (v, a, b) => Math.max(a, Math.min(b, v));
KP.lerp = (a, b, t) => a + (b - a) * t;
KP.fmt = (n) => Math.round(n).toLocaleString('en-US');
KP.pad3 = (n) => String(Math.round(((n % 360) + 360) % 360)).padStart(3, '0');
""")

# ---- 12 fields, 4 per file ----
FIELDS = [
 ('tallowick','Tallowick','home strip','candle-wax harbour, dawn post office',118,64,0.12),
 ('brinemere','Brinemere','lagoon field','salt pans and a clinic jetty',96,58,0.2),
 ('gullspire','Gullspire','cliff strip','lighthouse relief landing',142,71,0.31),
 ('osprey','Osprey Cay','sand strip','fishing fleet mail drop',88,52,0.4),
 ('vesper','Vesper Town','town field','the Narrows market and fuel depot',164,78,0.47),
 ('halcyon','Halcyon Reach','grass field','orchard valley, calmest air',121,60,0.55),
 ('cinder','Cinder Holm','ash strip','volcano observatory post',151,69,0.62),
 ('marrow','Marrow Bay','bay field','whale-oil works and winter stores',104,57,0.7),
 ('saffron','Saffron Shoal','shoal strip','spice barges ride at anchor',92,50,0.77),
 ('tarnhelm','Tarnhelm','high field','mountain sanatorium, thin air',188,84,0.84),
 ('widow','Widowlight','rock strip','the last lamp before open sea',137,66,0.92),
 ('northgate','Northgate','far field','end of the mail line',176,80,1.0),
]
for chunk in range(3):
    rows = FIELDS[chunk*4:(chunk+1)*4]
    body = '\n'.join(
      f"KP.fields.push({{id:{js(r[0])},name:{js(r[1])},kind:{js(r[2])},note:{js(r[3])},"
      f"runwayM:{r[4]*10},heading:{r[5]},dist:{r[6]}}});" for r in rows)
    add(f'{2+chunk:02d}-fields-{rows[0][0]}-to-{rows[-1][0]}.js',
        f"// Vesperine Narrows fields {chunk*4+1}-{chunk*4+4} of 12: runway, heading, distance along the mail line.\n" + body)

PLANES = [
 ('kestrel','Kestrel Moth','the mail line workhorse',62,100,1.0,1.0,'#e8a33d'),
 ('dart','Dart Petrel','fast, thirsty, twitchy in a gust',78,82,1.25,1.35,'#4db6c9'),
 ('albatross','Albatross Van','slow barge, carries everything',52,128,0.8,1.6,'#b8c4ce'),
 ('snipe','Snipe Runner','storm kit fitted, light on fuel',70,92,1.12,0.9,'#c95d4d'),
]
for i in range(2):
    rows = PLANES[i*2:(i+1)*2]
    body = '\n'.join(
      f"KP.planes.push({{id:{js(r[0])},name:{js(r[1])},note:{js(r[2])},cruise:{r[3]},"
      f"tank:{r[4]},agility:{r[5]},cargo:{r[6]},paint:{js(r[7])}}});" for r in rows)
    add(f'{5+i:02d}-mailplanes-{rows[0][0]}-and-{rows[1][0]}.js',
        "// Selectable mailplanes: cruise knots, tank, agility, cargo pay factor.\n" + body)

# ---- 18 refits: 6 systems x 3 tiers ----
REFITS = [
 ('engine','Engine','+6 kt cruise, faster ring closure',[40,90,160]),
 ('tanks','Fuel Tanks','+18 tank, slower burn',[35,80,140]),
 ('wings','Wing Rig','sharper roll and pitch',[35,75,135]),
 ('hull','Hull Plating','storm and landing damage cut',[45,95,165]),
 ('stormkit','Storm Kit','de-ice, lightning rods, hail screens',[50,105,180]),
 ('gyro','Gyro & Radio','inverted control assist, earlier storm calls',[40,85,150]),
]
for i,(sid,name,note,costs) in enumerate(REFITS):
    rows = '\n'.join(
      f"KP.refits.push({{id:{js(sid+'-'+str(t+1))},system:{js(sid)},tier:{t+1},"
      f"name:{js(name+' '+'I II III'.split()[t])},note:{js(note)},cost:{costs[t]}}});"
      for t in range(3))
    add(f'{7+i:02d}-refit-{sid}-three-tiers.js',
        f"// Refit system {i+1} of 6 ({name}): three tiers, bought between legs with scrip.\n" + rows)

HAZARDS = [
 ('icing','Icing','ice loads the wings: pitch goes heavy',0.10),
 ('lightning','Lightning','a strike near the mast: hull and gyro suffer',0.08),
 ('shear','Wind Shear','the air drops out from under you',0.12),
 ('hail','Hail Band','hail hammers the fabric',0.09),
 ('downdraft','Downdraft','storm outflow pushes you toward the sea',0.11),
 ('crosswind','Crosswind','a hard shove off the ring line',0.13),
 ('fog','Fog Bank','the next ring hides until late',0.07),
 ('turbulence','Turbulence','the whole Narrows shakes',0.14),
]
for i in range(2):
    rows = HAZARDS[i*4:(i+1)*4]
    body = '\n'.join(
      f"KP.hazards.push({{id:{js(r[0])},name:{js(r[1])},note:{js(r[2])},power:{r[3]}}});" for r in rows)
    add(f'{13+i:02d}-storm-hazards-{rows[0][0]}-to-{rows[-1][0]}.js',
        "// Storm hazards telegraphed in flight; Storm Kit refits blunt them.\n" + body)

FEATS = [
 ('first-flip','First Flip','pass your first ring and invert the world'),
 ('righted','Righted','flip back upright through the next ring'),
 ('clean-leg','Clean Leg','land with no hull damage on the leg'),
 ('greased','Greased It','earn an S landing grade'),
 ('diverted','Wise Divert','take the divert and still deliver'),
 ('pushed','Pushed On','refuse the divert and deliver anyway'),
 ('fumes','On Fumes','land with under 8 fuel'),
 ('inverted-landing','Upside-Down Arrival','land while the world is inverted'),
 ('all-rings','Every Ring','hit all 8 rings on one leg'),
 ('skipper','Deliberate Skip','miss a ring on purpose, land upright'),
 ('storm-rider','Storm Rider','finish a leg in the third front'),
 ('night-mail','Dawn Mail','complete sortie 1'),
 ('half-line','Half the Line','complete sortie 5'),
 ('end-line','End of the Line','complete sortie 9'),
 ('rich','Scrip Baron','hold 400 scrip at once'),
 ('refitted','Fully Refitted','own any tier III refit'),
 ('feather','Feather Touch','touch down under 120 ft/min sink'),
 ('centreline','On the Paint','touch down within 2 m of centreline'),
 ('slow-approach','Slow Approach','touch down under 48 kt'),
 ('fast-mail','Fast Mail','finish a leg in under 75 seconds'),
 ('no-miss-streak','Six Straight','hit 6 rings in a row'),
 ('clinic-hero','Clinic Hero','deliver a serum contract'),
 ('lamp-keeper','Lamp Keeper','deliver to Widowlight'),
 ('northgate-post','Northgate Post','deliver to Northgate'),
]
for i in range(3):
    rows = FEATS[i*8:(i+1)*8]
    body = '\n'.join(
      f"KP.feats.push({{id:{js(r[0])},name:{js(r[1])},note:{js(r[2])}}});" for r in rows)
    add(f'{15+i:02d}-feats-{rows[0][0]}-to-{rows[-1][0]}.js',
        "// Feats checked against the flight recorder at debrief.\n" + body)

add('18-three-cargo-kinds.js', """
// Three cargo kinds per field forge the 36 contracts.
KP.cargoKinds.push(
  { id: 'letters', name: 'Letter Sacks', pay: 1.0, note: 'the ordinary dawn mail' },
  { id: 'serum', name: 'Clinic Serum', pay: 1.7, note: 'cold-boxed, clock ticking' },
  { id: 'lamp-oil', name: 'Lamp Oil & Parts', pay: 1.35, note: 'keeps the Narrows lit' },
);
""")

add('19-forge-36-contracts.js', """
// 12 fields x 3 cargo kinds = 36 contracts, pay scaled by distance.
for (const f of KP.fields) for (const c of KP.cargoKinds) {
  KP.contracts.push({
    id: f.id + '-' + c.id, field: f.id, cargo: c.id,
    name: c.name + ' for ' + f.name,
    pay: Math.round((34 + f.dist * 66) * c.pay),
  });
}
""")

FRONTS = [
 ('front-1','First Front','a grey wall chewing the western fields',0.35),
 ('front-2','Second Front','hail cores and a closing ceiling',0.62),
 ('front-3','The Long Front','the whole Narrows goes dark behind you',0.9),
]
body = '\n'.join(
  f"KP.fronts.push({{id:{js(r[0])},name:{js(r[1])},note:{js(r[2])},power:{r[3]}}});" for r in FRONTS)
add('20-three-storm-fronts.js',
    "// Three storm fronts, one per three sorties; power drives hazard rate and closure speed.\n" + body)

SORTIES = [
 ('s1','Dawn Letters','tallowick','brinemere','letters'),
 ('s2','Clinic Run','brinemere','gullspire','serum'),
 ('s3','Lighthouse Relief','gullspire','osprey','lamp-oil'),
 ('s4','Market Day Mail','osprey','vesper','letters'),
 ('s5','Orchard Serum','vesper','halcyon','serum'),
 ('s6','Observatory Post','halcyon','cinder','letters'),
 ('s7','Winter Stores','cinder','marrow','lamp-oil'),
 ('s8','Sanatorium Climb','saffron','tarnhelm','serum'),
 ('s9','Last Lamp North','widow','northgate','letters'),
]
for chunk in range(3):
    rows = SORTIES[chunk*3:(chunk+1)*3]
    body = '\n'.join(
      f"KP.sorties.push({{id:{js(r[0])},name:{js(r[1])},from:{js(r[2])},to:{js(r[3])},"
      f"cargo:{js(r[4])},front:{chunk},legs:3,ringsPerLeg:8}});" for r in rows)
    add(f'{21+chunk:02d}-sorties-{rows[0][0]}-to-{rows[-1][0]}.js',
        f"// Sorties {chunk*3+1}-{chunk*3+3} under storm front {chunk+1}; each sortie is 3 legs of 8 flip rings.\n" + body)

add('24-counts-measured-from-registry.js', """
// Counts are measured from the registries, never hand-written into the strip.
KP.counts = {
  sorties: KP.sorties.length,
  legs: KP.sorties.reduce((a, s) => a + s.legs, 0),
  rings: KP.sorties.reduce((a, s) => a + s.legs * s.ringsPerLeg, 0),
  fields: KP.fields.length,
  contracts: KP.contracts.length,
  refits: KP.refits.length,
  fronts: KP.fronts.length,
  feats: KP.feats.length,
  planes: KP.planes.length,
  hazards: KP.hazards.length,
};
KP.countsStrip = () => {
  const c = KP.counts;
  return c.sorties + ' SORTIES · ' + c.legs + ' LEGS · ' + c.rings + ' FLIP RINGS · ' +
    c.fields + ' FIELDS · ' + c.contracts + ' CONTRACTS · ' + c.refits + ' REFITS · ' +
    c.fronts + ' STORM FRONTS · ' + c.feats + ' FEATS · ' + c.planes + ' MAILPLANES';
};
KP.check();
""")

# ================= ENGINE =================
add('25-save-and-ledger.js', """
// Persistent campaign: scrip, refits, finished legs, feats. localStorage only.
KP.save = (() => {
  const blank = { scrip: 120, owned: {}, done: {}, feats: {}, planeId: 'kestrel', fuelPct: 80 };
  try { return Object.assign(blank, JSON.parse(localStorage.getItem('kestrel-post') || '{}')); }
  catch { return blank; }
})();
KP.persist = () => { try { localStorage.setItem('kestrel-post', JSON.stringify(KP.save)); } catch {} };
KP.legKey = (s, l) => s + '-' + l;
KP.legUnlocked = (s, l) => (s === 0 && l === 0) ||
  !!KP.save.done[KP.legKey(l > 0 ? s : s - 1, l > 0 ? l - 1 : 2)];
KP.nextLeg = () => {
  for (let s = 0; s < 9; s++) for (let l = 0; l < 3; l++)
    if (!KP.save.done[KP.legKey(s, l)]) return { s, l };
  return { s: 8, l: 2 };
};
""")

add('26-synth-audio-chimes-no-drone.js', """
// Synthesised chimes and thuds only — no continuous engine drone.
KP.audio = { ctx: null, muted: false,
  ensure() { if (!this.ctx) { try { this.ctx = new (window.AudioContext || window.webkitAudioContext)(); } catch {} }
    if (this.ctx && this.ctx.state === 'suspended') this.ctx.resume(); },
  tone(freq, dur, type, gain, slide) { if (this.muted || !this.ctx) return;
    const t = this.ctx.currentTime, o = this.ctx.createOscillator(), g = this.ctx.createGain();
    o.type = type || 'sine'; o.frequency.setValueAtTime(freq, t);
    if (slide) o.frequency.exponentialRampToValueAtTime(slide, t + dur);
    g.gain.setValueAtTime(gain || 0.08, t); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g).connect(this.ctx.destination); o.start(t); o.stop(t + dur); },
  ring(flip) { this.tone(flip ? 880 : 660, 0.35, 'sine', 0.09, flip ? 440 : 990);
    this.tone(flip ? 440 : 990, 0.3, 'triangle', 0.05); },
  miss() { this.tone(196, 0.25, 'triangle', 0.06, 147); },
  warn() { this.tone(1175, 0.14, 'square', 0.035); setTimeout(() => this.tone(1175, 0.14, 'square', 0.035), 180); },
  thud(good) { this.tone(good ? 98 : 65, 0.4, 'sine', 0.14, 45); if (good) this.tone(523, 0.5, 'sine', 0.06); },
  click() { this.tone(740, 0.07, 'triangle', 0.04); },
};
""")

add('27-input-keyboard-mouse-touch.js', """
// One action layer for keyboard, mouse drag and touch buttons.
KP.keys = new Set(); KP.mouseSteer = null;
KP.input = () => {
  const k = KP.keys;
  let roll = (k.has('arrowright') || k.has('d') ? 1 : 0) - (k.has('arrowleft') || k.has('a') ? 1 : 0);
  let pitch = (k.has('arrowup') || k.has('w') ? 1 : 0) - (k.has('arrowdown') || k.has('s') ? 1 : 0);
  if (KP.mouseSteer) { roll += KP.mouseSteer.x; pitch += KP.mouseSteer.y; }
  return { roll: KP.clamp(roll, -1, 1), pitch: KP.clamp(pitch, -1, 1),
    throttleUp: k.has('r') || k.has('=') || k.has('+'), throttleDown: k.has('f') || k.has('-') };
};
window.addEventListener('keydown', (e) => {
  const key = e.key.toLowerCase();
  if (['arrowup','arrowdown','arrowleft','arrowright',' '].includes(key)) e.preventDefault();
  KP.keys.add(key); KP.audio.ensure();
  if (key === 'm') { KP.audio.muted = !KP.audio.muted; KP.syncMute(); }
  if (key === 'c' && KP.G.screen === 'flight') KP.G.cockpit = !KP.G.cockpit;
  if (key === 'p' && KP.G.screen === 'flight') KP.G.paused = !KP.G.paused;
  if (key === 'tab') { e.preventDefault(); KP.toggleCodex(); }
  if (KP.G.decision) { if (key === '1') KP.chooseDivert(); if (key === '2') KP.choosePush(); }
});
window.addEventListener('keyup', (e) => KP.keys.delete(e.key.toLowerCase()));
""")

add('28-leg-builder-seeded-rings.js', """
// A leg: 8 flip rings on a seeded line from one field toward the next.
// Ring altitude/lateral offsets are the steering puzzle; skipping is legal.
KP.buildLeg = (s, l) => {
  const sortie = KP.sorties[s], rng = KP.rng(1900 + s * 131 + l * 17);
  const rings = [];
  let x = 0, alt = 1400;
  for (let i = 0; i < sortie.ringsPerLeg; i++) {
    x = KP.clamp(x + (rng() - 0.5) * 1.15, -0.78, 0.78);
    alt = KP.clamp(alt + (rng() - 0.5) * 1150, 650, 2600);
    rings.push({ x: +x.toFixed(2), alt: Math.round(alt), hit: null });
  }
  const from = KP.fields.find(f => f.id === sortie.from);
  const to = KP.fields.find(f => f.id === sortie.to);
  const altField = KP.fields[Math.min(11, KP.fields.indexOf(to) + 1)] || from;
  const contract = KP.contracts.find(c => c.field === sortie.to && c.cargo === sortie.cargo);
  return { sortie, from, to, altField, contract, rings };
};
""")

add('29-flight-state-and-launch.js', """
// Flight state: one leg at a time, recorder always running.
KP.G = { screen: 'cover', paused: false, cockpit: false, decision: false,
  selSortie: 0, selLeg: 0, F: null, result: null, time: 0 };
KP.launch = (s, l) => {
  const leg = KP.buildLeg(s, l);
  const plane = KP.planes.find(p => p.id === KP.save.planeId) || KP.planes[0];
  const fx = KP.refitEffects();
  const tank = plane.tank + fx.tank;
  KP.G.F = {
    s, l, leg, plane, fx, phase: 'rings', time: 0,
    x: 0, alt: 1400, altVel: 0, bank: 0, pitchVis: 0,
    speed: plane.cruise * 0.8, throttle: 0.62,
    heading: leg.to.heading, fuel: tank * KP.save.fuelPct / 100, fuelMax: tank,
    hull: 100, inverted: false, flipAnim: 0, ringIdx: 0, ringDist: 0,
    approach: 1, storm: 0.12 + KP.fronts[leg.sortie.front].power * 0.25,
    dest: leg.to, diverted: false, pushed: false, decisionDone: false,
    streak: 0, maxStreak: 0, hits: 0, misses: 0, flips: 0, damage: 0,
    hazardT: 9, hazard: null, hazardWarn: 0, gust: 0, banner: '', bannerT: 0,
    recorder: [], shake: 0, landed: false, grade: null,
  };
  KP.record('Takeoff ' + leg.from.name + ' → ' + leg.to.name + ' · ' + leg.contract.name);
  KP.record('Fuel ' + Math.round(KP.G.F.fuel) + '/' + tank + ' · ' + KP.fronts[leg.sortie.front].name + ' closing');
  KP.G.screen = 'flight'; KP.G.paused = false; KP.G.decision = false;
  KP.renderScreen();
};
KP.record = (text) => { const F = KP.G.F; if (!F) return;
  const t = Math.floor(F.time); F.recorder.push(
    String(Math.floor(t / 60)).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0') + '  ' + text); };
KP.banner = (text, secs) => { const F = KP.G.F; if (F) { F.banner = text; F.bannerT = secs || 2.6; } };
""")

add('30-refit-effects-ledger.js', """
// Owned refits fold into real flight numbers.
KP.refitTier = (system) => [3, 2, 1].find(t => KP.save.owned[system + '-' + t]) || 0;
KP.refitEffects = () => ({
  engine: KP.refitTier('engine') * 6,
  tank: KP.refitTier('tanks') * 18,
  burn: 1 - KP.refitTier('tanks') * 0.09,
  agility: 1 + KP.refitTier('wings') * 0.16,
  armour: 1 - KP.refitTier('hull') * 0.2,
  stormkit: KP.refitTier('stormkit'),
  gyro: KP.refitTier('gyro'),
});
KP.buyRefit = (id) => {
  const r = KP.refits.find(x => x.id === id);
  if (!r || KP.save.owned[id] || KP.save.scrip < r.cost) return false;
  if (r.tier > 1 && !KP.save.owned[r.system + '-' + (r.tier - 1)]) return false;
  KP.save.scrip -= r.cost; KP.save.owned[id] = true; KP.persist();
  KP.audio.click(); return true;
};
""")

add('31-fuel-planner-and-burn.js', """
// Fuel planner: load less, fly lighter and quicker; load more, survive a divert.
KP.fuelPlan = () => {
  const plane = KP.planes.find(p => p.id === KP.save.planeId) || KP.planes[0];
  const tank = plane.tank + KP.refitEffects().tank;
  const load = tank * KP.save.fuelPct / 100;
  const burnPerMin = (0.55 + 0.62 * 0.9) * KP.refitEffects().burn * 60 / 10;
  return { tank, load, minutes: load / burnPerMin,
    weightNote: KP.save.fuelPct < 55 ? 'light — sharper handling, no divert margin'
      : KP.save.fuelPct > 85 ? 'heavy — sluggish, full divert margin' : 'balanced load' };
};
KP.burnFuel = (F, dt) => {
  if (F.fuel <= 0) return;
  F.fuel = Math.max(0, F.fuel - dt * (0.32 + F.throttle * 0.62) * F.fx.burn);
  if (F.fuel === 0) { KP.record('Tanks dry — gliding'); KP.banner('TANKS DRY — GLIDE HER IN', 3); KP.audio.warn(); }
};
""")

add('32-physics-bank-pitch-stall.js', """
// Arcade flight model: bank to turn, pitch to climb, throttle for speed.
// Inverted flight flips pitch sense and gravity bites harder — that is the hook.
KP.stepPhysics = (F, dt) => {
  const inp = KP.input(), ag = F.plane.agility * F.fx.agility *
    (KP.save.fuelPct < 55 ? 1.1 : KP.save.fuelPct > 85 ? 0.92 : 1);
  F.bank = KP.lerp(F.bank, inp.roll * 0.95, Math.min(1, dt * 4.2 * ag));
  F.x = KP.clamp(F.x + F.bank * dt * 0.52 * ag + F.gust * dt, -1.25, 1.25);
  F.heading = (F.heading + F.bank * dt * 16 + 360) % 360;
  const pitchSense = F.inverted ? -1 : 1;
  const climb = inp.pitch * pitchSense * 460 * ag * (F.speed / F.plane.cruise);
  const gravity = (F.inverted ? 92 : 34) * (1 - F.fx.gyro * 0.14);
  const stallSink = F.speed < 44 ? (44 - F.speed) * 14 : 0;
  F.altVel = KP.lerp(F.altVel, climb - gravity - stallSink, Math.min(1, dt * 3));
  F.alt += F.altVel * dt;
  F.pitchVis = KP.lerp(F.pitchVis, inp.pitch * pitchSense, Math.min(1, dt * 5));
  if (inp.throttleUp) F.throttle = KP.clamp(F.throttle + dt * 0.55, 0, 1);
  if (inp.throttleDown) F.throttle = KP.clamp(F.throttle - dt * 0.55, 0, 1);
  const target = F.fuel > 0
    ? (F.plane.cruise + F.fx.engine) * (0.52 + F.throttle * 0.78)
    : 47;
  F.speed = KP.lerp(F.speed, target, Math.min(1, dt * (F.fuel > 0 ? 0.55 : 0.25)));
  F.gust = KP.lerp(F.gust, 0, Math.min(1, dt * 0.8));
  F.flipAnim = Math.max(0, F.flipAnim - dt * 1.6);
  F.shake = Math.max(0, F.shake - dt * 2.2);
  F.bannerT = Math.max(0, F.bannerT - dt);
  KP.burnFuel(F, dt);
};
""")

add('33-rings-and-the-flip.js', """
// Passing a ring inverts the world. Missing one keeps you upright —
// sometimes the deliberate skip is the only way to land the right way up.
KP.stepRings = (F, dt) => {
  if (F.phase !== 'rings') return;
  F.ringDist += dt * (F.speed / 62) / 6.4;
  if (F.ringDist < 1) return;
  F.ringDist = 0;
  const ring = F.leg.rings[F.ringIdx];
  const dx = Math.abs(F.x - ring.x), dalt = Math.abs(F.alt - ring.alt);
  if (dx < 0.36 && dalt < 360) {
    ring.hit = true; F.hits++; F.streak++; F.maxStreak = Math.max(F.maxStreak, F.streak);
    F.inverted = !F.inverted; F.flips++; F.flipAnim = 1; F.shake = Math.max(F.shake, 0.35);
    KP.banner(F.inverted ? 'RING ' + (F.ringIdx + 1) + ' — WORLD INVERTED · pitch sense flipped'
                         : 'RING ' + (F.ringIdx + 1) + ' — WORLD RIGHTED', 2.8);
    KP.record('Ring ' + (F.ringIdx + 1) + ' hit — ' + (F.inverted ? 'inverted' : 'righted'));
    KP.audio.ring(F.inverted);
  } else {
    ring.hit = false; F.misses++; F.streak = 0;
    KP.banner('RING ' + (F.ringIdx + 1) + ' MISSED — still ' + (F.inverted ? 'inverted' : 'upright'), 2.2);
    KP.record('Ring ' + (F.ringIdx + 1) + ' missed (off by ' + Math.round(dalt) + ' ft)');
    KP.audio.miss();
  }
  F.ringIdx++;
  if (F.ringIdx === 4 && !F.decisionDone) KP.offerDivert();
  if (F.ringIdx >= F.leg.rings.length) {
    F.phase = 'approach'; F.approach = 1;
    KP.banner('FINAL APPROACH — ' + F.dest.name + ' · descend, centre, slow to 50–65 kt', 3.4);
    KP.record('Final approach ' + F.dest.name + (F.inverted ? ' (INVERTED)' : ''));
  }
};
""")

add('34-storm-closure-and-hazards.js', """
// The front closes fields on a clock; hazards are telegraphed, then bite.
KP.stepStorm = (F, dt) => {
  const front = KP.fronts[F.leg.sortie.front];
  F.storm = KP.clamp(F.storm + dt * 0.0062 * front.power * (F.pushed ? 1.7 : 1), 0, 1);
  if (F.pushed && F.storm > 0.72) KP.damage(F, dt * 1.5, 'storm battering');
  F.hazardT -= dt;
  if (F.hazardWarn > 0) {
    F.hazardWarn -= dt;
    if (F.hazardWarn <= 0 && F.hazard) KP.applyHazard(F, F.hazard);
  } else if (F.hazardT <= 0 && F.phase === 'rings') {
    const rng = Math.random;
    F.hazard = KP.hazards[Math.floor(rng() * KP.hazards.length)];
    F.hazardWarn = 1.4 + F.fx.gyro * 0.5;
    F.hazardT = (15 - front.power * 7) * (0.7 + rng() * 0.7);
    KP.banner('⚠ ' + F.hazard.name.toUpperCase() + ' AHEAD — ' + F.hazard.note, 2.4);
    KP.audio.warn();
  }
};
KP.damage = (F, amount, why) => {
  const dealt = amount * F.fx.armour;
  F.hull = Math.max(0, F.hull - dealt); F.damage += dealt;
  if (amount >= 2) KP.record('Hull -' + Math.round(dealt) + ' (' + why + ') → ' + Math.round(F.hull));
  if (F.hull <= 0 && !F.landed) KP.finishLeg(false, 'Hull gave out — ditched in the Narrows.');
};
KP.applyHazard = (F, h) => {
  const blunt = 1 - F.fx.stormkit * 0.26, p = h.power * blunt;
  F.shake = Math.max(F.shake, 0.7);
  if (h.id === 'icing') { F.speed -= 9 * blunt; F.altVel -= 160 * blunt; }
  if (h.id === 'lightning') KP.damage(F, 7 * blunt, 'lightning');
  if (h.id === 'shear' || h.id === 'downdraft') F.altVel -= 420 * p * 3;
  if (h.id === 'hail') KP.damage(F, 5 * blunt, 'hail');
  if (h.id === 'crosswind') F.gust = (Math.random() < 0.5 ? -1 : 1) * 0.55 * blunt;
  if (h.id === 'fog') KP.banner('FOG — trust the instruments: ALT / SPD / HDG', 2.6);
  if (h.id === 'turbulence') { F.gust = (Math.random() - 0.5) * 0.7; F.altVel += (Math.random() - 0.5) * 260; }
  KP.record(h.name + ' struck' + (F.fx.stormkit ? ' (storm kit blunted it)' : ''));
  F.hazard = null;
};
""")

add('35-divert-or-push.js', """
// Mid-leg the destination starts closing. Divert safe for less pay,
// or push through the front for a bonus and a battering.
KP.offerDivert = () => {
  const F = KP.G.F; F.decisionDone = true; KP.G.decision = true;
  KP.record(KP.fronts[F.leg.sortie.front].name + ' closing ' + F.dest.name + ' — divert or push?');
  KP.audio.warn(); KP.renderDecision();
};
KP.chooseDivert = () => {
  const F = KP.G.F; KP.G.decision = false; F.diverted = true;
  F.dest = F.leg.altField; F.storm = Math.max(0.1, F.storm - 0.22);
  KP.record('DIVERTED to ' + F.dest.name + ' — pay cut, hull safe');
  KP.banner('DIVERTING — ' + F.dest.name + ' · storm falling behind', 3);
  KP.audio.click(); KP.renderScreen();
};
KP.choosePush = () => {
  const F = KP.G.F; KP.G.decision = false; F.pushed = true;
  KP.record('PUSHING ON into ' + F.dest.name + ' — bonus if you make it');
  KP.banner('PUSHING ON — front closing fast, bonus on delivery', 3);
  KP.audio.click(); KP.renderScreen();
};
""")

add('36-approach-and-graded-landing.js', """
// Final approach: centreline, sink rate, speed and orientation grade the landing.
KP.stepApproach = (F, dt) => {
  if (F.phase !== 'approach') return;
  F.approach -= dt * (F.speed / 62) / 15;
  if (F.approach <= 0 || F.alt <= 45) KP.touchdown(F);
};
KP.gradeLanding = (F) => {
  const centre = Math.abs(F.x), sink = Math.max(0, -F.altVel * 60);
  let score = 100 - centre * 46 - Math.max(0, sink - 160) / 9
    - Math.max(0, F.speed - 66) * 1.5 - Math.max(0, 46 - F.speed) * 1.2
    - (F.inverted ? 26 : 0) - F.damage * 0.35;
  score = Math.round(KP.clamp(score, 0, 100));
  const grade = score >= 88 ? 'S' : score >= 74 ? 'A' : score >= 58 ? 'B' : score >= 40 ? 'C' : 'D';
  return { score, grade, centreM: Math.round(centre * 22), sink: Math.round(sink) };
};
KP.touchdown = (F) => {
  if (F.landed) return;
  const g = KP.gradeLanding(F); F.grade = g;
  if (g.sink > 900 || F.speed > 96) KP.damage(F, 16, 'heavy arrival');
  else if (g.sink > 550) KP.damage(F, 7, 'firm arrival');
  if (F.inverted) KP.damage(F, 6, 'inverted arrival');
  KP.record('Touchdown ' + F.dest.name + ' — grade ' + g.grade + ' (' + g.score + '), sink ' +
    g.sink + ' ft/min, ' + g.centreM + ' m off centre, ' + Math.round(F.speed) + ' kt');
  KP.audio.thud(g.score >= 58);
  KP.finishLeg(true, 'Delivered to ' + F.dest.name + '.');
};
""")

add('37-pay-ledger-and-feats-check.js', """
// Pay and feats are settled from the recorder facts at debrief.
KP.settleLeg = (F, delivered) => {
  if (!delivered) return { pay: 0, feats: [] };
  let pay = F.leg.contract.pay / 3 * F.plane.cargo;
  pay += F.hits * 4 + (F.grade ? F.grade.score * 0.35 : 0);
  if (F.pushed) pay *= 1.45;
  if (F.diverted) pay *= 0.68;
  pay = Math.round(pay);
  KP.save.scrip += pay;
  const key = KP.legKey(F.s, F.l);
  const prev = KP.save.done[key];
  if (!prev || 'SABCD'.indexOf(F.grade.grade) < 'SABCD'.indexOf(prev)) KP.save.done[key] = F.grade.grade;
  const earned = [];
  const award = (id, ok) => { if (ok && !KP.save.feats[id]) { KP.save.feats[id] = true; earned.push(id); } };
  award('first-flip', F.flips >= 1); award('righted', F.flips >= 2);
  award('clean-leg', F.damage < 0.5); award('greased', F.grade.grade === 'S');
  award('diverted', F.diverted); award('pushed', F.pushed);
  award('fumes', F.fuel < 8); award('inverted-landing', F.inverted);
  award('all-rings', F.hits === 8); award('skipper', F.misses >= 1 && !F.inverted);
  award('storm-rider', F.leg.sortie.front === 2);
  award('night-mail', F.s === 0 && F.l === 2); award('half-line', F.s === 4 && F.l === 2);
  award('end-line', F.s === 8 && F.l === 2); award('rich', KP.save.scrip >= 400);
  award('refitted', KP.refits.some(r => r.tier === 3 && KP.save.owned[r.id]));
  award('feather', F.grade.sink < 120); award('centreline', F.grade.centreM <= 2);
  award('slow-approach', F.speed < 48); award('fast-mail', F.time < 75);
  award('no-miss-streak', F.maxStreak >= 6);
  award('clinic-hero', F.leg.sortie.cargo === 'serum');
  award('lamp-keeper', F.dest.id === 'widow'); award('northgate-post', F.dest.id === 'northgate');
  KP.persist();
  return { pay, feats: earned };
};
KP.finishLeg = (delivered, note) => {
  const F = KP.G.F; if (!F || F.landed) return;
  F.landed = true; F.phase = 'landed';
  if (!delivered && !F.grade) F.grade = { score: 0, grade: '—', centreM: 0, sink: 0 };
  KP.record(note);
  const settled = KP.settleLeg(F, delivered);
  KP.G.result = { delivered, note, pay: settled.pay, feats: settled.feats };
  KP.G.screen = 'debrief'; KP.renderScreen();
};
""")

add('38-flight-step-orchestrator.js', """
// One fixed-order step: physics, rings, storm, approach, sea check.
KP.stepFlight = (dt) => {
  const F = KP.G.F;
  if (!F || KP.G.paused || KP.G.decision || F.landed) return;
  F.time += dt;
  KP.stepPhysics(F, dt);
  KP.stepRings(F, dt);
  if (KP.G.decision || F.landed) return;
  KP.stepStorm(F, dt);
  KP.stepApproach(F, dt);
  if (F.phase === 'rings' && F.alt <= 60) {
    KP.finishLeg(false, 'Ditched in the Narrows at ' + Math.round(F.speed) + ' kt.');
  }
  F.alt = KP.clamp(F.alt, 0, 3400);
};
""")

# ================= RENDER (canvas scene) =================
add('39-render-sky-and-sun.js', """
// Dawn sky — or, inverted, a sea overhead and sky under the keel.
KP.drawSky = (c, W, H, F, t) => {
  const inv = F && F.inverted, horizon = H * 0.56;
  const g = c.createLinearGradient(0, 0, 0, H);
  if (!inv) { g.addColorStop(0, '#1d3a5f'); g.addColorStop(0.42, '#7a6a8f');
    g.addColorStop(0.56, '#e8906a'); g.addColorStop(0.58, '#2e5f74'); g.addColorStop(1, '#17384a'); }
  else { g.addColorStop(0, '#12303f'); g.addColorStop(0.4, '#2e5f74');
    g.addColorStop(0.56, '#e8906a'); g.addColorStop(0.58, '#7a6a8f'); g.addColorStop(1, '#1d3a5f'); }
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  // sun low over the Narrows (moon-pale when inverted)
  const sx = W * 0.72, sy = inv ? H * 0.82 : H * 0.47;
  const sg = c.createRadialGradient(sx, sy, 4, sx, sy, 150);
  sg.addColorStop(0, inv ? 'rgba(220,230,255,0.95)' : 'rgba(255,214,150,0.98)');
  sg.addColorStop(0.18, inv ? 'rgba(180,200,240,0.45)' : 'rgba(255,170,100,0.5)');
  sg.addColorStop(1, 'rgba(255,170,100,0)');
  c.fillStyle = sg; c.fillRect(sx - 160, sy - 160, 320, 320);
  c.fillStyle = inv ? '#e8eeff' : '#ffd98f';
  c.beginPath(); c.arc(sx, sy, inv ? 22 : 30, 0, 7); c.fill();
  // stars fade in the upper sky / lower sky when inverted
  c.fillStyle = 'rgba(255,255,255,0.75)';
  const rng = KP.rng(42);
  for (let i = 0; i < 90; i++) { const x = rng() * W, y = rng() * H * 0.4;
    c.globalAlpha = 0.25 + rng() * 0.6; c.fillRect(x, inv ? H - y : y, 2, 2); }
  c.globalAlpha = 1;
  return horizon;
};
""")

add('40-render-islands-and-sea.js', """
// Recognisable terrain: layered island ridges, lighthouse, harbour lights,
// sea sparkle. Parallax slides with heading and time.
KP.drawTerrain = (c, W, H, F, t, horizon) => {
  const inv = F && F.inverted, dir = inv ? -1 : 1;
  const slide = ((F ? F.heading * 2.2 : t * 14) % 420);
  const ridge = (base, amp, col, seed, speed) => {
    const rng = KP.rng(seed); c.fillStyle = col; c.beginPath();
    c.moveTo(-60, horizon);
    for (let x = -60; x <= W + 60; x += 60) {
      const h = amp * (0.35 + rng() * 0.85) * (0.7 + 0.3 * Math.sin((x + slide * speed) / 260));
      c.lineTo(x, horizon - dir * h);
    }
    c.lineTo(W + 60, horizon); c.closePath(); c.fill();
  };
  ridge(0, 118, inv ? '#31456b' : '#4a4a72', 7, 0.4);
  ridge(0, 74, inv ? '#22344f' : '#2f4457', 13, 0.8);
  // near island with lighthouse and lit windows
  const ix = W * 0.16 - (slide % 180) * 0.4, iy = horizon;
  c.fillStyle = inv ? '#1a2c40' : '#243d33';
  c.beginPath(); c.moveTo(ix - 190, iy); c.quadraticCurveTo(ix, iy - dir * 96, ix + 210, iy);
  c.closePath(); c.fill();
  const lx = ix + 96, ly = iy - dir * 78;
  c.fillStyle = '#e8e2d4'; c.fillRect(lx - 7, Math.min(ly, ly - dir * 54), 14, 54);
  c.fillStyle = '#c94d4d'; c.fillRect(lx - 7, Math.min(ly - dir * 18, ly - dir * 34), 14, 16);
  const beam = c.createRadialGradient(lx, ly - dir * 58, 2, lx, ly - dir * 58, 90);
  beam.addColorStop(0, 'rgba(255,240,180,0.9)'); beam.addColorStop(1, 'rgba(255,240,180,0)');
  c.fillStyle = beam; c.fillRect(lx - 95, ly - dir * 58 - 95, 190, 190);
  c.fillStyle = '#ffd98f';
  const rng = KP.rng(99);
  for (let i = 0; i < 26; i++) c.fillRect(ix - 150 + rng() * 300, iy - dir * (6 + rng() * 34), 3, 3);
  // sea sparkle (above when inverted)
  c.strokeStyle = 'rgba(255,205,150,0.5)'; c.lineWidth = 2;
  for (let i = 0; i < 34; i++) {
    const y = horizon + dir * (14 + ((i * 37 + t * 26) % (H - horizon - 30)));
    const x = (i * 173 + t * 30) % W, len = 18 + (i % 5) * 12;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + len, y); c.stroke();
  }
};
""")

add('41-render-clouds.js', """
// Cloud decks above and below; fog hazard thickens them.
KP.drawClouds = (c, W, H, F, t) => {
  const fog = F && F.hazard && F.hazard.id === 'fog';
  const puff = (x, y, s, a) => { c.fillStyle = 'rgba(240,238,248,' + a + ')';
    for (const [dx, dy, r] of [[0,0,1],[-0.8,0.12,0.7],[0.8,0.1,0.75],[0.2,-0.28,0.62]]) {
      c.beginPath(); c.ellipse(x + dx * s, y + dy * s, r * s, r * s * 0.42, 0, 0, 7); c.fill(); } };
  for (let i = 0; i < 9; i++) {
    const x = ((i * 251 - t * (16 + i * 3)) % (W + 320) + W + 320) % (W + 320) - 160;
    puff(x, 70 + (i % 4) * 56, 62 + (i % 3) * 26, 0.5);
    puff((x + 420) % (W + 200) - 100, H - 70 - (i % 3) * 36, 54 + (i % 4) * 14, 0.22);
  }
  if (fog) { c.fillStyle = 'rgba(220,224,235,0.42)'; c.fillRect(0, 0, W, H); }
};
""")

add('42-render-storm-wall.js', """
// The closing front: a dark wall eating the left of the sky, rain at its edge.
KP.drawStormWall = (c, W, H, F, t) => {
  const storm = F ? F.storm : 0.34;
  const edge = W * (0.02 + storm * 0.34);
  const g = c.createLinearGradient(0, 0, edge + 190, 0);
  g.addColorStop(0, 'rgba(16,20,34,0.96)'); g.addColorStop(0.72, 'rgba(30,36,56,0.82)');
  g.addColorStop(1, 'rgba(30,36,56,0)');
  c.fillStyle = g; c.fillRect(0, 0, edge + 200, H);
  c.fillStyle = 'rgba(24,30,48,0.9)';
  for (let i = 0; i < 16; i++) {
    const y = (i * 61 + Math.sin(t * 0.7 + i) * 14) % H;
    c.beginPath(); c.ellipse(edge - 30 + Math.sin(i * 2.4) * 46, y, 96, 44, 0, 0, 7); c.fill();
  }
  // rain streaks near the edge + occasional lightning sheet
  c.strokeStyle = 'rgba(190,210,240,0.55)'; c.lineWidth = 1.6;
  for (let i = 0; i < 70; i++) {
    const x = (i * 47 + t * 320) % (edge + 150), y = (i * 89 + t * 520) % H;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x - 7, y + 24); c.stroke();
  }
  if (Math.sin(t * 2.7) > 0.985) { c.fillStyle = 'rgba(220,230,255,0.28)'; c.fillRect(0, 0, edge + 160, H); }
  c.fillStyle = 'rgba(255,220,170,0.92)'; c.font = '700 15px system-ui';
  c.fillText('◀ STORM FRONT CLOSING', 18, 66);
};
""")

add('43-render-flip-rings.js', """
// Next three rings ahead, growing as they close; the active ring is gold,
// the one after teal. Offset from centre is the steering error to null.
KP.drawRings = (c, W, H, F, t) => {
  if (!F || F.phase !== 'rings') return;
  for (let k = 2; k >= 0; k--) {
    const idx = F.ringIdx + k, ring = F.leg.rings[idx];
    if (!ring) continue;
    const prog = k === 0 ? F.ringDist : -k * 0.55;
    const scale = KP.lerp(0.16, 1.15, Math.max(0, prog));
    const cx = W / 2 + (ring.x - F.x) * W * 0.34 * (1.25 - scale * 0.55);
    const cy = H * 0.46 - (ring.alt - F.alt) / 900 * H * 0.3 * (1.25 - scale * 0.55)
      * (F.inverted ? -1 : 1);
    const r = 128 * scale;
    c.save(); c.translate(cx, cy);
    c.strokeStyle = k === 0 ? '#ffd166' : 'rgba(94,220,205,0.75)';
    c.lineWidth = Math.max(3, 13 * scale);
    c.shadowColor = k === 0 ? '#ffb703' : '#2ec4b6'; c.shadowBlur = 22 * scale;
    c.beginPath(); c.ellipse(0, 0, r, r * 0.92, 0, 0, 7); c.stroke();
    c.shadowBlur = 0; c.strokeStyle = 'rgba(255,255,255,0.85)'; c.lineWidth = 2;
    c.beginPath(); c.ellipse(0, 0, r * 0.86, r * 0.79, 0, 0, 7); c.stroke();
    // chevrons point the flip direction
    c.fillStyle = k === 0 ? '#ffd166' : 'rgba(94,220,205,0.8)';
    c.font = '700 ' + Math.max(11, 22 * scale) + 'px system-ui'; c.textAlign = 'center';
    c.fillText(F.inverted ? '▲ FLIP' : '▼ FLIP', 0, -r - 12 * scale);
    c.fillText(String(idx + 1), 0, r + 26 * scale);
    c.restore();
  }
  c.textAlign = 'left';
};
""")

add('44-render-runway-approach.js', """
// Runway in perspective with threshold, centreline, approach lights and
// the destination field name; grows through the approach.
KP.drawRunway = (c, W, H, F, t) => {
  if (!F || (F.phase !== 'approach' && F.phase !== 'landed')) return;
  const p = F.phase === 'landed' ? 1 : 1 - F.approach;
  const cx = W / 2 - F.x * W * 0.3, horizon = H * 0.56;
  const nearW = KP.lerp(46, 430, p), farW = KP.lerp(10, 54, p);
  const nearY = KP.lerp(horizon + 60, H + 40, p), farY = KP.lerp(horizon + 8, horizon + 66, p);
  const dir = F.inverted ? -1 : 1;
  c.save(); c.translate(0, F.inverted ? H : 0); c.scale(1, dir);
  c.fillStyle = '#2c3138';
  c.beginPath(); c.moveTo(cx - farW, farY); c.lineTo(cx + farW, farY);
  c.lineTo(cx + nearW, nearY); c.lineTo(cx - nearW, nearY); c.closePath(); c.fill();
  c.strokeStyle = '#f4f1e6'; c.lineWidth = 3;
  c.beginPath(); c.moveTo(cx - farW, farY); c.lineTo(cx - nearW, nearY);
  c.moveTo(cx + farW, farY); c.lineTo(cx + nearW, nearY); c.stroke();
  c.fillStyle = '#f4f1e6';
  for (let i = 0; i < 7; i++) { const q = i / 7, y = KP.lerp(farY, nearY, q * q);
    const w = KP.lerp(3, 15, q); c.fillRect(cx - w / 2, y, w, KP.lerp(4, 34, q)); }
  for (let i = 0; i < 6; i++) c.fillRect(cx - farW + 4 + i * (farW * 2 - 8) / 5 - 3, farY + 3, 6, 14 + p * 22);
  // approach + edge lights
  for (let i = 0; i <= 8; i++) { const q = i / 8, y = KP.lerp(farY, nearY, q * q);
    const w = KP.lerp(farW, nearW, q * q);
    c.fillStyle = Math.floor(t * 2 + i) % 2 ? '#ffd166' : '#ff9f1c';
    c.beginPath(); c.arc(cx - w - 8, y, 3 + q * 4, 0, 7); c.arc(cx + w + 8, y, 3 + q * 4, 0, 7); c.fill(); }
  c.restore();
  c.fillStyle = 'rgba(10,16,26,0.72)';
  const label = F.dest.name.toUpperCase() + ' · ' + F.dest.runwayM + ' m · HDG ' + KP.pad3(F.dest.heading);
  c.font = '700 17px system-ui'; const tw = c.measureText(label).width;
  c.fillRect(cx - tw / 2 - 12, horizon - 44, tw + 24, 30);
  c.fillStyle = '#ffe3a3'; c.textAlign = 'center'; c.fillText(label, cx, horizon - 23);
  c.textAlign = 'left';
};
""")

add('45-render-mailplane-chase.js', """
// The mailplane in chase view: fabric wings, mail sacks, spinning prop,
// banking and pitching with the model, upside down when the world is.
KP.drawPlane = (c, W, H, F, t) => {
  const bank = F ? F.bank : Math.sin(t * 0.5) * 0.16;
  const pitch = F ? F.pitchVis : Math.sin(t * 0.8) * 0.08;
  const inv = F && F.inverted;
  const x = W / 2 + (F ? F.bank * 46 : 0), y = H * 0.63 - pitch * 34 + Math.sin(t * 2.1) * 3;
  const paint = F ? F.plane.paint : '#e8a33d';
  c.save(); c.translate(x, y); c.rotate(bank * 0.72 + (inv ? Math.PI : 0));
  if (F && F.flipAnim > 0) c.rotate((1 - F.flipAnim) * Math.PI * 0); // flip reads via world swap
  c.scale(1, 1 - Math.abs(pitch) * 0.16);
  // shadow ellipse on the sea far below (above when inverted)
  c.fillStyle = 'rgba(8,18,28,0.3)';
  c.beginPath(); c.ellipse(0, inv ? -168 : 168, 120, 15, 0, 0, 7); c.fill();
  // tail
  c.fillStyle = paint;
  c.beginPath(); c.moveTo(-14, 66); c.lineTo(-92, 104); c.lineTo(-84, 118); c.lineTo(-8, 92); c.closePath(); c.fill();
  c.beginPath(); c.moveTo(14, 66); c.lineTo(92, 104); c.lineTo(84, 118); c.lineTo(8, 92); c.closePath(); c.fill();
  c.fillStyle = '#8c3b2e';
  c.beginPath(); c.moveTo(0, 58); c.lineTo(0, 6); c.lineTo(20, 66); c.lineTo(6, 96); c.closePath(); c.fill();
  // main wings with struts and roundels
  const wing = (s) => { c.fillStyle = paint;
    c.beginPath(); c.moveTo(s * 18, -6); c.lineTo(s * 252, 26); c.lineTo(s * 258, 48);
    c.lineTo(s * 24, 34); c.closePath(); c.fill();
    c.fillStyle = 'rgba(255,244,214,0.92)';
    c.beginPath(); c.moveTo(s * 18, -6); c.lineTo(s * 252, 26); c.lineTo(s * 254, 34);
    c.lineTo(s * 20, 6); c.closePath(); c.fill();
    c.fillStyle = '#274156'; c.beginPath(); c.arc(s * 196, 34, 17, 0, 7); c.fill();
    c.fillStyle = '#ffd166'; c.beginPath(); c.arc(s * 196, 34, 8, 0, 7); c.fill();
    c.strokeStyle = 'rgba(40,34,28,0.75)'; c.lineWidth = 4;
    c.beginPath(); c.moveTo(s * 42, 44); c.lineTo(s * 150, 30); c.stroke(); };
  wing(-1); wing(1);
  // fuselage, cockpit, pilot scarf, mail sacks
  const fg = c.createLinearGradient(0, -58, 0, 104);
  fg.addColorStop(0, '#f6ead2'); fg.addColorStop(0.55, paint); fg.addColorStop(1, '#7a4a22');
  c.fillStyle = fg;
  c.beginPath(); c.moveTo(0, -64); c.quadraticCurveTo(34, -30, 30, 34);
  c.quadraticCurveTo(26, 84, 8, 104); c.lineTo(-8, 104);
  c.quadraticCurveTo(-26, 84, -30, 34); c.quadraticCurveTo(-34, -30, 0, -64); c.fill();
  c.fillStyle = '#1d2c3d'; c.beginPath(); c.ellipse(0, -6, 17, 26, 0, 0, 7); c.fill();
  c.fillStyle = '#f2c79b'; c.beginPath(); c.arc(0, -14, 9, 0, 7); c.fill();
  c.fillStyle = '#5b3a24'; c.beginPath(); c.arc(0, -18, 9.5, Math.PI, 0); c.fill();
  c.strokeStyle = '#c94d4d'; c.lineWidth = 6; c.beginPath();
  c.moveTo(6, -6); c.quadraticCurveTo(30 + Math.sin(t * 9) * 7, 8, 44 + Math.sin(t * 7) * 9, 26); c.stroke();
  c.fillStyle = '#a9805a';
  for (const s of [-1, 1]) { c.beginPath(); c.ellipse(s * 40, 52, 17, 22, s * 0.3, 0, 7); c.fill();
    c.fillStyle = '#7a5a38'; c.fillRect(s * 40 - 12, 40, 24, 5); c.fillStyle = '#a9805a'; }
  c.fillStyle = '#274156'; c.font = '800 15px system-ui'; c.textAlign = 'center';
  c.fillText('POST', 0, 66); c.textAlign = 'left';
  // propeller blur + spinner
  c.fillStyle = 'rgba(230,235,245,0.2)';
  c.beginPath(); c.ellipse(0, -66, 74, 13, 0, 0, 7); c.fill();
  c.strokeStyle = 'rgba(240,245,255,0.55)'; c.lineWidth = 3;
  c.beginPath(); c.ellipse(0, -66, 74, 13, 0, 0, 7); c.stroke();
  c.fillStyle = '#8c3b2e'; c.beginPath(); c.arc(0, -66, 10, 0, 7); c.fill();
  c.restore();
};
""")

add('46-render-cockpit-view.js', """
// Cockpit toggle (C): dashboard silhouette, lit gauges, nose and prop arc.
KP.drawCockpit = (c, W, H, F, t) => {
  if (!F) return;
  c.fillStyle = '#141a24';
  c.beginPath(); c.moveTo(0, H); c.lineTo(0, H * 0.78);
  c.quadraticCurveTo(W * 0.5, H * 0.66, W, H * 0.78); c.lineTo(W, H); c.closePath(); c.fill();
  c.fillStyle = '#8c3b2e';
  c.beginPath(); c.moveTo(W / 2 - 54, H * 0.74); c.quadraticCurveTo(W / 2, H * 0.6, W / 2 + 54, H * 0.74);
  c.lineTo(W / 2 + 70, H * 0.84); c.lineTo(W / 2 - 70, H * 0.84); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(240,245,255,0.4)'; c.lineWidth = 4;
  c.beginPath(); c.ellipse(W / 2, H * 0.63, 150, 26, 0, 0, 7); c.stroke();
  const gauge = (x, y, r, frac, label, col) => {
    c.fillStyle = '#0c1119'; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill();
    c.strokeStyle = '#d9a441'; c.lineWidth = 3; c.stroke();
    const a = Math.PI * 0.75 + KP.clamp(frac, 0, 1) * Math.PI * 1.5;
    c.strokeStyle = col; c.lineWidth = 4; c.beginPath(); c.moveTo(x, y);
    c.lineTo(x + Math.cos(a) * r * 0.78, y + Math.sin(a) * r * 0.78); c.stroke();
    c.fillStyle = '#ffe3a3'; c.font = '700 12px system-ui'; c.textAlign = 'center';
    c.fillText(label, x, y + r * 0.62); c.textAlign = 'left'; };
  gauge(W * 0.3, H * 0.86, 52, F.speed / 110, 'KNOTS', '#ffd166');
  gauge(W * 0.42, H * 0.88, 44, F.alt / 3400, 'ALT ×100', '#7ee0c3');
  gauge(W * 0.58, H * 0.88, 44, F.fuel / F.fuelMax, 'FUEL', '#ff9f6e');
  gauge(W * 0.7, H * 0.86, 52, F.heading / 360, 'HDG ' + KP.pad3(F.heading), '#9fc7ff');
};
""")

add('47-render-scene-compose.js', """
// Compose one frame: sky, terrain, storm, rings/runway, plane or cockpit.
KP.drawScene = (c, W, H, t) => {
  const F = KP.G.F;
  c.save();
  if (F && F.shake > 0) c.translate((Math.random() - 0.5) * F.shake * 14, (Math.random() - 0.5) * F.shake * 10);
  const horizon = KP.drawSky(c, W, H, F, t);
  KP.drawTerrain(c, W, H, F, t, horizon);
  KP.drawClouds(c, W, H, F, t);
  KP.drawStormWall(c, W, H, F, t);
  KP.drawRunway(c, W, H, F, t);
  KP.drawRings(c, W, H, F, t);
  if (KP.G.cockpit && KP.G.screen === 'flight') KP.drawCockpit(c, W, H, F, t);
  else KP.drawPlane(c, W, H, F, t);
  c.restore();
  const v = c.createRadialGradient(W/2, H/2, H*0.42, W/2, H/2, H*0.95);
  v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(4,8,16,0.42)');
  c.fillStyle = v; c.fillRect(0, 0, W, H);
};
""")

# ================= DOM SCREENS =================
add('48-dom-helpers-and-stage.js', """
// DOM helpers; fixed 1280x800 desktop stage scaled to fit (champion layout).
KP.el = (html) => { const d = document.createElement('div'); d.innerHTML = html; return d.firstElementChild; };
KP.esc = (s) => String(s).replace(/[&<>"]/g, (m) => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
KP.fitStage = () => {
  const stage = document.getElementById('stage');
  const s = Math.min(window.innerWidth / 1280, window.innerHeight / 800);
  stage.style.transform = 'translate(-50%,-50%) scale(' + s + ')';
};
window.addEventListener('resize', KP.fitStage);
KP.syncMute = () => { const n = document.getElementById('muteNote');
  if (n) n.textContent = KP.audio.muted ? '🔇 muted (M)' : '🔊 sound on (M)'; };
""")

add('49-counts-strip-always-on.js', """
// Counts strip top and bottom on every screen, measured from the registry.
KP.paintCounts = () => {
  const text = KP.countsStrip();
  for (const id of ['countsTop', 'countsBottom']) {
    const n = document.getElementById(id); if (n) n.textContent = text;
  }
};
""")

add('50-cover-hero-and-hook.js', """
// Cover: hook first, job and place named, launch where the eye lands.
KP.coverHero = () => {
  const next = KP.nextLeg(), sortie = KP.sorties[KP.G.selSortie];
  const leg = KP.buildLeg(KP.G.selSortie, KP.G.selLeg);
  const plan = KP.fuelPlan();
  return '<section class="panel hero">' +
    '<div class="kicker">THE VESPERINE NARROWS · DAWN MAIL LINE</div>' +
    '<h1>KESTREL POST</h1>' +
    '<p class="hook">Every ring flips the world upside down.</p>' +
    '<p class="sub">Fly letters, clinic serum and lamp oil across 12 island fields ' +
    'while three storm fronts close the strips behind you. Hit a ring and sky and sea ' +
    'swap — pitch sense flips with them. Miss one on purpose if you mean to land upright.</p>' +
    '<div class="contract-card"><b>' + KP.esc(leg.contract.name) + '</b>' +
    '<span>Sortie ' + (KP.G.selSortie + 1) + ' · ' + KP.esc(sortie.name) + ' · Leg ' + (KP.G.selLeg + 1) + '/3 · ' +
    KP.esc(leg.from.name) + ' → ' + KP.esc(leg.to.name) + ' · pays ~' +
    Math.round(leg.contract.pay / 3) + ' scrip + rings + grade</span>' +
    '<span class="warnline">' + KP.esc(KP.fronts[sortie.front].name) + ': ' +
    KP.esc(KP.fronts[sortie.front].note) + '</span></div>' +
    KP.planeSelect() + KP.fuelPanel(plan) +
    '<button class="launch" id="launchBtn">✈ LAUNCH LEG ' + (KP.G.selLeg + 1) + ' — 8 FLIP RINGS</button>' +
    '<div class="keys">←→ / A D bank · ↑↓ / W S pitch (flips when inverted) · R/F throttle · ' +
    'drag mouse to steer · C cockpit · P pause · Tab atlas · M mute</div>' +
    '<div class="keys">Next unfinished: Sortie ' + (next.s + 1) + ' leg ' + (next.l + 1) +
    ' · scrip <b>' + KP.save.scrip + '</b> · feats ' + Object.keys(KP.save.feats).length + '/24</div>' +
    '</section>';
};
""")

add('51-plane-select-four-mailplanes.js', """
// Four mailplanes, real stat trade-offs.
KP.planeSelect = () => '<div class="plane-row">' + KP.planes.map((p) =>
  '<button class="plane' + (KP.save.planeId === p.id ? ' sel' : '') + '" data-plane="' + p.id + '">' +
  '<i style="background:' + p.paint + '"></i><b>' + KP.esc(p.name) + '</b>' +
  '<span>' + p.cruise + ' kt · tank ' + p.tank + ' · cargo ×' + p.cargo + '</span>' +
  '<small>' + KP.esc(p.note) + '</small></button>').join('') + '</div>';
""")

add('52-fuel-planner-panel.js', """
// Fuel planner slider with endurance and weight trade-off spelled out.
KP.fuelPanel = (plan) => '<div class="fuel-panel"><label>FUEL PLANNER — ' +
  KP.save.fuelPct + '% · ' + Math.round(plan.load) + '/' + plan.tank +
  ' · ~' + plan.minutes.toFixed(1) + ' min endurance</label>' +
  '<input id="fuelRange" type="range" min="35" max="100" value="' + KP.save.fuelPct + '">' +
  '<span>' + KP.esc(plan.weightNote) + '</span></div>';
""")

add('53-sortie-list-nine-sorties.js', """
// Visible sortie list: 9 sorties, 3 legs each, grades kept, locks honest.
KP.sortieList = () => '<section class="panel sorties"><h2>MAIL LINE — 9 SORTIES · 27 LEGS</h2>' +
  KP.sorties.map((s, si) => {
    const legs = [0, 1, 2].map((l) => {
      const done = KP.save.done[KP.legKey(si, l)], unlocked = KP.legUnlocked(si, l);
      const sel = KP.G.selSortie === si && KP.G.selLeg === l;
      return '<button class="leg' + (sel ? ' sel' : '') + (done ? ' done' : '') + '" ' +
        (unlocked ? '' : 'disabled') + ' data-sortie="' + si + '" data-leg="' + l + '">' +
        (done ? done : unlocked ? '▶' : '🔒') + ' L' + (l + 1) + '</button>';
    }).join('');
    return '<div class="sortie"><div><b>' + (si + 1) + '. ' + KP.esc(s.name) + '</b>' +
      '<span>' + KP.esc(KP.fields.find(f => f.id === s.from).name) + ' → ' +
      KP.esc(KP.fields.find(f => f.id === s.to).name) + ' · front ' + (s.front + 1) + '</span></div>' +
      '<div class="legs">' + legs + '</div></div>';
  }).join('') + '</section>';
""")

add('54-refit-shop-eighteen.js', """
// Refit shop between legs: 6 systems x 3 tiers, scrip priced, effects named.
KP.refitShop = () => '<section class="panel refits"><h2>REFITS — 18 · scrip ' + KP.save.scrip + '</h2>' +
  ['engine','tanks','wings','hull','stormkit','gyro'].map((sys) => {
    const rows = KP.refits.filter(r => r.system === sys).map((r) => {
      const owned = KP.save.owned[r.id];
      const locked = r.tier > 1 && !KP.save.owned[sys + '-' + (r.tier - 1)];
      return '<button class="refit' + (owned ? ' owned' : '') + '" data-refit="' + r.id + '" ' +
        (owned || locked || KP.save.scrip < r.cost ? 'disabled' : '') + '>' +
        '<b>' + KP.esc(r.name) + '</b><span>' + (owned ? 'FITTED' : r.cost + ' scrip') + '</span></button>';
    }).join('');
    const note = KP.refits.find(r => r.system === sys).note;
    return '<div class="refit-sys"><span>' + KP.esc(note) + '</span><div>' + rows + '</div></div>';
  }).join('') + '<button class="ghost" id="atlasBtn">📖 ATLAS — fields, feats, counts (Tab)</button></section>';
""")

add('55-cover-screen-compose.js', """
// Cover screen wiring.
KP.renderCover = () => {
  const app = document.getElementById('app');
  app.innerHTML = '<div class="cover-grid">' + KP.sortieList() + KP.coverHero() + KP.refitShop() + '</div>';
  app.querySelectorAll('[data-sortie]').forEach((b) => b.onclick = () => {
    KP.G.selSortie = +b.dataset.sortie; KP.G.selLeg = +b.dataset.leg; KP.audio.click(); KP.renderCover(); });
  app.querySelectorAll('[data-plane]').forEach((b) => b.onclick = () => {
    KP.save.planeId = b.dataset.plane; KP.persist(); KP.audio.click(); KP.renderCover(); });
  app.querySelectorAll('[data-refit]').forEach((b) => b.onclick = () => {
    if (KP.buyRefit(b.dataset.refit)) KP.renderCover(); });
  const range = document.getElementById('fuelRange');
  range.oninput = () => { KP.save.fuelPct = +range.value; KP.persist(); KP.renderCover();
    const r2 = document.getElementById('fuelRange'); r2.focus(); };
  document.getElementById('launchBtn').onclick = () => {
    KP.audio.ensure(); KP.launch(KP.G.selSortie, KP.G.selLeg); };
  document.getElementById('atlasBtn').onclick = () => KP.toggleCodex(true);
};
""")

add('56-flight-hud-top-strip.js', """
// Flight HUD: altitude, speed, heading always lit, plus fuel/hull/storm.
KP.renderFlight = () => {
  const app = document.getElementById('app');
  app.innerHTML =
    '<div class="hud-top" id="hudTop"></div>' +
    '<div class="hud-left panel-lite" id="hudLeft"></div>' +
    '<div class="hud-right panel-lite" id="hudRight"></div>' +
    '<div class="banner" id="banner"></div>' +
    '<div class="ticker" id="ticker"></div>' +
    '<div class="touch">' +
    '<button data-k="arrowleft">◀</button><button data-k="arrowup">▲</button>' +
    '<button data-k="arrowdown">▼</button><button data-k="arrowright">▶</button>' +
    '<button data-k="r">THR+</button><button data-k="f">THR−</button></div>' +
    '<div id="decisionSlot"></div>';
  app.querySelectorAll('.touch button').forEach((b) => {
    const on = (e) => { e.preventDefault(); KP.keys.add(b.dataset.k); };
    const off = () => KP.keys.delete(b.dataset.k);
    b.addEventListener('pointerdown', on); b.addEventListener('pointerup', off);
    b.addEventListener('pointerleave', off);
  });
  KP.syncHud();
};
""")

add('57-instruments-attitude-compass.js', """
// Lit instruments: attitude ball, compass, vertical speed, throttle.
KP.instrumentsHtml = (F) => {
  const att = 'transform:rotate(' + (-F.bank * 52) + 'deg) translateY(' + (F.pitchVis * 16) + 'px)';
  return '<h3>INSTRUMENTS</h3>' +
    '<div class="attitude"><div class="att-ball" style="' + att + '">' +
    '<div class="att-sky"></div><div class="att-sea"></div></div><div class="att-plane">✈</div></div>' +
    '<div class="inst-row"><span>HDG</span><b>' + KP.pad3(F.heading) + '°</b></div>' +
    '<div class="inst-row"><span>V/S</span><b>' + (F.altVel >= 0 ? '+' : '') + Math.round(F.altVel * 60) + ' ft/m</b></div>' +
    '<div class="inst-row"><span>THR</span><b>' + Math.round(F.throttle * 100) + '%</b></div>' +
    '<div class="bar"><i style="width:' + (F.throttle * 100) + '%"></i></div>' +
    '<div class="inst-row"><span>WORLD</span><b class="' + (F.inverted ? 'inv' : '') + '">' +
    (F.inverted ? 'INVERTED ▼' : 'UPRIGHT ▲') + '</b></div>' +
    '<div class="hint">' + (F.inverted ? 'pitch sense flipped — ↑ now dives' : 'next ring flips the world') + '</div>';
};
""")

add('58-sortie-panel-and-minimap.js', """
// Right panel: leg progress, rings, destination, storm closure, minimap strip.
KP.sortiePanelHtml = (F) => {
  const ringDots = F.leg.rings.map((r, i) =>
    '<i class="' + (r.hit === true ? 'hit' : r.hit === false ? 'miss' : i === F.ringIdx ? 'next' : '') + '">' +
    (i + 1) + '</i>').join('');
  const fields = KP.fields.map((f) =>
    '<i class="' + (f.id === F.dest.id ? 'dest' : f.dist < F.leg.from.dist ? 'closed' : '') +
    '" title="' + KP.esc(f.name) + '"></i>').join('');
  return '<h3>SORTIE ' + (F.s + 1) + ' · LEG ' + (F.l + 1) + '/3</h3>' +
    '<div class="inst-row"><span>' + KP.esc(F.leg.sortie.name) + '</span></div>' +
    '<div class="inst-row"><span>CARGO</span><b>' + KP.esc(F.leg.contract.name) + '</b></div>' +
    '<div class="inst-row"><span>DEST</span><b>' + KP.esc(F.dest.name) + (F.diverted ? ' (divert)' : '') + '</b></div>' +
    '<div class="ring-dots">' + ringDots + '</div>' +
    '<div class="inst-row"><span>STORM CLOSURE</span><b>' + Math.round(F.storm * 100) + '%</b></div>' +
    '<div class="bar storm"><i style="width:' + (F.storm * 100) + '%"></i></div>' +
    '<div class="minimap">' + fields + '</div>' +
    '<div class="hint">12 fields west→east · gold = destination · dark = closed behind you</div>' +
    '<div class="inst-row"><span>TIME</span><b>' + Math.floor(F.time / 60) + ':' +
    String(Math.floor(F.time % 60)).padStart(2, '0') + '</b></div>';
};
""")

add('59-hud-sync-every-frame.js', """
// Sync HUD text each frame from flight state.
KP.syncHud = () => {
  const F = KP.G.F; if (!F || KP.G.screen !== 'flight') return;
  const top = document.getElementById('hudTop'); if (!top) return;
  top.innerHTML =
    '<div class="gauge"><span>ALTITUDE</span><b>' + KP.fmt(F.alt) + ' ft</b></div>' +
    '<div class="gauge"><span>SPEED</span><b>' + Math.round(F.speed) + ' kt</b></div>' +
    '<div class="gauge"><span>HEADING</span><b>' + KP.pad3(F.heading) + '°</b></div>' +
    '<div class="gauge"><span>FUEL</span><b class="' + (F.fuel < 14 ? 'low' : '') + '">' +
      Math.round(F.fuel) + '/' + F.fuelMax + '</b></div>' +
    '<div class="gauge"><span>HULL</span><b class="' + (F.hull < 40 ? 'low' : '') + '">' +
      Math.round(F.hull) + '%</b></div>' +
    '<div class="gauge"><span>' + (F.phase === 'approach' ? 'RUNWAY' : 'NEXT RING') + '</span><b>' +
      (F.phase === 'approach' ? Math.max(0, Math.round(F.approach * 2400)) + ' m'
        : (F.ringIdx + 1) + '/8 · ' + Math.round((1 - F.ringDist) * 900) + ' m') + '</b></div>' +
    (KP.G.paused && !KP.G.shotMode ? '<div class="gauge paused"><span>PAUSED</span><b>P to resume</b></div>' : '');
  document.getElementById('hudLeft').innerHTML = KP.instrumentsHtml(F);
  document.getElementById('hudRight').innerHTML = KP.sortiePanelHtml(F);
  const banner = document.getElementById('banner');
  banner.textContent = F.bannerT > 0 ? F.banner : '';
  banner.className = 'banner' + (F.bannerT > 0 ? ' show' : '');
  document.getElementById('ticker').textContent =
    'RECORDER · ' + (F.recorder[F.recorder.length - 1] || '');
};
""")

add('60-divert-decision-overlay.js', """
// Divert-or-push decision card, flight paused behind it.
KP.renderDecision = () => {
  const F = KP.G.F, slot = document.getElementById('decisionSlot');
  if (!slot) { KP.renderScreen(); return; }
  slot.innerHTML = '<div class="decision panel"><h2>⚠ ' +
    KP.esc(KP.fronts[F.leg.sortie.front].name.toUpperCase()) + ' CLOSING ' +
    KP.esc(F.dest.name.toUpperCase()) + '</h2>' +
    '<p>The front will shut ' + KP.esc(F.dest.name) + ' within the hour. ' +
    KP.esc(F.leg.altField.name) + ' is still open to the east.</p>' +
    '<div class="decision-row">' +
    '<button id="divertBtn"><b>1 · DIVERT</b><span>' + KP.esc(F.leg.altField.name) +
    ' · pay −32% · storm falls behind · hull safe</span></button>' +
    '<button id="pushBtn" class="push"><b>2 · PUSH ON</b><span>' + KP.esc(F.dest.name) +
    ' · pay +45% · front closes 1.7× faster · battering past 72%</span></button>' +
    '</div><div class="hint">Fuel ' + Math.round(F.fuel) + ' · hull ' + Math.round(F.hull) +
    '% · rings ' + F.hits + ' hit / ' + F.misses + ' missed</div></div>';
  document.getElementById('divertBtn').onclick = KP.chooseDivert;
  document.getElementById('pushBtn').onclick = KP.choosePush;
};
""")

add('61-debrief-flight-recorder.js', """
// Debrief: grade, pay, feats and the full flight-recorder transcript.
KP.renderDebrief = () => {
  const F = KP.G.F, R = KP.G.result, app = document.getElementById('app');
  const featNames = R.feats.map((id) => KP.feats.find(f => f.id === id).name);
  const next = KP.nextLeg();
  app.innerHTML = '<div class="debrief panel">' +
    '<div class="kicker">FLIGHT RECORDER DEBRIEF</div>' +
    '<div class="grade-row"><div class="grade">' + F.grade.grade + '</div><div>' +
    '<h2>' + KP.esc(R.note) + '</h2>' +
    '<p>Sortie ' + (F.s + 1) + ' leg ' + (F.l + 1) + ' · rings ' + F.hits + '/8 · flips ' + F.flips +
    ' · fuel left ' + Math.round(F.fuel) + ' · hull ' + Math.round(F.hull) + '% · time ' +
    Math.floor(F.time / 60) + ':' + String(Math.floor(F.time % 60)).padStart(2, '0') + '</p>' +
    '<p>Landing score ' + F.grade.score + ' · sink ' + F.grade.sink + ' ft/min · ' +
    F.grade.centreM + ' m off centreline' + (F.inverted ? ' · landed INVERTED' : '') + '</p>' +
    '<p class="pay">+' + R.pay + ' scrip (balance ' + KP.save.scrip + ')' +
    (featNames.length ? ' · feats: ' + KP.esc(featNames.join(', ')) : '') + '</p></div></div>' +
    '<ol class="recorder">' + F.recorder.map((r) => '<li>' + KP.esc(r) + '</li>').join('') + '</ol>' +
    '<div class="decision-row">' +
    '<button id="nextBtn"><b>NEXT LEG</b><span>Sortie ' + (next.s + 1) + ' leg ' + (next.l + 1) + '</span></button>' +
    '<button id="reflyBtn"><b>REFLY THIS LEG</b><span>chase a better grade</span></button>' +
    '<button id="coverBtn"><b>MAIL LINE</b><span>refits, fuel planner, sorties</span></button></div></div>';
  document.getElementById('nextBtn').onclick = () => { KP.G.selSortie = next.s; KP.G.selLeg = next.l; KP.launch(next.s, next.l); };
  document.getElementById('reflyBtn').onclick = () => KP.launch(F.s, F.l);
  document.getElementById('coverBtn').onclick = () => { KP.G.screen = 'cover'; KP.G.F = null; KP.renderScreen(); };
};
""")

add('62-atlas-codex-counts.js', """
// Atlas: the numbers page — counts, fields, feats, hazards, all from registry.
KP.toggleCodex = (force) => {
  if (KP.G.screen === 'codex' && !force) { KP.G.screen = KP.G.prevScreen || 'cover'; }
  else { KP.G.prevScreen = KP.G.screen === 'codex' ? KP.G.prevScreen : KP.G.screen; KP.G.screen = 'codex'; }
  KP.renderScreen();
};
KP.renderCodex = () => {
  const c = KP.counts, app = document.getElementById('app');
  const big = [[c.sorties,'SORTIES'],[c.legs,'LEGS'],[c.rings,'FLIP RINGS'],[c.fields,'FIELDS'],
    [c.contracts,'CONTRACTS'],[c.refits,'REFITS'],[c.fronts,'STORM FRONTS'],[c.feats,'FEATS']];
  app.innerHTML = '<div class="codex panel"><h2>ATLAS OF THE VESPERINE NARROWS</h2>' +
    '<p class="hook small">Every ring flips the world upside down.</p>' +
    '<div class="big-counts">' + big.map(([n, l]) =>
      '<div><b>' + n + '</b><span>' + l + '</span></div>').join('') + '</div>' +
    '<div class="codex-cols"><div><h3>12 FIELDS</h3>' + KP.fields.map((f) =>
      '<div class="inst-row"><span>' + KP.esc(f.name) + '</span><b>' + f.runwayM + ' m · ' +
      KP.pad3(f.heading) + '°</b></div>').join('') + '</div>' +
    '<div><h3>24 FEATS (' + Object.keys(KP.save.feats).length + ' earned)</h3>' + KP.feats.map((f) =>
      '<div class="inst-row"><span>' + (KP.save.feats[f.id] ? '★ ' : '☆ ') + KP.esc(f.name) +
      '</span><b>' + KP.esc(f.note) + '</b></div>').join('') + '</div>' +
    '<div><h3>8 STORM HAZARDS</h3>' + KP.hazards.map((h) =>
      '<div class="inst-row"><span>' + KP.esc(h.name) + '</span><b>' + KP.esc(h.note) + '</b></div>').join('') +
    '<h3>3 FRONTS</h3>' + KP.fronts.map((f) =>
      '<div class="inst-row"><span>' + KP.esc(f.name) + '</span><b>' + KP.esc(f.note) + '</b></div>').join('') +
    '</div></div><button class="launch" id="codexBack">BACK (Tab)</button></div>';
  document.getElementById('codexBack').onclick = () => KP.toggleCodex();
};
""")

add('63-screen-router.js', """
// Screen router.
KP.renderScreen = () => {
  KP.paintCounts();
  if (KP.G.screen === 'cover') KP.renderCover();
  else if (KP.G.screen === 'flight') KP.renderFlight();
  else if (KP.G.screen === 'debrief') KP.renderDebrief();
  else if (KP.G.screen === 'codex') KP.renderCodex();
};
""")

add('64-mouse-drag-steering.js', """
// Mouse drag steers: horizontal banks, vertical pitches.
(() => {
  let drag = null;
  window.addEventListener('pointerdown', (e) => {
    if (KP.G.screen !== 'flight' || e.target.closest('button,input,.panel')) return;
    drag = { x: e.clientX, y: e.clientY }; KP.audio.ensure();
  });
  window.addEventListener('pointermove', (e) => {
    if (!drag) return;
    KP.mouseSteer = { x: KP.clamp((e.clientX - drag.x) / 130, -1, 1),
      y: KP.clamp((drag.y - e.clientY) / 130, -1, 1) };
  });
  window.addEventListener('pointerup', () => { drag = null; KP.mouseSteer = null; });
})();
""")

add('65-shot-director-staged-scenes.js', """
// Shot director: deterministic staged scenes for screenshots.
// ?shot=cover|flight|storm|debrief|codex
KP.applyShot = () => { KP.G.shotMode = true;
  const shot = new URLSearchParams(location.search).get('shot');
  if (!shot) return false;
  KP.save.scrip = Math.max(KP.save.scrip, 260);
  if (shot === 'cover') { KP.G.screen = 'cover'; }
  if (shot === 'codex') { KP.G.screen = 'codex'; KP.G.prevScreen = 'cover'; }
  if (shot === 'flight' || shot === 'storm' || shot === 'debrief') {
    KP.launch(4, 1);
    const F = KP.G.F;
    F.hits = 3; F.flips = 3; F.inverted = true; F.ringIdx = 3; F.ringDist = 0.55;
    F.leg.rings[0].hit = true; F.leg.rings[1].hit = true; F.leg.rings[2].hit = true;
    F.x = F.leg.rings[3].x - 0.12; F.alt = F.leg.rings[3].alt + 90;
    F.bank = 0.42; F.speed = 71; F.fuel = 46; F.hull = 86; F.time = 154;
    F.storm = shot === 'storm' ? 0.78 : 0.46;
    KP.banner('RING 3 — WORLD INVERTED · pitch sense flipped', 99);
    KP.record('Ring 3 hit — inverted'); KP.record('Icing struck (storm kit blunted it)');
    if (shot === 'storm') { F.decisionDone = true; KP.G.decision = true; }
    if (shot === 'debrief') {
      F.inverted = false; F.hits = 7; F.misses = 1; F.flips = 7; F.fuel = 19; F.hull = 91;
      F.grade = { score: 92, grade: 'S', centreM: 3, sink: 118 };
      F.landed = true; F.phase = 'landed';
      KP.record('Touchdown Halcyon Reach — grade S (92), sink 118 ft/min, 3 m off centre, 58 kt');
      KP.G.result = { delivered: true, note: 'Delivered to Halcyon Reach.', pay: 87, feats: ['greased'] };
      KP.G.screen = 'debrief';
    }
    KP.G.paused = shot !== 'debrief';
  }
  KP.renderScreen();
  if (shot === 'storm') KP.renderDecision();
  return true;
};
""")

add('66-boot-and-render-loop.js', """
// Boot: counts, stage fit, shot or cover, fixed-step loop.
KP.boot = () => {
  KP.paintCounts(); KP.fitStage(); KP.syncMute();
  const next = KP.nextLeg(); KP.G.selSortie = next.s; KP.G.selLeg = next.l;
  if (!KP.applyShot()) KP.renderScreen();
  const canvas = document.getElementById('scene');
  const ctx = canvas.getContext('2d');
  let last = performance.now();
  const frame = (now) => {
    const dt = Math.min(0.05, (now - last) / 1000); last = now;
    KP.G.time += dt;
    if (KP.G.screen === 'flight') { KP.stepFlight(dt); KP.syncHud(); }
    KP.drawScene(ctx, canvas.width, canvas.height, KP.G.time);
    requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
};
window.addEventListener('DOMContentLoaded', KP.boot);
""")

# ================= EXTENSION SYSTEMS (67-84) =================
add('67-weather-radio-forecast.js', """
// Weather radio: next hazard window and closure ETA, appended to sortie panel.
KP.forecast = (F) => {
  const front = KP.fronts[F.leg.sortie.front];
  const eta = Math.max(0, Math.round((1 - F.storm) / (0.0062 * front.power * (F.pushed ? 1.7 : 1))));
  return '<div class="inst-row"><span>RADIO</span><b>' + KP.esc(front.name) + ' · field shuts ~' +
    eta + 's</b></div><div class="hint">hazard window ' +
    (F.hazardWarn > 0 ? 'NOW — ' + F.hazard.name : 'in ~' + Math.max(0, Math.round(F.hazardT)) + 's') + '</div>';
};
const _sortiePanel = KP.sortiePanelHtml;
KP.sortiePanelHtml = (F) => _sortiePanel(F) + KP.forecast(F);
""")

add('68-approach-checklist.js', """
// Approach checklist ticks itself off: centre, speed band, sink, orientation.
KP.checklist = (F) => {
  if (F.phase !== 'approach') return '';
  const item = (ok, label) => '<div class="inst-row"><span>' + (ok ? '☑' : '☐') + ' ' + label + '</span></div>';
  return '<h3>APPROACH CHECKLIST</h3>' +
    item(Math.abs(F.x) < 0.22, 'centred on runway') +
    item(F.speed >= 48 && F.speed <= 68, 'speed 48–68 kt') +
    item(F.altVel > -8, 'sink under 480 ft/min') +
    item(!F.inverted, 'world upright') +
    item(F.alt < 900, 'descending through 900 ft');
};
const _inst = KP.instrumentsHtml;
KP.instrumentsHtml = (F) => _inst(F) + KP.checklist(F);
""")

add('69-stall-and-overspeed-warnings.js', """
// Envelope warnings ride the banner when nothing louder is speaking.
const _sync = KP.syncHud;
KP.syncHud = () => { _sync();
  const F = KP.G.F; if (!F || KP.G.screen !== 'flight') return;
  const b = document.getElementById('banner'); if (!b || F.bannerT > 0) return;
  const msg = F.speed < 46 ? '⚠ STALL — nose down, throttle up (R)'
    : F.speed > 98 ? '⚠ OVERSPEED — throttle back (F)'
    : F.alt < 320 && F.phase === 'rings' ? '⚠ LOW — climb before the sea decides'
    : F.fuel < 10 && F.fuel > 0 ? '⚠ FUEL LOW — plan the glide' : '';
  if (msg) { b.textContent = msg; b.className = 'banner show warn'; }
};
""")

add('70-compass-tape-canvas.js', """
// Compass tape across the top of the flight view.
const _scene70 = KP.drawScene;
KP.drawScene = (c, W, H, t) => { _scene70(c, W, H, t);
  const F = KP.G.F; if (!F || KP.G.screen !== 'flight') return;
  c.fillStyle = 'rgba(8,14,24,0.66)'; c.fillRect(W/2 - 230, 132, 460, 28);
  c.font = '700 14px system-ui'; c.textAlign = 'center';
  for (let d = -60; d <= 60; d += 15) {
    const hdg = ((F.heading + d) % 360 + 360) % 360;
    const label = hdg === 0 ? 'N' : hdg === 90 ? 'E' : hdg === 180 ? 'S' : hdg === 270 ? 'W' : KP.pad3(hdg);
    c.fillStyle = d === 0 ? '#ffd166' : 'rgba(235,240,250,0.8)';
    c.fillText(label, W/2 + d * 3.6, 151);
  }
  c.fillStyle = '#ffd166'; c.beginPath();
  c.moveTo(W/2 - 7, 163); c.lineTo(W/2 + 7, 163); c.lineTo(W/2, 173); c.fill();
  c.textAlign = 'left';
};
""")

add('71-ring-alignment-reticle.js', """
// Reticle: where the plane is pointed vs where the ring wants it.
const _scene71 = KP.drawScene;
KP.drawScene = (c, W, H, t) => { _scene71(c, W, H, t);
  const F = KP.G.F; if (!F || KP.G.screen !== 'flight' || F.phase !== 'rings') return;
  const ring = F.leg.rings[F.ringIdx]; if (!ring) return;
  const dx = ring.x - F.x, dalt = ring.alt - F.alt;
  const aligned = Math.abs(dx) < 0.36 && Math.abs(dalt) < 360;
  c.strokeStyle = aligned ? '#7ee0a3' : 'rgba(255,209,102,0.9)'; c.lineWidth = 2.5;
  c.beginPath(); c.arc(W/2, H * 0.46, 26, 0, 7); c.stroke();
  c.beginPath(); c.moveTo(W/2 - 40, H * 0.46); c.lineTo(W/2 - 14, H * 0.46);
  c.moveTo(W/2 + 14, H * 0.46); c.lineTo(W/2 + 40, H * 0.46); c.stroke();
  c.fillStyle = aligned ? '#7ee0a3' : '#ffd166'; c.font = '700 14px system-ui'; c.textAlign = 'center';
  c.fillText(aligned ? 'ON THE RING LINE' :
    (dx > 0.1 ? 'ring right →' : dx < -0.1 ? '← ring left' : '') +
    (dalt > 180 ? ' · climb' : dalt < -180 ? ' · descend' : ''), W/2, H * 0.46 + 52);
  c.textAlign = 'left';
};
""")

add('72-damage-smoke-trail.js', """
// Hull damage shows: smoke trail thickens as the hull fails.
const _scene72 = KP.drawScene;
KP.drawScene = (c, W, H, t) => { _scene72(c, W, H, t);
  const F = KP.G.F; if (!F || F.hull > 58 || KP.G.screen !== 'flight') return;
  for (let i = 0; i < 14; i++) {
    const p = (t * 0.9 + i / 14) % 1;
    c.fillStyle = 'rgba(40,40,46,' + (0.42 * (1 - p)) + ')';
    c.beginPath(); c.arc(W/2 - p * 190 + Math.sin(t * 3 + i) * 9,
      H * 0.6 + p * 66 * (F.inverted ? -1 : 1), 7 + p * 30, 0, 7); c.fill();
  }
};
""")

add('73-field-approach-notes.js', """
// Approach notes per field, shown in the atlas.
KP.fieldNotes = {
  tallowick: 'harbour lights on your left, wax sheds below',
  brinemere: 'salt glare at dawn — trust the heading',
  gullspire: 'cliff rotor on short final, keep speed on',
  osprey: 'sand strip, fleet masts at the threshold',
  vesper: 'town chimneys, fuel depot to starboard',
  halcyon: 'orchard rows, calmest air in the Narrows',
  cinder: 'ash haze, observatory dome marks the field',
  marrow: 'bay crosswind off the whale-oil works',
  saffron: 'spice barges, shoal water both sides',
  tarnhelm: 'thin air — everything happens faster',
  widow: 'rock strip under the last lamp',
  northgate: 'end of the line, turn for home tomorrow',
};
const _codex73 = KP.renderCodex;
KP.renderCodex = () => { _codex73();
  const cols = document.querySelector('.codex-cols');
  if (cols) cols.insertAdjacentHTML('beforeend',
    '<div><h3>APPROACH NOTES</h3>' + KP.fields.map((f) =>
      '<div class="inst-row"><span>' + KP.esc(f.name) + '</span><b>' +
      KP.esc(KP.fieldNotes[f.id]) + '</b></div>').join('') + '</div>');
};
""")

add('74-sortie-briefings.js', """
// One-line briefing per sortie, shown on the cover contract card.
KP.briefings = [
  'First light, first front far west. Learn the flip where it is gentle.',
  'Serum for the Gullspire clinic. The cliff rotor is awake.',
  'Lamp oil for the lighthouse relief. Land before the lamp does.',
  'Market day: every sack full, every chimney smoking.',
  'Serum into the orchard valley while the second front builds.',
  'Observatory post through ash haze. Watch the downdrafts.',
  'Winter stores for Marrow Bay. The Long Front is coming.',
  'Sanatorium climb: thin air, thick cloud, no shortcuts.',
  'Last lamp to Northgate. Bring the mail home through the dark.',
];
const _cover74 = KP.renderCover;
KP.renderCover = () => { _cover74();
  const card = document.querySelector('.contract-card');
  if (card) card.insertAdjacentHTML('beforeend',
    '<span class="briefing">“' + KP.esc(KP.briefings[KP.G.selSortie]) + '”</span>');
};
""")

add('75-contract-ledger-totals.js', """
// Ledger totals: campaign progress in one line for cover and debrief.
KP.ledgerLine = () => {
  const done = Object.keys(KP.save.done).length;
  const grades = Object.values(KP.save.done).join(' ');
  return 'Campaign: ' + done + '/27 legs delivered · grades ' + (grades || '—') +
    ' · feats ' + Object.keys(KP.save.feats).length + '/24 · scrip ' + KP.save.scrip;
};
const _cover75 = KP.renderCover;
KP.renderCover = () => { _cover75();
  const hero = document.querySelector('.hero');
  if (hero) hero.insertAdjacentHTML('beforeend',
    '<div class="keys ledger">' + KP.esc(KP.ledgerLine()) + '</div>');
};
""")

add('76-grade-explainer.js', """
// What the grade was made of, spelled out at debrief.
const _debrief76 = KP.renderDebrief;
KP.renderDebrief = () => { _debrief76();
  const F = KP.G.F, box = document.querySelector('.debrief .grade-row');
  if (box) box.insertAdjacentHTML('afterend',
    '<p class="hint">Grade = centreline, sink, speed band, orientation and hull. ' +
    'S needs 88+: centred, gentle, 48–68 kt, upright. ' +
    (F.inverted ? 'Landing inverted cost 26 points and 6 hull — skip a ring next time to stay upright.'
      : 'You landed upright.') + '</p>');
};
""")

add('77-pause-overlay.js', """
// Pause overlay so P is discoverable, not just a frozen frame.
const _sync77 = KP.syncHud;
KP.syncHud = () => { _sync77();
  let n = document.getElementById('pauseOverlay');
  if (KP.G.paused && KP.G.screen === 'flight' && !KP.G.decision && !KP.G.shotMode) {
    if (!n) { n = KP.el('<div id="pauseOverlay" class="pause-overlay panel">' +
      '<h2>PAUSED</h2><p>←→ bank · ↑↓ pitch · R/F throttle · C cockpit · Tab atlas</p>' +
      '<p>Every ring flips the world. Pitch sense flips with it.</p>' +
      '<button class="launch" id="resumeBtn">RESUME (P)</button></div>');
      document.getElementById('app').appendChild(n);
      document.getElementById('resumeBtn').onclick = () => { KP.G.paused = false; };
    }
  } else if (n) n.remove();
};
""")

add('78-help-overlay-h-key.js', """
// H opens the how-to-fly card from anywhere.
KP.showHelp = () => {
  if (document.getElementById('helpOverlay')) { document.getElementById('helpOverlay').remove(); return; }
  const n = KP.el('<div id="helpOverlay" class="pause-overlay panel"><h2>HOW TO FLY THE MAIL</h2>' +
    '<p><b>Bank</b> ←→ to slide toward the ring, <b>pitch</b> ↑↓ to match its altitude, ' +
    '<b>R/F</b> throttle. The reticle turns green on the ring line.</p>' +
    '<p>Through a ring, the world inverts: sea overhead, pitch sense flipped. ' +
    'Through the next, it rights. Miss a ring and nothing flips — sometimes that is the plan.</p>' +
    '<p>After ring 4 the front forces a call: divert safe or push for bonus. ' +
    'After ring 8, land: centred, 48–68 kt, gentle sink, upright for an S.</p>' +
    '<button class="launch" id="helpClose">CLOSE (H)</button></div>');
  document.getElementById('app').appendChild(n);
  document.getElementById('helpClose').onclick = KP.showHelp;
};
window.addEventListener('keydown', (e) => { if (e.key.toLowerCase() === 'h') KP.showHelp(); });
""")

add('79-save-reset-in-atlas.js', """
// Reset the campaign from the atlas (two clicks, no accidents).
const _codex79 = KP.renderCodex;
KP.renderCodex = () => { _codex79();
  const back = document.getElementById('codexBack');
  if (!back) return;
  const btn = KP.el('<button class="ghost danger">RESET CAMPAIGN</button>');
  back.after(btn);
  btn.onclick = () => {
    if (btn.dataset.armed) {
      localStorage.removeItem('kestrel-post'); location.reload();
    } else { btn.dataset.armed = '1'; btn.textContent = 'CLICK AGAIN TO ERASE EVERYTHING'; }
  };
};
""")

add('80-aria-live-banner.js', """
// Banner text mirrored to an aria-live region for screen readers.
const _sync80 = KP.syncHud;
KP.syncHud = () => { _sync80();
  const live = document.getElementById('ariaLive'), F = KP.G.F;
  if (live && F && F.bannerT > 0 && live.textContent !== F.banner) live.textContent = F.banner;
};
""")

add('81-adaptive-shake-and-motion.js', """
// Respect reduced-motion: shake and flip drama calm down.
if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const _dmg = KP.damage;
  KP.damage = (F, amount, why) => { _dmg(F, amount, why); F.shake = Math.min(F.shake, 0.12); };
}
""")

add('82-throttle-detents.js', """
// Throttle detents: cruise and approach notches click as you pass them.
let _lastDetent = -1;
const _phys82 = KP.stepPhysics;
KP.stepPhysics = (F, dt) => { _phys82(F, dt);
  const detent = F.throttle < 0.3 ? 0 : F.throttle < 0.72 ? 1 : 2;
  if (detent !== _lastDetent) { _lastDetent = detent; KP.audio.tone(520 + detent * 90, 0.05, 'triangle', 0.02); }
};
""")

add('83-recorder-export.js', """
// Copy the flight recorder from debrief — the dossier in miniature.
const _debrief83 = KP.renderDebrief;
KP.renderDebrief = () => { _debrief83();
  const row = document.querySelector('.debrief .decision-row');
  if (!row) return;
  const btn = KP.el('<button><b>COPY RECORDER</b><span>full leg transcript</span></button>');
  row.appendChild(btn);
  btn.onclick = () => {
    const text = 'KESTREL POST recorder\\n' + KP.G.F.recorder.join('\\n');
    if (navigator.clipboard) navigator.clipboard.writeText(text);
    btn.querySelector('span').textContent = 'copied';
  };
};
""")

add('84-version-and-credits.js', """
// Version stamp in the footer; original names, art and code.
KP.version = 'KESTREL POST v1.0 — original game, synthesised sound, no external assets.';
window.addEventListener('DOMContentLoaded', () => {
  const f = document.querySelector('.game-footer');
  if (f) f.textContent += ' ' + KP.version;
});
""")

# ================= WRITE OUT =================
for name, code in FILES.items():
    with open(os.path.join(ROOT, name), 'w') as fh:
        fh.write(code)
print(f'{len(FILES)} modules written to {ROOT}')
assert len(FILES) >= 84, len(FILES)
