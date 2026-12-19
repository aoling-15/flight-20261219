// Deterministic rng so shot-director scenes and leg layouts repeat exactly.
KP.rng = (seed) => { let s = seed >>> 0 || 1; return () => {
  s ^= s << 13; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; };
KP.clamp = (v, a, b) => Math.max(a, Math.min(b, v));
KP.lerp = (a, b, t) => a + (b - a) * t;
KP.fmt = (n) => Math.round(n).toLocaleString('en-US');
KP.pad3 = (n) => String(Math.round(((n % 360) + 360) % 360)).padStart(3, '0');
