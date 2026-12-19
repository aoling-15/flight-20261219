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
