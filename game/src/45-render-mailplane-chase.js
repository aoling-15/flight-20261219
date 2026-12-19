// The mailplane in chase view: fabric wings, mail sacks, spinning prop,
// banking and pitching with the model, upside down when the world is.
KP.drawPlane = (c, W, H, F, t) => {
  const bank = F ? F.bank : Math.sin(t * 0.5) * 0.16;
  const pitch = F ? F.pitchVis : Math.sin(t * 0.8) * 0.08;
  const inv = F && F.inverted;
  const x = W / 2 + (F ? F.bank * 46 : 0), y = H * 0.63 - pitch * 34 + Math.sin(t * 2.1) * 3;
  const paint = F ? F.plane.paint : '#e8a33d';
  c.save(); c.translate(x, y); c.rotate(bank * 0.72 + (inv ? Math.PI : 0));
  if (F && F.flipAnim > 0) c.rotate((1 - F.flipAnim) * Math.PI * 0); // flip reads via world swap
  c.scale(1, 1 - Math.abs(pitch) * 0.16);
  // shadow ellipse on the sea far below (above when inverted)
  c.fillStyle = 'rgba(8,18,28,0.3)';
  c.beginPath(); c.ellipse(0, inv ? -168 : 168, 120, 15, 0, 0, 7); c.fill();
  // tail
  c.fillStyle = paint;
  c.beginPath(); c.moveTo(-14, 66); c.lineTo(-92, 104); c.lineTo(-84, 118); c.lineTo(-8, 92); c.closePath(); c.fill();
  c.beginPath(); c.moveTo(14, 66); c.lineTo(92, 104); c.lineTo(84, 118); c.lineTo(8, 92); c.closePath(); c.fill();
  c.fillStyle = '#8c3b2e';
  c.beginPath(); c.moveTo(0, 58); c.lineTo(0, 6); c.lineTo(20, 66); c.lineTo(6, 96); c.closePath(); c.fill();
  // main wings with struts and roundels
  const wing = (s) => { c.fillStyle = paint;
    c.beginPath(); c.moveTo(s * 18, -6); c.lineTo(s * 252, 26); c.lineTo(s * 258, 48);
    c.lineTo(s * 24, 34); c.closePath(); c.fill();
    c.fillStyle = 'rgba(255,244,214,0.92)';
    c.beginPath(); c.moveTo(s * 18, -6); c.lineTo(s * 252, 26); c.lineTo(s * 254, 34);
    c.lineTo(s * 20, 6); c.closePath(); c.fill();
    c.fillStyle = '#274156'; c.beginPath(); c.arc(s * 196, 34, 17, 0, 7); c.fill();
    c.fillStyle = '#ffd166'; c.beginPath(); c.arc(s * 196, 34, 8, 0, 7); c.fill();
    c.strokeStyle = 'rgba(40,34,28,0.75)'; c.lineWidth = 4;
    c.beginPath(); c.moveTo(s * 42, 44); c.lineTo(s * 150, 30); c.stroke(); };
  wing(-1); wing(1);
  // fuselage, cockpit, pilot scarf, mail sacks
  const fg = c.createLinearGradient(0, -58, 0, 104);
  fg.addColorStop(0, '#f6ead2'); fg.addColorStop(0.55, paint); fg.addColorStop(1, '#7a4a22');
  c.fillStyle = fg;
  c.beginPath(); c.moveTo(0, -64); c.quadraticCurveTo(34, -30, 30, 34);
  c.quadraticCurveTo(26, 84, 8, 104); c.lineTo(-8, 104);
  c.quadraticCurveTo(-26, 84, -30, 34); c.quadraticCurveTo(-34, -30, 0, -64); c.fill();
  c.fillStyle = '#1d2c3d'; c.beginPath(); c.ellipse(0, -6, 17, 26, 0, 0, 7); c.fill();
  c.fillStyle = '#f2c79b'; c.beginPath(); c.arc(0, -14, 9, 0, 7); c.fill();
  c.fillStyle = '#5b3a24'; c.beginPath(); c.arc(0, -18, 9.5, Math.PI, 0); c.fill();
  c.strokeStyle = '#c94d4d'; c.lineWidth = 6; c.beginPath();
  c.moveTo(6, -6); c.quadraticCurveTo(30 + Math.sin(t * 9) * 7, 8, 44 + Math.sin(t * 7) * 9, 26); c.stroke();
  c.fillStyle = '#a9805a';
  for (const s of [-1, 1]) { c.beginPath(); c.ellipse(s * 40, 52, 17, 22, s * 0.3, 0, 7); c.fill();
    c.fillStyle = '#7a5a38'; c.fillRect(s * 40 - 12, 40, 24, 5); c.fillStyle = '#a9805a'; }
  c.fillStyle = '#274156'; c.font = '800 15px system-ui'; c.textAlign = 'center';
  c.fillText('POST', 0, 66); c.textAlign = 'left';
  // propeller blur + spinner
  c.fillStyle = 'rgba(230,235,245,0.2)';
  c.beginPath(); c.ellipse(0, -66, 74, 13, 0, 0, 7); c.fill();
  c.strokeStyle = 'rgba(240,245,255,0.55)'; c.lineWidth = 3;
  c.beginPath(); c.ellipse(0, -66, 74, 13, 0, 0, 7); c.stroke();
  c.fillStyle = '#8c3b2e'; c.beginPath(); c.arc(0, -66, 10, 0, 7); c.fill();
  c.restore();
};
