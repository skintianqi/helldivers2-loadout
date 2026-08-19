const fs = require('fs');
const path = require('path');

const weaponData = require('../stats/weapon-武器.json');

const baseUrl = 'https://helldivers.wiki.gg/wiki/';

function escapeUrl(name) {
  return name.replace(/ /g, '_');
}

function parseMarkdownTable(markdown) {
  const tables = [];
  const lines = markdown.split('\n');
  
  let currentTable = [];
  let inTable = false;
  
  for (const line of lines) {
    if (line.trim().startsWith('|')) {
      inTable = true;
      const cells = line.split('|').map(cell => {
        cell = cell.trim();
        cell = cell.replace(/\[([^\]]+)\]\([^)]+\)/g, '$1');
        cell = cell.replace(/!\[[^\]]*\]\([^)]+\)/g, '');
        cell = cell.replace(/\[\[([^\]]+)\]\]/g, '$1');
        return cell;
      }).filter(cell => cell.length > 0);
      if (cells.length > 0) {
        currentTable.push(cells);
      }
    } else if (inTable) {
      if (currentTable.length >= 2) {
        tables.push(currentTable);
      }
      currentTable = [];
      inTable = false;
    }
  }
  
  if (currentTable.length >= 2) {
    tables.push(currentTable);
  }
  
  return tables;
}

function parseWeaponData(tables) {
  const weaponData = {};
  const projectileData = {};
  const attachments = [];
  
  tables.forEach(table => {
    if (table.length === 0) return;
    
    const firstRow = table[0][0];
    
    if (firstRow && (firstRow.toUpperCase().includes('AR-') || 
        firstRow.toUpperCase().includes('LIBERATOR') ||
        firstRow.toUpperCase().includes('RIFLE') ||
        firstRow.toUpperCase().includes('SHOTGUN') ||
        firstRow.toUpperCase().includes('PISTOL') ||
        firstRow.toUpperCase().includes('GRENADE') ||
        firstRow.toUpperCase().includes('KNIFE') ||
        firstRow.toUpperCase().includes('MINE') ||
        firstRow.toUpperCase().includes('CQC') ||
        firstRow.toUpperCase().includes('LAS-') ||
        firstRow.toUpperCase().includes('PLAS-') ||
        firstRow.toUpperCase().includes('ARC-') ||
        firstRow.toUpperCase().includes('FLAM-') ||
        firstRow.toUpperCase().includes('CB-') ||
        firstRow.toUpperCase().includes('MP-') ||
        firstRow.toUpperCase().includes('SG-') ||
        firstRow.toUpperCase().includes('SMG-') ||
        firstRow.toUpperCase().includes('BR-') ||
        firstRow.toUpperCase().includes('R-') ||
        firstRow.toUpperCase().includes('MA5') ||
        firstRow.toUpperCase().includes('TED-') ||
        firstRow.toUpperCase().includes('G-') ||
        firstRow.toUpperCase().includes('K-') ||
        firstRow.toUpperCase().includes('TM-') ||
        firstRow.toUpperCase().includes('P-') ||
        firstRow.toUpperCase().includes('JAR-') ||
        firstRow.toUpperCase().includes('VG-'))) {
      for (let i = 1; i < table.length; i++) {
        const row = table[i];
        if (row.length >= 2) {
          const key = row[0].trim();
          const value = row[1].trim();
          weaponData[key] = value;
        }
      }
    } else if (firstRow && (firstRow.includes('mm') || 
               firstRow.toUpperCase().includes('PROJECTILE'))) {
      let currentSection = '';
      for (let i = 1; i < table.length; i++) {
        const row = table[i];
        if (row.length >= 2) {
          const key = row[0].trim();
          const value = row[1].trim();
          if (key === 'Damage' || key === 'Penetration' || key === 'Special Effects') {
            currentSection = key;
          } else if (currentSection) {
            if (!projectileData[currentSection]) projectileData[currentSection] = {};
            projectileData[currentSection][key] = value;
          } else {
            projectileData[key] = value;
          }
        }
      }
    } else if (firstRow === 'Weapon') {
      const headers = table[0];
      for (let i = 1; i < table.length; i++) {
        const row = table[i];
        const attachment = {};
        headers.forEach((header, index) => {
          if (row[index]) {
            attachment[header] = row[index].trim();
          }
        });
        attachments.push(attachment);
      }
    }
  });
  
  return { weaponData, projectileData, attachments };
}

