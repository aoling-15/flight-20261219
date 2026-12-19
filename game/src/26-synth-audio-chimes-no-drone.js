// Synthesised chimes and thuds only — no continuous engine drone.
KP.audio = { ctx: null, muted: false,
  ensure() { if (!this.ctx) { try { this.ctx = new (window.AudioContext || window.webkitAudioContext)(); } catch {} }
    if (this.ctx && this.ctx.state === 'suspended') this.ctx.resume(); },
  tone(freq, dur, type, gain, slide) { if (this.muted || !this.ctx) return;
    const t = this.ctx.currentTime, o = this.ctx.createOscillator(), g = this.ctx.createGain();
    o.type = type || 'sine'; o.frequency.setValueAtTime(freq, t);
    if (slide) o.frequency.exponentialRampToValueAtTime(slide, t + dur);
    g.gain.setValueAtTime(gain || 0.08, t); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g).connect(this.ctx.destination); o.start(t); o.stop(t + dur); },
  ring(flip) { this.tone(flip ? 880 : 660, 0.35, 'sine', 0.09, flip ? 440 : 990);
    this.tone(flip ? 440 : 990, 0.3, 'triangle', 0.05); },
  miss() { this.tone(196, 0.25, 'triangle', 0.06, 147); },
  warn() { this.tone(1175, 0.14, 'square', 0.035); setTimeout(() => this.tone(1175, 0.14, 'square', 0.035), 180); },
  thud(good) { this.tone(good ? 98 : 65, 0.4, 'sine', 0.14, 45); if (good) this.tone(523, 0.5, 'sine', 0.06); },
  click() { this.tone(740, 0.07, 'triangle', 0.04); },
};
