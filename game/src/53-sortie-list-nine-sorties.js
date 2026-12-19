// Visible sortie list: 9 sorties, 3 legs each, grades kept, locks honest.
KP.sortieList = () => '<section class="panel sorties"><h2>MAIL LINE — 9 SORTIES · 27 LEGS</h2>' +
  KP.sorties.map((s, si) => {
    const legs = [0, 1, 2].map((l) => {
      const done = KP.save.done[KP.legKey(si, l)], unlocked = KP.legUnlocked(si, l);
      const sel = KP.G.selSortie === si && KP.G.selLeg === l;
      return '<button class="leg' + (sel ? ' sel' : '') + (done ? ' done' : '') + '" ' +
        (unlocked ? '' : 'disabled') + ' data-sortie="' + si + '" data-leg="' + l + '">' +
        (done ? done : unlocked ? '▶' : '🔒') + ' L' + (l + 1) + '</button>';
    }).join('');
    return '<div class="sortie"><div><b>' + (si + 1) + '. ' + KP.esc(s.name) + '</b>' +
      '<span>' + KP.esc(KP.fields.find(f => f.id === s.from).name) + ' → ' +
      KP.esc(KP.fields.find(f => f.id === s.to).name) + ' · front ' + (s.front + 1) + '</span></div>' +
      '<div class="legs">' + legs + '</div></div>';
  }).join('') + '</section>';