async function fetchWikiPage(url) {
  const response = await fetch(url, {
    headers: {
      'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
      'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
      'Accept-Language': 'en-US,en;q=0.9',
      'Accept-Encoding': 'gzip, deflate, br',
      'Connection': 'keep-alive'
    }
  });
  
  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`);
  }
  
  return await response.text();
}

function htmlToMarkdown(html) {
  let md = html;
  
  md = md.replace(/<h1[^>]*>([\s\S]*?)<\/h1>/gi, '# $1\n\n');
  md = md.replace(/<h2[^>]*>([\s\S]*?)<\/h2>/gi, '## $1\n\n');
  md = md.replace(/<h3[^>]*>([\s\S]*?)<\/h3>/gi, '### $1\n\n');
  md = md.replace(/<h4[^>]*>([\s\S]*?)<\/h4>/gi, '#### $1\n\n');
  
  md = md.replace(/<a[^>]*href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/gi, '[$2]($1)');
  md = md.replace(/<img[^>]*src="([^"]+)"[^>]*>/gi, '![]($1)');
  
  md = md.replace(/<strong[^>]*>([\s\S]*?)<\/strong>/gi, '**$1**');
  md = md.replace(/<b[^>]*>([\s\S]*?)<\/b>/gi, '**$1**');
  md = md.replace(/<em[^>]*>([\s\S]*?)<\/em>/gi, '*$1*');
  md = md.replace(/<i[^>]*>([\s\S]*?)<\/i>/gi, '*$1*');
  
  md = md.replace(/<ul[^>]*>([\s\S]*?)<\/ul>/gi, (match, content) => {
    return content.replace(/<li[^>]*>([\s\S]*?)<\/li>/gi, '- $1\n') + '\n';
  });
  
  md = md.replace(/<ol[^>]*>([\s\S]*?)<\/ol>/gi, (match, content) => {
    let count = 1;
    return content.replace(/<li[^>]*>([\s\S]*?)<\/li>/gi, () => `${count++}. `) + '\n';
  });
  
  md = md.replace(/<p[^>]*>([\s\S]*?)<\/p>/gi, '$1\n\n');
  md = md.replace(/<br\s*\/?>/gi, '\n');
  md = md.replace(/<[^>]*>/g, '');
  
  md = md.replace(/&nbsp;/g, ' ');
  md = md.replace(/&amp;/g, '&');
  md = md.replace(/&lt;/g, '<');
  md = md.replace(/&gt;/g, '>');
  md = md.replace(/&quot;/g, '"');
  md = md.replace(/&apos;/g, "'");
  
  md = md.replace(/\n{3,}/g, '\n\n');
  md = md.trim();
  
  return md;
}

async function main() {
  console.log('🚀 开始从Wiki获取武器详细数据...\n');
  
  let totalUpdated = 0;
  let failedCount = 0;
  
  for (const [categoryKey, category] of Object.entries(weaponData)) {
    for (const [subcategoryKey, subcategory] of Object.entries(category)) {
      if (Array.isArray(subcategory)) {
        for (const weapon of subcategory) {
          if (weapon.fireRate && weapon.damage) {
            console.log(`⏭️ ${weapon.name} - 已有数据，跳过`);
            continue;
          }
          
          console.log(`正在获取: ${weapon.name}`);
          
          try {
            const url = baseUrl + escapeUrl(weapon.name);
            const html = await fetchWikiPage(url);
            const markdown = htmlToMarkdown(html);
            const tables = parseMarkdownTable(markdown);
            const details = parseWeaponData(tables);
            
            if (Object.keys(details.weaponData).length > 0) {
              weapon.fireRate = details.weaponData['Fire Rate']?.replace(' rpm', '');
              weapon.recoil = details.weaponData['Recoil'];
              weapon.horizontalRecoil = details.weaponData['Horizontal Recoil'];
              weapon.verticalRecoil = details.weaponData['Vertical Recoil'];
              weapon.spread = details.weaponData['Spread'];
              weapon.sway = details.weaponData['Sway'];
              weapon.ergonomics = details.weaponData['Ergonomics'];
              weapon.magazineSize = details.weaponData['Capacity'];
              weapon.reserveMagazines = details.weaponData['Spare Magazines'];
              weapon.startingMags = details.weaponData['Starting Magazines'];
              weapon.magsFromSupply = details.weaponData['Mags from Supply'];
              weapon.magsFromAmmoBox = details.weaponData['Mags from Ammo Box'];
              
              if (Object.keys(details.projectileData).length > 0) {
                weapon.projectileMass = details.projectileData['Mass'];
                weapon.projectileVelocity = details.projectileData['Initial Velocity'];
                weapon.dragFactor = details.projectileData['Drag Factor'];
                weapon.gravityFactor = details.projectileData['Gravity Factor'];
                weapon.penetrationSlowdown = details.projectileData['Penetration Slowdown'];
                
                if (details.projectileData['Damage']) {
                  weapon.damage = details.projectileData['Damage']['Standard']?.replace(/ \w+$/, '');
                  weapon.armorDamage = details.projectileData['Damage']['vs. Durable']?.replace(/ \w+$/, '');
                }
                
                if (details.projectileData['Penetration']) {
                  weapon.directPenetration = details.projectileData['Penetration']['Direct'];
                  weapon.slightAnglePenetration = details.projectileData['Penetration']['Slight Angle'];
                  weapon.largeAnglePenetration = details.projectileData['Penetration']['Large Angle'];
                  weapon.extremeAnglePenetration = details.projectileData['Penetration']['Extreme Angle'];
                }
                
                if (details.projectileData['Special Effects']) {
                  weapon.demolitionsForce = details.projectileData['Special Effects']['Demolition Force'];
                  weapon.staggerForce = details.projectileData['Special Effects']['Stagger Force'];
                  weapon.pushForce = details.projectileData['Special Effects']['Push Force'];
                }
              }
              
              if (details.attachments.length > 0) {
                weapon.attachments = details.attachments;
              }
              
              totalUpdated++;
              console.log(`✅ ${weapon.name} - 更新成功`);
            } else {
              failedCount++;
              console.log(`❌ ${weapon.name} - 获取失败（无数据）`);
            }
            
            await new Promise(resolve => setTimeout(resolve, 1000));
          } catch (error) {
            failedCount++;
            console.log(`❌ ${weapon.name} - 错误: ${error.message}`);
          }
        }
      }
    }
  }
  
  fs.writeFileSync(path.join(__dirname, '../stats/weapon-武器.json'), JSON.stringify(weaponData, null, 2), 'utf8');
  
  console.log('\n📊 更新统计：');
  console.log(`✅ 成功更新：${totalUpdated}`);
  console.log(`❌ 获取失败：${failedCount}`);
  console.log(`📁 文件已保存`);
}

main();