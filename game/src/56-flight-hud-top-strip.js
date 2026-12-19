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
