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
