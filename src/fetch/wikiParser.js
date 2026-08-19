const fs = require('fs');
const { getWikiDataFilePath, getStatsFilePath } = require('../utils/paths');
const { writeJsonFile } = require('../utils/fileHelper');

const arrowMap = {
  'Down': '下',
  'Left': '左',
  'Right': '右',
  'Up': '上'
};

function extractStratagemCode(cellContent) {
  const arrows = [];
  const regex = /Stratagem_Arrow_(\w+)\.svg/g;
  let match;
  while ((match = regex.exec(cellContent)) !== null) {
    const arrowType = match[1];
    if (arrowMap[arrowType]) {
      arrows.push(arrowMap[arrowType]);
    }
  }
  return arrows.join('-');
}

function parseTables(html) {
  const tables = [];
  const tableRegex = /<table class="wikitable[^>]*>([\s\S]*?)<\/table>/gi;
  let tableMatch;
  
  while ((tableMatch = tableRegex.exec(html)) !== null) {
    const tableContent = tableMatch[1];
    
    const headers = [];
    const headerRegex = /<th[^>]*>([\s\S]*?)<\/th>/gi;
    let headerMatch;
    while ((headerMatch = headerRegex.exec(tableContent)) !== null) {
      const headerText = headerMatch[1].replace(/<[^>]*>/g, '').trim();
      headers.push(headerText);
    }
    
    const rows = [];
    const rowRegex = /<tr[^>]*>([\s\S]*?)<\/tr>/gi;
    let rowMatch;
    
    while ((rowMatch = rowRegex.exec(tableContent)) !== null) {
      const rowContent = rowMatch[1];
      const cells = [];
      const cellRegex = /<td[^>]*>([\s\S]*?)<\/td>/gi;
      let cellMatch;
      
      while ((cellMatch = cellRegex.exec(rowContent)) !== null) {
        cells.push(cellMatch[1]);
      }
      
      if (cells.length > 0) {
        rows.push(cells);
      }
    }
    
    tables.push({ headers, rows });
  }
  
  return tables;
}

