const fs = require('fs');
const axios = require('axios');
const cheerio = require('cheerio');
const { getWikiDataFilePath, getStatsFilePath } = require('../utils/paths');
const { writeJsonFile } = require('../utils/fileHelper');

const baseUrl = 'https://helldivers.wiki.gg';

function generateUrl(name) {
  return `${baseUrl}/wiki/${name.replace(/ /g, '_')}`;
}

function extractWeaponNames(data) {
  const weaponNames = [];
  for (const category of Object.values(data)) {
    for (const subcategory of Object.values(category)) {
      if (Array.isArray(subcategory)) {
        for (const item of subcategory) {
          weaponNames.push(item.name);
        }
      }
    }
  }
  return weaponNames;
}

async function fetchPage(url) {
  try {
    console.log(`📥 正在抓取: ${url}`);
    const response = await axios.get(url, {
      headers: {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
      }
    });
    return response.data;
  } catch (error) {
    console.error(`❌ 抓取 ${url} 失败:`, error.message);
    return null;
  }
}

async function fetchWeaponDetails(url) {
  try {
    console.log(`📥 正在抓取: ${url}`);
    const response = await axios.get(url, {
      headers: {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
      }
    });
    const $ = cheerio.load(response.data);
    
    const name = $('h1.firstHeading').text().trim();
    
    const details = {
      name,
      url,
      category: '',
      weaponType: '',
      firingModes: '',
      traits: '',
      damage: '',
      armorDamage: '',
      penetration: '',
      fireRate: '',
      dps: '',
      capacity: '',
      spareMags: '',
      ergonomics: '',
      recoil: '',
      horizontalRecoil: '',
      verticalRecoil: '',
      spread: '',
      sway: '',
      source: '',
      projectileMass: '',
      projectileVelocity: '',
      dragFactor: '',
      gravityFactor: '',
      penetrationSlowdown: '',
      directPenetration: '',
      slightAnglePenetration: '',
      largeAnglePenetration: '',
      extremeAnglePenetration: '',
      demolitionsForce: '',
      staggerForce: '',
      pushForce: '',
      attachments: {
        optics: [],
        magazine: [],
        muzzle: [],
        underbarrel: []
      },
      tacticalInfo: '',
      description: ''
    };
    
    const infoboxCells = $('.infobox td');
    infoboxCells.each((i, td) => {
      const label = $(td).prev('th').text().trim();
      const value = $(td).text().trim();
      if (label.includes('Category')) details.category = value;
      else if (label.includes('Weapon Type')) details.weaponType = value;
      else if (label.includes('Firing Mode')) details.firingModes = value;
      else if (label.includes('Traits')) details.traits = value;
      else if (label.includes('Damage')) details.damage = value;
      else if (label.includes('Armor')) details.armorDamage = value;
      else if (label.includes('Penetration')) details.penetration = value;
      else if (label.includes('Fire Rate')) details.fireRate = value;
      else if (label.includes('DPS')) details.dps = value;
      else if (label.includes('Capacity')) details.capacity = value;
      else if (label.includes('Spare Mags')) details.spareMags = value;
      else if (label.includes('Ergonomics')) details.ergonomics = value;
      else if (label.includes('Recoil')) details.recoil = value;
      else if (label.includes('Source')) details.source = value;
    });
    
    const statsTables = $('table');
    statsTables.each((i, table) => {
      const prevEl = $(table).prev();
      const hasHeading = prevEl.is('h2') || prevEl.is('h3');
      const headingText = hasHeading ? prevEl.text() : '';
      
      if (headingText.includes('Detailed Weapon Statistics') || headingText.includes('Weapon Statistics')) {
        $(table).find('tr').each((j, tr) => {
          const th = $(tr).find('th').text().trim();
          const td = $(tr).find('td').text().trim();
          if (th && td) {
            if (th.includes('Fire Rate')) details.fireRate = td;
            else if (th.includes('Recoil') && !details.recoil) details.recoil = td;
            else if (th.includes('Horizontal Recoil')) details.horizontalRecoil = td;
            else if (th.includes('Vertical Recoil')) details.verticalRecoil = td;
            else if (th.includes('Spread')) details.spread = td;
            else if (th.includes('Sway')) details.sway = td;
            else if (th.includes('Ergonomics')) details.ergonomics = td;
            else if (th.includes('Capacity')) details.capacity = td;
            else if (th.includes('Spare Magazines')) details.spareMags = td;
            else if (th.includes('Starting Magazines')) details.spareMags = td;
            else if (th.includes('Mass')) details.projectileMass = td;
            else if (th.includes('Velocity')) details.projectileVelocity = td;
            else if (th.includes('Drag Factor')) details.dragFactor = td;
            else if (th.includes('Gravity Factor')) details.gravityFactor = td;
            else if (th.includes('Penetration Slowdown')) details.penetrationSlowdown = td;
            else if (th.includes('Direct')) details.directPenetration = td;
            else if (th.includes('Slight Angle')) details.slightAnglePenetration = td;
            else if (th.includes('Large Angle')) details.largeAnglePenetration = td;
            else if (th.includes('Extreme Angle')) details.extremeAnglePenetration = td;
            else if (th.includes('Demolition Force')) details.demolitionsForce = td;
            else if (th.includes('Stagger Force')) details.staggerForce = td;
            else if (th.includes('Push Force')) details.pushForce = td;
          }
        });
      }
    });
    
    const attachmentHeadings = $('h3').filter((i, el) => {
      const text = $(el).text();
      return text.includes('Optics') || text.includes('Magazine') || text.includes('Muzzle') || text.includes('Underbarrel');
    });
    
    attachmentHeadings.each((i, heading) => {
      const text = $(heading).text();
      const table = $(heading).next('table');
      if (!table.length) return;
      
      let cat = 'optics';
      if (text.includes('Magazine')) cat = 'magazine';
      else if (text.includes('Muzzle')) cat = 'muzzle';
      else if (text.includes('Underbarrel')) cat = 'underbarrel';
      
      table.find('tr').each((j, tr) => {
        if (j === 0) return;
        const cells = $(tr).find('td');
        if (cells.length >= 4) {
          details.attachments[cat].push({
            name: $(cells.eq(2)).text().trim(),
            unlockLevel: $(cells.eq(3)).text().trim(),
            unlockCost: $(cells.eq(4)).text().trim(),
            effect: cells.length > 5 ? $(cells.eq(5)).text().trim() : ''
          });
        }
      });
    });
    
    const tacticalHeading = $('h2').filter((i, el) => $(el).text().includes('Tactical Information'));
    if (tacticalHeading.length > 0) {
      let current = tacticalHeading.next();
      let info = '';
      while (current.length > 0 && !current.is('h2')) {
        info += current.text().trim() + ' ';
        current = current.next();
      }
      details.tacticalInfo = info.trim().substring(0, 1000);
    }
    
    const descParagraph = $('p').filter((i, el) => {
      return $(el).text().includes('armory description') || $(el).text().includes('Armory description');
    });
    if (descParagraph.length > 0) {
      details.description = descParagraph.text().trim().replace(/—.*armory description/i, '').trim();
    }
    
    console.log(`✅ 完成: ${name}`);
    return details;
  } catch (error) {
    console.error(`❌ 抓取 ${url} 失败:`, error.message);
    return null;
  }
}

