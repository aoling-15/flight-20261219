// Four mailplanes, real stat trade-offs.
KP.planeSelect = () => '<div class="plane-row">' + KP.planes.map((p) =>
  '<button class="plane' + (KP.save.planeId === p.id ? ' sel' : '') + '" data-plane="' + p.id + '">' +
  '<i style="background:' + p.paint + '"></i><b>' + KP.esc(p.name) + '</b>' +
  '<span>' + p.cruise + ' kt · tank ' + p.tank + ' · cargo ×' + p.cargo + '</span>' +
  '<small>' + KP.esc(p.note) + '</small></button>').join('') + '</div>';