function parseEnemies(html) {
  const factions = {
    terminids: { name: '终结族', subfactions: [] },
    automatons: { name: '机器人', subfactions: [] },
    illuminate: { name: '光明族', subfactions: [] },
    superEarth: { name: '超级地球', subfactions: [] }
  };

  const lines = html.split('\n');
  
  let currentFaction = null;
  let currentSubfaction = null;
  let inTable = false;
  let enemies = [];

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];

    if (line.startsWith('## Terminids')) {
      currentFaction = 'terminids';
      currentSubfaction = '基础终结族';
      enemies = [];
      inTable = false;
    } else if (line.startsWith('## Automatons')) {
      if (currentFaction && enemies.length > 0) {
        factions[currentFaction].subfactions.push({ name: currentSubfaction, enemies: [...enemies] });
      }
      currentFaction = 'automatons';
      currentSubfaction = '基础机器人';
      enemies = [];
      inTable = false;
    } else if (line.startsWith('## Illuminate')) {
      if (currentFaction && enemies.length > 0) {
        factions[currentFaction].subfactions.push({ name: currentSubfaction, enemies: [...enemies] });
      }
      currentFaction = 'illuminate';
      currentSubfaction = '基础光明族';
      enemies = [];
      inTable = false;
    } else if (line.startsWith('## Super Earth')) {
      if (currentFaction && enemies.length > 0) {
        factions[currentFaction].subfactions.push({ name: currentSubfaction, enemies: [...enemies] });
      }
      currentFaction = 'superEarth';
      currentSubfaction = '友军';
      enemies = [];
      inTable = false;
    } else if (line.startsWith('### Predator Strain')) {
      if (currentFaction && enemies.length > 0) {
        factions[currentFaction].subfactions.push({ name: currentSubfaction, enemies: [...enemies] });
      }
      currentSubfaction = '掠食变体';
      enemies = [];
      inTable = false;
    } else if (line.startsWith('### Spore Burst Strain')) {
      if (currentFaction && enemies.length > 0) {
        factions[currentFaction].subfactions.push({ name: currentSubfaction, enemies: [...enemies] });
      }
      currentSubfaction = '孢子爆发变体';
      enemies = [];
      inTable = false;
    } else if (line.startsWith('### Rupture Strain')) {
      if (currentFaction && enemies.length > 0) {
        factions[currentFaction].subfactions.push({ name: currentSubfaction, enemies: [...enemies] });
      }
      currentSubfaction = '裂隙变体';
      enemies = [];
      inTable = false;
    } else if (line.startsWith('### Jet Brigade')) {
      if (currentFaction && enemies.length > 0) {
        factions[currentFaction].subfactions.push({ name: currentSubfaction, enemies: [...enemies] });
      }
      currentSubfaction = '飞鹰旅';
      enemies = [];
      inTable = false;
    } else if (line.startsWith('### Incineration Corps')) {
      if (currentFaction && enemies.length > 0) {
        factions[currentFaction].subfactions.push({ name: currentSubfaction, enemies: [...enemies] });
      }
      currentSubfaction = '焚烧军团';
      enemies = [];
      inTable = false;
    } else if (line.startsWith('### Cyborg Legion')) {
      if (currentFaction && enemies.length > 0) {
        factions[currentFaction].subfactions.push({ name: currentSubfaction, enemies: [...enemies] });
      }
      currentSubfaction = '生化人军团';
      enemies = [];
      inTable = false;
    } else if (line.startsWith('### Appropriators')) {
      if (currentFaction && enemies.length > 0) {
        factions[currentFaction].subfactions.push({ name: currentSubfaction, enemies: [...enemies] });
      }
      currentSubfaction = '占领者';
      enemies = [];
      inTable = false;
    } else if (line.startsWith('### Mindless Masses')) {
      if (currentFaction && enemies.length > 0) {
        factions[currentFaction].subfactions.push({ name: currentSubfaction, enemies: [...enemies] });
      }
      currentSubfaction = '无脑群盲';
      enemies = [];
      inTable = false;
    } else if (line.includes('| Icon') && line.includes('| Name') && line.includes('| Description')) {
      inTable = true;
      i++;
      continue;
    } else if (line.startsWith('| ---') || line.startsWith('| -') && line.includes('|---') && inTable) {
      continue;
    } else if (line.trim().startsWith('|') && inTable) {
      const nameMatch = line.match(/\[([^\]]+)\]\(\/wiki\/[^)]+\)/);
      if (nameMatch && !nameMatch[1].includes('File:')) {
        const descMatch = line.match(/\| [^\|]*\| [^\|]*\| ([\s\S]*?)\s*\|$/);
        enemies.push({
          name: nameMatch[1],
          description: descMatch ? descMatch[1].trim() : ''
        });
      }
    } else if (inTable && line.trim() === '') {
      inTable = false;
    }
  }

  if (currentFaction && enemies.length > 0) {
    factions[currentFaction].subfactions.push({ name: currentSubfaction, enemies: [...enemies] });
  }

  return factions;
}

