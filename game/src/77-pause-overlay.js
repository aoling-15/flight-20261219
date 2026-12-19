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
