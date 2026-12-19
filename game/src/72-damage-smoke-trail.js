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