function parseWeapons(html) {
  const weapons = {
    primary: {
      assaultRifle: [],
      marksmanRifle: [],
      submachineGun: [],
      shotgun: [],
      explosive: [],
      energy: [],
      special: []
    },
    secondary: {
      pistol: [],
      melee: [],
      special: []
    },
    throwable: {
      standard: [],
      special: []
    },
    support: []
  };

  const lines = html.split('\n');
  let currentCategory = 'primary';
  let currentSubcategory = 'assaultRifle';

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];

    if (line.includes('### Assault Rifle')) {
      currentCategory = 'primary';
      currentSubcategory = 'assaultRifle';
    } else if (line.includes('### Marksman Rifle')) {
      currentCategory = 'primary';
      currentSubcategory = 'marksmanRifle';
    } else if (line.includes('### Submachine Gun')) {
      currentCategory = 'primary';
      currentSubcategory = 'submachineGun';
    } else if (line.includes('### Shotgun')) {
      currentCategory = 'primary';
      currentSubcategory = 'shotgun';
    } else if (line.includes('### Explosive')) {
      currentCategory = 'primary';
      currentSubcategory = 'explosive';
    } else if (line.includes('### Energy-Based')) {
      currentCategory = 'primary';
      currentSubcategory = 'energy';
    } else if (line.includes('### Special')) {
      if (currentCategory === 'primary') {
        currentSubcategory = 'special';
      } else if (currentCategory === 'secondary') {
        currentSubcategory = 'special';
      } else if (currentCategory === 'throwable') {
        currentSubcategory = 'special';
      }
    } else if (line.includes('### Pistol')) {
      currentCategory = 'secondary';
      currentSubcategory = 'pistol';
    } else if (line.includes('### Melee')) {
      currentCategory = 'secondary';
      currentSubcategory = 'melee';
    } else if (line.includes('### Standard')) {
      currentCategory = 'throwable';
      currentSubcategory = 'standard';
    } else if (line.includes('## Support Weapons')) {
      currentCategory = 'support';
    } else if (line.startsWith('* [![') && line.includes('](/wiki/')) {
      let nameLine = line;
      let nextLine = lines[i + 1] || '';
      
      while (nextLine.trim().startsWith('[') && nextLine.includes('](/wiki/')) {
        nameLine = nextLine;
        i++;
        nextLine = lines[i + 1] || '';
      }

      const nameMatch = nameLine.match(/\[([^\]]+)\]\(\/wiki\//);
      
      let apText = '';
      let checkLine = nextLine;
      while (checkLine.includes('Armor') || checkLine.includes('No Penetration')) {
        const apMatch = checkLine.match(/\[(Light|Medium|Heavy|Anti-Tank I|Anti-Tank II|Anti-Tank III|No Penetration|No Hitbox)\]/);
        if (apMatch) {
          apText = apText ? `${apText} / ${apMatch[1]}` : apMatch[1];
        }
        i++;
        checkLine = lines[i + 1] || '';
      }

      if (nameMatch) {
        const weapon = {
          name: nameMatch[1],
          armorPenetration: apText
        };

        if (currentCategory === 'support') {
          weapons.support.push(weapon);
        } else {
          weapons[currentCategory][currentSubcategory].push(weapon);
        }
      }
    }
  }

  return weapons;
}

