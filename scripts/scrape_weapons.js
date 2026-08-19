const https = require('https');
const cheerio = require('cheerio');
const fs = require('fs');

const WEAPONS = [
  { name: 'CQC-19 Stun Lance', url: 'CQC-19_Stun_Lance', category: 'secondary', type: 'melee' },
  { name: 'CQC-30 Stun Baton', url: 'CQC-30_Stun_Baton', category: 'secondary', type: 'melee' },
  { name: 'CQC-5 Combat Hatchet', url: 'CQC-5_Combat_Hatchet', category: 'secondary', type: 'melee' },
  { name: 'CQC-73 Entrenchment Tool', url: 'CQC-73_Entrenchment_Tool', category: 'secondary', type: 'melee' },
  { name: 'CQC-42 Machete', url: 'CQC-42_Machete', category: 'secondary', type: 'melee' },
  { name: 'P-11 Stim Pistol', url: 'P-11_Stim_Pistol', category: 'secondary', type: 'pistol' },
  { name: 'P-72 Crisper', url: 'P-72_Crisper', category: 'secondary', type: 'special' },
  { name: 'LAS-7 Dagger', url: 'LAS-7_Dagger', category: 'secondary', type: 'melee' },
  { name: 'FLAM-40 Flamethrower', url: 'FLAM-40_Flamethrower', category: 'support', type: 'flamethrower' },
  { name: 'LAS-98 Laser Cannon', url: 'LAS-98_Laser_Cannon', category: 'support', type: 'laser' },
  { name: 'ARC-3 Arc Thrower', url: 'ARC-3_Arc_Thrower', category: 'support', type: 'arc' },
  { name: 'CQC-72 Entrenchment Tool', url: 'CQC-72_Entrenchment_Tool', category: 'support', type: 'melee' },
  { name: 'TX-41 Sterilizer', url: 'TX-41_Sterilizer', category: 'support', type: 'flamethrower' },
  { name: 'MS-11 Solo Silo', url: 'MS-11_Solo_Silo', category: 'support', type: 'missile' },
  { name: 'CQC-9 Defoliation Tool', url: 'CQC-9_Defoliation_Tool', category: 'support', type: 'melee' },
  { name: 'B/MD C4 Pack', url: 'B/MD_C4_Pack', category: 'support', type: 'explosive' },
  { name: 'CQC-20 Breaching Hammer', url: 'CQC-20_Breaching_Hammer', category: 'support', type: 'melee' },
  { name: 'B/FLAM-80 Cremator', url: 'B/FLAM-80_Cremator', category: 'support', type: 'flamethrower' },
  { name: 'LAS-5 Scythe', url: 'LAS-5_Scythe', category: 'primary', type: 'laser' },
  { name: 'FLAM-66 Torcher', url: 'FLAM-66_Torcher', category: 'primary', type: 'flamethrower' },
];