async function fetchAllWeaponDetails(weapons) {
  console.log('🚀 开始从 Helldivers Wiki 抓取武器详细数据...');
  
  const weaponNames = extractWeaponNames(weapons);
  console.log(`📊 共 ${weaponNames.length} 个武器`);
  
  const allWeapons = [];
  for (let i = 0; i < weaponNames.length; i++) {
    const name = weaponNames[i];
    const url = generateUrl(name);
    const details = await fetchWeaponDetails(url);
    if (details) {
      allWeapons.push(details);
    }
    await new Promise(resolve => setTimeout(resolve, 3000));
  }
  
  const outputPath = getWikiDataFilePath('weapon-details.json');
  writeJsonFile(outputPath, allWeapons);
  console.log(`\n📁 输出文件: ${outputPath}`);
  console.log(`📊 成功抓取 ${allWeapons.length} 个武器的详细数据`);
  
  return allWeapons;
}

async function fetchWikiPages() {
  console.log('🚀 开始抓取 Wiki 页面...');
  
  const pages = [
    { name: 'enemies', url: `${baseUrl}/wiki/List_of_enemies` },
    { name: 'weapons', url: `${baseUrl}/wiki/List_of_weapons` },
    { name: 'stratagems', url: `${baseUrl}/wiki/List_of_stratagems` },
    { name: 'armor', url: `${baseUrl}/wiki/List_of_armor` },
    { name: 'missions', url: `${baseUrl}/wiki/List_of_missions` }
  ];
  
  for (const page of pages) {
    const html = await fetchPage(page.url);
    if (html) {
      const outputPath = getWikiDataFilePath(`${page.name}.html`);
      fs.writeFileSync(outputPath, html, 'utf-8');
      console.log(`✅ 保存: ${page.name}.html`);
    }
    await new Promise(resolve => setTimeout(resolve, 2000));
  }
  
  console.log('\n📋 所有页面抓取完成！');
}

module.exports = {
  fetchPage,
  fetchWeaponDetails,
  fetchAllWeaponDetails,
  fetchWikiPages,
  generateUrl,
  extractWeaponNames
};