function parseStratagems(html) {
  const stratagems = {
    offensive: {
      orbital: [],
      eagle: []
    },
    supply: {
      supportWeapons: [],
      backpacks: [],
      vehicles: []
    },
    defensive: {
      sentries: [],
      emplacements: []
    },
    mission: []
  };

  let currentCategory = null;
  let currentSubcategory = null;
  
  const lines = html.split('\n');
  
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    
    if (line.includes('<summary>Orbital Strikes</summary>')) {
      currentCategory = 'offensive';
      currentSubcategory = 'orbital';
    } else if (line.includes('<summary>Eagle Strikes</summary>')) {
      currentCategory = 'offensive';
      currentSubcategory = 'eagle';
    } else if (line.includes('<summary>Support Weapons</summary>')) {
      currentCategory = 'supply';
      currentSubcategory = 'supportWeapons';
    } else if (line.includes('<summary>Backpacks</summary>')) {
      currentCategory = 'supply';
      currentSubcategory = 'backpacks';
    } else if (line.includes('<summary>Vehicles</summary>')) {
      currentCategory = 'supply';
      currentSubcategory = 'vehicles';
    } else if (line.includes('<summary>Sentries</summary>')) {
      currentCategory = 'defensive';
      currentSubcategory = 'sentries';
    } else if (line.includes('<summary>Emplacements</summary>')) {
      currentCategory = 'defensive';
      currentSubcategory = 'emplacements';
    } else if (line.includes('<summary>Mission</summary>')) {
      currentCategory = 'mission';
      currentSubcategory = null;
    } else if (line.includes('<table class="wikitable') && currentCategory) {
      let j = i + 1;
      let inBody = false;
      while (j < lines.length && !lines[j].includes('</table>')) {
        if (lines[j].includes('<tbody>')) {
          inBody = true;
        } else if (inBody && lines[j].includes('<tr>') && !lines[j].includes('</tr>')) {
          let rowHtml = lines[j];
          j++;
          while (j < lines.length && !lines[j].includes('</tr>')) {
            rowHtml += lines[j];
            j++;
          }
          rowHtml += lines[j];
          
          const nameMatch = rowHtml.match(/<a href="\/wiki\/[^"]+" title="[^"]+">([^<]+)<\/a>/);
          const cooldownMatch = rowHtml.match(/<td>(\d+s)<\/td>/);
          const costMatch = rowHtml.match(/(\d+)\s*<\/span>\s*<a href="\/wiki\/Requisition_Slips"/);
          const freeMatch = rowHtml.includes('<td>Free</td>');
          const unlockMatch = rowHtml.match(/<td>(\d+)<\/td>/g);
          
          if (nameMatch) {
            let unlockLevel = '';
            if (unlockMatch && unlockMatch.length >= 5) {
              unlockLevel = unlockMatch[4].replace(/<\/?td>/g, '');
            }
            
            const stratagem = {
              name: nameMatch[1],
              cooldown: cooldownMatch ? cooldownMatch[1] : '',
              cost: costMatch ? `${costMatch[1]} 补给币` : (freeMatch ? '免费' : ''),
              unlockLevel: unlockLevel
            };

            if (currentCategory === 'mission') {
              stratagems.mission.push(stratagem);
            } else if (currentSubcategory) {
              stratagems[currentCategory][currentSubcategory].push(stratagem);
            }
          }
        }
        j++;
      }
      i = j;
    }
  }

  return stratagems;
}

function extractStratagemDetails(html) {
  const tables = parseTables(html);
  const stratagemData = {};
  
  for (let t = 0; t < tables.length; t++) {
    const table = tables[t];
    if (table.headers.includes('Name') && table.headers.includes('Stratagem Code') && table.headers.includes('Base Cooldown')) {
      const nameIndex = table.headers.indexOf('Name');
      const codeIndex = table.headers.indexOf('Stratagem Code');
      const cooldownIndex = table.headers.indexOf('Base Cooldown');
      const costIndex = table.headers.indexOf('Cost');
      const unlockLevelIndex = table.headers.indexOf('Unlock Level');
      const sourceIndex = table.headers.indexOf('Source');
      
      for (let i = 0; i < table.rows.length; i++) {
        const row = table.rows[i];
        if (row.length <= nameIndex) continue;
        
        const nameCell = row[nameIndex];
        const nameMatch = nameCell.match(/title="([^"]+)"/);
        const name = nameMatch ? nameMatch[1] : nameCell.replace(/<[^>]*>/g, '').trim();
        
        if (!name || name.length === 0) continue;
        
        const data = {};
        
        if (codeIndex >= 0 && codeIndex < row.length) {
          data.stratagemCode = extractStratagemCode(row[codeIndex]);
        }
        
        if (cooldownIndex >= 0 && cooldownIndex < row.length) {
          data.cooldown = row[cooldownIndex].replace(/<[^>]*>/g, '').trim();
        }
        
        if (costIndex >= 0 && costIndex < row.length) {
          const costText = row[costIndex].replace(/<[^>]*>/g, '').trim();
          const costMatch = costText.match(/(\d+)/);
          if (costMatch) {
            data.cost = costMatch[1] + ' 补给币';
          } else if (costText === 'Free') {
            data.cost = '免费';
          }
        }
        
        if (unlockLevelIndex >= 0 && unlockLevelIndex < row.length) {
          const level = row[unlockLevelIndex].replace(/<[^>]*>/g, '').trim();
          if (level && level !== '') {
            data.unlockLevel = parseInt(level);
          }
        }
        
        if (sourceIndex >= 0 && sourceIndex < row.length) {
          data.source = row[sourceIndex].replace(/<[^>]*>/g, '').trim();
        }
        
        stratagemData[name] = data;
      }
    }
  }
  
  return stratagemData;
}