function fetchWikiPage(url) {
  return new Promise((resolve, reject) => {
    const fullUrl = `https://helldivers.wiki.gg/wiki/${url}`;
    https.get(fullUrl, { headers: { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36' } }, (res) => {
      let data = '';
      res.on('data', (chunk) => { data += chunk; });
      res.on('end', () => resolve(data));
    }).on('error', reject);
  });
}

function cleanText(text) {
  if (!text) return '';
  return text
    .replace(/\[.*?\]/g, '')
    .replace(/\*\*/g, '')
    .replace(/\*+/g, '')
    .replace(/`/g, '')
    .replace(/\s+/g, ' ')
    .trim();
}

function extractNumber(str) {
  if (!str) return '';
  const cleaned = str.replace(/[^0-9.\-]/g, '');
  return cleaned || '';
}

function extractStatsFromPage(html, weaponInfo) {
  const $ = cheerio.load(html);
  const result = {
    name: weaponInfo.name,
    fireRate: '',
    recoil: '',
    horizontalRecoil: '',
    verticalRecoil: '',
    spread: '',
    sway: '',
    ergonomics: '',
    magazineSize: '',
    reserveMagazines: '',
    startingMags: '',
    magsFromSupply: '',
    magsFromAmmoBox: '',
    projectileMass: '',
    projectileVelocity: '',
    dragFactor: '',
    gravityFactor: '',
    damage: '',
    armorDamage: '',
    directPenetration: '',
    slightAnglePenetration: '',
    largeAnglePenetration: '',
    extremeAnglePenetration: '',
    demolitionsForce: '',
    staggerForce: '',
    pushForce: '',
  };

  const statSection = $('h2:contains("Detailed Weapon Statistics")');
  if (statSection.length === 0) {
    console.log(`  [WARN] No Detailed Weapon Statistics section found for ${weaponInfo.name}`);
    return result;
  }

  let $container = statSection.parent();
  let tables = [];
  $container.nextAll('div, table').each(function() {
    if ($(this).is('h2')) return false;
    if ($(this).is('table') && $(this).find('tr').length > 0) {
      tables.push($(this));
    }
  });

  if (tables.length === 0) {
    statSection.nextUntil('h2', 'table').each(function() {
      tables.push($(this));
    });
  }

  if (tables.length === 0) {
    console.log(`  [WARN] No tables found for ${weaponInfo.name}`);
    return result;
  }

  const mainTable = tables[0];
  mainTable.find('tr').each(function() {
    const cells = $(this).find('td, th');
    if (cells.length < 2) return;
    
    let label = cleanText($(cells[0]).text()).toLowerCase().replace(/\s+/g, ' ').trim();
    let value = cleanText($(cells[1]).text());

    if (!label) return;

    if (label === 'fire rate' || label === 'beam fire rate') {
      const num = extractNumber(value);
      if (num) result.fireRate = num;
    } else if (label === 'recoil') {
      const num = extractNumber(value);
      if (num) result.recoil = num;
    } else if (label === 'horizontal recoil') {
      const num = extractNumber(value);
      if (num) result.horizontalRecoil = num;
    } else if (label === 'vertical recoil') {
      const num = extractNumber(value);
      if (num) result.verticalRecoil = num;
    } else if (label === 'spread') {
      result.spread = value;
    } else if (label === 'sway') {
      const num = extractNumber(value);
      if (num) result.sway = num;
    } else if (label === 'ergonomics') {
      const num = extractNumber(value);
      if (num) result.ergonomics = num;
    } else if (label === 'capacity' || label === 'magazine size') {
      const num = extractNumber(value);
      if (num) result.magazineSize = num;
    } else if (label === 'spare magazines' || label === 'reserve magazines') {
      const num = extractNumber(value);
      if (num) result.reserveMagazines = num;
    } else if (label === 'starting magazines') {
      const num = extractNumber(value);
      if (num) result.startingMags = num;
    } else if (label === 'mags from supply' || label === 'supply box refill') {
      const num = extractNumber(value);
      if (num) result.magsFromSupply = num;
    } else if (label === 'mags from ammo box' || label === 'ammo box refill') {
      const num = extractNumber(value);
      if (num) result.magsFromAmmoBox = num;
    } else if (label === 'projectile mass') {
      const num = extractNumber(value);
      if (num) result.projectileMass = num;
    } else if (label === 'projectile velocity') {
      const num = extractNumber(value);
      if (num) result.projectileVelocity = num;
    } else if (label === 'drag factor') {
      result.dragFactor = value;
    } else if (label === 'gravity factor') {
      result.gravityFactor = value;
    }
  });

  if (tables.length > 1) {
    for (let i = 1; i < tables.length; i++) {
      const table = tables[i];
      const headerText = cleanText(table.find('tr:first-child').text()).toLowerCase();
      
      if (headerText.includes('damage') || headerText.includes('standard') || headerText.includes('beam') || headerText.includes('spray')) {
        let currentSection = '';
        table.find('tr').each(function() {
          const cells = $(this).find('td, th');
          if (cells.length < 2) return;
          
          let label = cleanText($(cells[0]).text()).toLowerCase().replace(/\s+/g, ' ').trim();
          let value = cleanText($(cells[1]).text());

          if (label.includes('damage') && !label.includes('vs.') && !label.includes('element') && !label.includes('status')) {
            const num = extractNumber(value);
            if (num) result.damage = num;
          } else if (label.includes('vs. durable') || label.includes('vs durable')) {
            const num = extractNumber(value);
            if (num) result.armorDamage = num;
          } else if (label === 'direct' || label === 'direct penetration') {
            const penMatch = value.match(/\[(.*?)\]/);
            if (penMatch) result.directPenetration = penMatch[1];
            else result.directPenetration = value;
          } else if (label === 'slight angle') {
            const penMatch = value.match(/\[(.*?)\]/);
            if (penMatch) result.slightAnglePenetration = penMatch[1];
            else result.slightAnglePenetration = value;
          } else if (label === 'large angle') {
            const penMatch = value.match(/\[(.*?)\]/);
            if (penMatch) result.largeAnglePenetration = penMatch[1];
            else result.largeAnglePenetration = value;
          } else if (label === 'extreme angle') {
            const penMatch = value.match(/\[(.*?)\]/);
            if (penMatch) result.extremeAnglePenetration = penMatch[1];
            else result.extremeAnglePenetration = value;
          } else if (label === 'demolition force') {
            const num = extractNumber(value);
            if (num) result.demolitionsForce = num;
          } else if (label === 'stagger force') {
            const num = extractNumber(value);
            if (num) result.staggerForce = num;
          } else if (label === 'push force') {
            const num = extractNumber(value);
            if (num) result.pushForce = num;
          }
        });
      }
    }
  }

  return result;
}

function applySpecialCases(result, weaponInfo) {
  if (weaponInfo.type === 'melee') {
    result.recoil = '0';
    result.horizontalRecoil = result.horizontalRecoil || '';
    result.verticalRecoil = result.verticalRecoil || '';
    result.projectileMass = '';
    result.projectileVelocity = '';
    result.dragFactor = '';
    result.gravityFactor = '';
    result.magazineSize = result.magazineSize || '';
    result.reserveMagazines = result.reserveMagazines || '';
    result.startingMags = result.startingMags || '';
    result.magsFromSupply = result.magsFromSupply || '';
    result.magsFromAmmoBox = result.magsFromAmmoBox || '';
  }

  if (weaponInfo.type === 'laser') {
    result.fireRate = result.fireRate || '0';
  }

  if (weaponInfo.type === 'flamethrower') {
    result.fireRate = result.fireRate || '';
    result.projectileMass = '';
    result.projectileVelocity = '';
    result.dragFactor = '';
    result.gravityFactor = '';
  }

  return result;
}

async function scrapeWeapon(weaponInfo) {
  console.log(`Scraping ${weaponInfo.name}...`);
  try {
    const html = await fetchWikiPage(weaponInfo.url);
    let result = extractStatsFromPage(html, weaponInfo);
    result = applySpecialCases(result, weaponInfo);
    console.log(`  Done: fireRate=${result.fireRate}, recoil=${result.recoil}, damage=${result.damage}`);
    return result;
  } catch (err) {
    console.log(`  [ERROR] ${weaponInfo.name}: ${err.message}`);
    return { name: weaponInfo.name, error: err.message };
  }
}

async function main() {
  console.log('Starting Helldivers 2 weapon wiki scrape...\n');
  
  const results = [];
  for (const weapon of WEAPONS) {
    const result = await scrapeWeapon(weapon);
    results.push(result);
    await new Promise(r => setTimeout(r, 500));
  }

  const outputPath = 'scripts/_data_secondary_support.json';
  fs.writeFileSync(outputPath, JSON.stringify(results, null, 2), 'utf-8');
  console.log(`\nSaved ${results.length} weapons to ${outputPath}`);
  
  const errors = results.filter(r => r.error);
  if (errors.length > 0) {
    console.log(`\nErrors (${errors.length}):`);
    errors.forEach(e => console.log(`  ${e.name}: ${e.error}`));
  }
}

main().catch(console.error);