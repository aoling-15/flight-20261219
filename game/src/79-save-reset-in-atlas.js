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
