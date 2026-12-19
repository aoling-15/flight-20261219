// Refit shop between legs: 6 systems x 3 tiers, scrip priced, effects named.
KP.refitShop = () => '<section class="panel refits"><h2>REFITS — 18 · scrip ' + KP.save.scrip + '</h2>' +
  ['engine','tanks','wings','hull','stormkit','gyro'].map((sys) => {
    const rows = KP.refits.filter(r => r.system === sys).map((r) => {
      const owned = KP.save.owned[r.id];
      const locked = r.tier > 1 && !KP.save.owned[sys + '-' + (r.tier - 1)];
      return '<button class="refit' + (owned ? ' owned' : '') + '" data-refit="' + r.id + '" ' +
        (owned || locked || KP.save.scrip < r.cost ? 'disabled' : '') + '>' +
        '<b>' + KP.esc(r.name) + '</b><span>' + (owned ? 'FITTED' : r.cost + ' scrip') + '</span></button>';
    }).join('');
    const note = KP.refits.find(r => r.system === sys).note;
    return '<div class="refit-sys"><span>' + KP.esc(note) + '</span><div>' + rows + '</div></div>';
  }).join('') + '<button class="ghost" id="atlasBtn">📖 ATLAS — fields, feats, counts (Tab)</button></section>';
