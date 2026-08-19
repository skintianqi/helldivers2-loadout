const fs = require('fs');

const raw = fs.readFileSync('stats/weapon-武器.json', 'utf-8');
const data = JSON.parse(raw.replace(/^\uFEFF/, ''));

const weaponsToCheck = [
  'CQC-19 Stun Lance', 'CQC-30 Stun Baton', 'CQC-5 Combat Hatchet',
  'CQC-73 Entrenchment Tool', 'CQC-42 Machete',
  'P-11 Stim Pistol', 'P-72 Crisper', 'LAS-7 Dagger',
  'FLAM-40 Flamethrower', 'LAS-98 Laser Cannon', 'ARC-3 Arc Thrower',
  'CQC-72 Entrenchment Tool', 'TX-41 Sterilizer', 'MS-11 Solo Silo',
  'CQC-9 Defoliation Tool', 'B/MD C4 Pack', 'CQC-20 Breaching Hammer',
  'B/FLAM-80 Cremator', 'LAS-5 Scythe', 'FLAM-66 Torcher'
];

function findWeapon(name) {
  for (const cat of ['primary', 'secondary', 'support']) {
    if (cat === 'primary' || cat === 'secondary') {
      for (const subCat of Object.keys(data[cat])) {
        const found = data[cat][subCat].find(w => w.name === name);
        if (found) return { ...found, _category: cat, _subCategory: subCat };
      }
    } else {
      const found = data[cat].find(w => w.name === name);
      if (found) return { ...found, _category: cat };
    }
  }
  return null;
}

const fields = ['fireRate', 'recoil', 'horizontalRecoil', 'verticalRecoil', 'spread', 'sway', 
  'ergonomics', 'magazineSize', 'reserveMagazines', 'startingMags', 'magsFromSupply', 
  'magsFromAmmoBox', 'projectileMass', 'projectileVelocity', 'dragFactor', 'gravityFactor',
  'damage', 'armorDamage', 'directPenetration', 'slightAnglePenetration', 
  'largeAnglePenetration', 'extremeAnglePenetration', 'demolitionsForce', 'staggerForce', 'pushForce'];

for (const name of weaponsToCheck) {
  const w = findWeapon(name);
  if (!w) {
    console.log(`MISSING: ${name} not found in existing data`);
    continue;
  }
  const missing = fields.filter(f => !w[f]);
  if (missing.length > 0) {
    console.log(`${name} (${w._category}/${w._subCategory || ''}): missing=[${missing.join(', ')}]`);
  } else {
    console.log(`${name}: COMPLETE`);
  }
}