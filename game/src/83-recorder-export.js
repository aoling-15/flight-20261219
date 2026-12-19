// Copy the flight recorder from debrief — the dossier in miniature.
const _debrief83 = KP.renderDebrief;
KP.renderDebrief = () => { _debrief83();
  const row = document.querySelector('.debrief .decision-row');
  if (!row) return;
  const btn = KP.el('<button><b>COPY RECORDER</b><span>full leg transcript</span></button>');
  row.appendChild(btn);
  btn.onclick = () => {
    const text = 'KESTREL POST recorder\n' + KP.G.F.recorder.join('\n');
    if (navigator.clipboard) navigator.clipboard.writeText(text);
    btn.querySelector('span').textContent = 'copied';
  };
};
