// Version stamp in the footer; original names, art and code.
KP.version = 'KESTREL POST v1.0 — original game, synthesised sound, no external assets.';
window.addEventListener('DOMContentLoaded', () => {
  const f = document.querySelector('.game-footer');
  if (f) f.textContent += ' ' + KP.version;
});