function parseWikiData() {
  console.log('开始解析 Wiki 数据...');

  const results = {};

  try {
    console.log('解析敌人数据...');
    const enemiesHtml = fs.readFileSync(getWikiDataFilePath('enemies.html'), 'utf-8');
    const enemiesData = parseEnemies(enemiesHtml);
    writeJsonFile(getWikiDataFilePath('enemies.json'), enemiesData);
    writeJsonFile(getStatsFilePath('enemy-敌人.json'), enemiesData);
    results.enemies = enemiesData;
    console.log('敌人数据保存完成');

    console.log('解析武器数据...');
    const weaponsHtml = fs.readFileSync(getWikiDataFilePath('weapons.html'), 'utf-8');
    const weaponsData = parseWeapons(weaponsHtml);
    writeJsonFile(getWikiDataFilePath('weapons.json'), weaponsData);
    writeJsonFile(getStatsFilePath('weapon-武器.json'), weaponsData);
    results.weapons = weaponsData;
    console.log('武器数据保存完成');

    const stratagemsHtmlPath = getWikiDataFilePath('stratagems.html');
    if (fs.existsSync(stratagemsHtmlPath)) {
      console.log('解析战备数据...');
      const stratagemsHtml = fs.readFileSync(stratagemsHtmlPath, 'utf-8');
      const stratagemsData = parseStratagems(stratagemsHtml);
      writeJsonFile(getWikiDataFilePath('stratagems.json'), stratagemsData);
      writeJsonFile(getStatsFilePath('stratagem-战备.json'), stratagemsData);
      results.stratagems = stratagemsData;
      
      console.log('提取战备详细信息...');
      const stratagemDetails = extractStratagemDetails(stratagemsHtml);
      writeJsonFile(getWikiDataFilePath('stratagem-details.json'), stratagemDetails);
      console.log('战备详细信息保存完成');
    }

    console.log('\n全部数据保存完成！');

    let totalEnemies = 0;
    Object.values(results.enemies).forEach(faction => {
      faction.subfactions.forEach(subfaction => {
        totalEnemies += subfaction.enemies.length;
      });
    });

    let totalWeapons = 0;
    Object.values(results.weapons).forEach(category => {
      if (Array.isArray(category)) {
        totalWeapons += category.length;
      } else {
        Object.values(category).forEach(subcat => {
          totalWeapons += subcat.length;
        });
      }
    });

    const summaryData = {
      totalEnemies,
      totalWeapons,
      totalStratagems: results.stratagems ? (() => {
        let count = 0;
        Object.values(results.stratagems).forEach(category => {
          if (Array.isArray(category)) {
            count += category.length;
          } else {
            Object.values(category).forEach(subcat => {
              count += subcat.length;
            });
          }
        });
        return count;
      })() : 0,
      timestamp: new Date().toISOString()
    };
    writeJsonFile(getStatsFilePath('summary.json'), summaryData);

    console.log(`\n📊 数据统计：\n👾 敌人总数：${totalEnemies}\n🔫 武器总数：${totalWeapons}\n📋 战备总数：${summaryData.totalStratagems}`);

    return results;

  } catch (error) {
    console.error(`数据解析失败：${error.message}`);
    throw error;
  }
}

module.exports = {
  parseEnemies,
  parseWeapons,
  parseStratagems,
  extractStratagemDetails,
  parseWikiData,
  extractStratagemCode,
  parseTables
};