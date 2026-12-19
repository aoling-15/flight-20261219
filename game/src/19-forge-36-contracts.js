// 12 fields x 3 cargo kinds = 36 contracts, pay scaled by distance.
for (const f of KP.fields) for (const c of KP.cargoKinds) {
  KP.contracts.push({
    id: f.id + '-' + c.id, field: f.id, cargo: c.id,
    name: c.name + ' for ' + f.name,
    pay: Math.round((34 + f.dist * 66) * c.pay),
  });
}
