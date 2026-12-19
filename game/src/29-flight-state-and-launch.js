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
