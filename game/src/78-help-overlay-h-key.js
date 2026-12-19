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
