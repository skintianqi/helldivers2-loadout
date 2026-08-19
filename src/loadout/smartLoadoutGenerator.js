const { getStatsFilePath, getZhStatsFilePath } = require('../utils/paths');
const { readJsonFile, writeMarkdownFile } = require('../utils/fileHelper');
const { convertToArrows } = require('../utils/translations');
const mechanicsEngine = require('../utils/mechanicsEngine');

const DEFAULT_DIFFICULTY = 'n10';

const FACTION_NAMES = {
  'terminids': '终结族',
  'automatons': '机器人',
  'illuminate': '光能族'
};

const MISSION_TYPE_MAP = {
  'destroy': '破坏',
  'defend': '防御',
  'escort': '护送',
  'eliminate': '击杀',
  'collect': '收集'
};

function loadData() {
  return {
    weapons: readJsonFile(getStatsFilePath('weapon-武器.json')),
    armor: readJsonFile(getStatsFilePath('armor-护甲.json')),
    stratagems: readJsonFile(getStatsFilePath('stratagem-战备.json')),
    enemies: readJsonFile(getStatsFilePath('enemy-敌人.json'))
  };
}

function getAllWeapons(weaponsData) {
  const allWeapons = [];
  
  if (!weaponsData) return allWeapons;
  
  for (const [categoryKey, category] of Object.entries(weaponsData)) {
    if (categoryKey === 'throwable') continue;
    
    for (const [subcategoryKey, subcategory] of Object.entries(category)) {
      if (Array.isArray(subcategory)) {
        subcategory.forEach(weapon => {
          allWeapons.push({
            ...weapon,
            id: weapon.name || weapon.nameZh,
            damageType: inferDamageType(weapon),
            weaponType: subcategoryKey
          });
        });
      }
    }
  }
  
  return allWeapons;
}

function inferDamageType(weapon) {
  const name = (weapon.nameEn || weapon.name || '').toLowerCase();
  const traits = (weapon.traits || []).map(t => t.toLowerCase());
  
  if (traits.includes('incendiary') || name.includes('flam') || name.includes('napalm')) {
    return 'fire';
  }
  if (traits.includes('explosive') || name.includes('explod') || name.includes('frag')) {
    return 'explosion';
  }
  if (traits.includes('arc') || name.includes('arc') || name.includes('tesla')) {
    return 'arc';
  }
  if (traits.includes('plasma') || name.includes('plasma')) {
    return 'plasma';
  }
  if (traits.includes('acid') || name.includes('acid') || name.includes('corrosive')) {
    return 'acid';
  }
  if (traits.includes('gas') || name.includes('gas') || name.includes('toxic')) {
    return 'gas';
  }
  if (traits.includes('laser') || name.includes('laser') || name.includes('scythe')) {
    return 'continuousLaser';
  }
  if (traits.includes('melee') || name.includes('melee')) {
    return 'melee';
  }
  if (traits.includes('impact') || name.includes('impact')) {
    return 'impact';
  }
  
  return 'ballistic';
}

function getFactionWeaponScore(weapon, faction, missionType, difficulty) {
  const config = {
    faction: faction,
    missionType: missionType,
    difficulty: difficulty
  };
  
  const score = mechanicsEngine.calculateWeaponScoreWithMechanics(weapon, config);
  return score;
}

function findBestWeaponsForFaction(allWeapons, faction, missionType, difficulty, limit = 5) {
  const scoredWeapons = allWeapons.map(weapon => {
    const score = getFactionWeaponScore(weapon, faction, missionType, difficulty);
    return {
      ...weapon,
      score: score.total,
      scoreBreakdown: score.breakdown,
      recommendations: score.recommendations
    };
  });
  
  return scoredWeapons
    .sort((a, b) => b.score - a.score)
    .slice(0, limit);
}

function generateTacticalLoadout(data, faction, difficulty, missionType) {
  const config = {
    faction,
    missionType,
    difficulty,
    teamSize: 4
  };
  
  const briefing = mechanicsEngine.generateTacticalBriefing(config);
  const allWeapons = getAllWeapons(data.weapons);
  
  const primaryWeapons = findBestWeaponsForFaction(
    allWeapons, faction, missionType, difficulty, 4
  );
  
  const loadout = {
    name: `${FACTION_NAMES[faction]} - ${MISSION_TYPE_MAP[missionType]}战术配置`,
    tacticalBriefing: briefing,
    primaryWeapons: primaryWeapons.map(w => ({
      name: w.nameEn || w.name,
      nameZh: w.nameZh || w.name,
      damage: w.damage,
      armorPenetration: w.armorPenetration,
      score: w.score,
      scoreBreakdown: w.scoreBreakdown,
      recommendations: w.recommendations
    })),
    recommendedStratagems: briefing?.missionAnalysis?.flow ? [
      { type: '攻击型', priority: 'high', desc: '优先选择攻击型战备' },
      { type: '支援型', priority: 'medium', desc: '保持弹药和生命补给' },
      { type: '防御型', priority: 'medium', desc: '根据任务需求配置' }
    ] : [],
    keyWarnings: briefing?.keyWarnings || [],
    spawnInfo: briefing?.spawnAnalysis || {},
    enemyAnalysis: briefing?.enemyAnalysis || {}
  };
  
  return loadout;
}

function generateLoadoutsWithEngine(data, faction = 'terminids', difficulty = DEFAULT_DIFFICULTY) {
  const loadouts = [];
  const missionTypes = ['destroy', 'defend', 'eliminate'];
  
  for (const missionType of missionTypes) {
    const loadout = generateTacticalLoadout(data, faction, difficulty, missionType);
    loadouts.push(loadout);
  }
  
  return loadouts;
}

function generateMechanicsReport() {
  const summary = mechanicsEngine.getMechanicSummary();
  
  return {
    title: 'Helldivers 2 深度机制分析报告',
    generatedAt: new Date().toISOString(),
    mechanicsVersion: summary?.version,
    systems: summary?.systems || [],
    damageTypes: summary?.damageTypes || [],
    factions: summary?.factions || [],
    spawnSystem: summary?.spawnSystem || {},
    missionTypes: summary?.missionTypes || [],
    difficultyLevels: summary?.difficultyLevels || [],
    report: {
      damageAnalysis: '游戏包含11种伤害类型，每种类型有独特的机制和交互效果',
      factionWeaknesses: '每个阵营都有明确的弱点和抗性，需要针对性选择武器',
      spawnMechanics: '敌人根据玩家位置、距离、任务进度等因素动态生成',
      tacticalSystem: '支持5种任务类型的战术规划，涵盖从破坏到护送的多种场景'
    }
  };
}

function generateLoadoutMarkdownWithEngine(loadouts) {
  let md = '# Helldivers 2 智能配装推荐指南（基于机制引擎）\n\n';
  md += '> 本指南由机制推理引擎动态生成，基于深度游戏数据和战术分析\n\n';
  
  for (const loadout of loadouts) {
    md += `## 🎯 ${loadout.name}\n\n`;
    
    if (loadout.tacticalBriefing) {
      md += `### 📋 战术简报\n\n`;
      md += `**任务目标**：${loadout.tacticalBriefing.missionAnalysis?.goal || 'N/A'}\n\n`;
      
      if (loadout.tacticalBriefing.enemyAnalysis) {
        md += `**敌方分析**：\n\n`;
        md += `- 主要弱点：${loadout.tacticalBriefing.enemyAnalysis.primaryWeaknesses?.join('、') || 'N/A'}\n`;
        md += `- 抗性：${loadout.tacticalBriefing.enemyAnalysis.resistances?.join('、') || 'N/A'}\n\n`;
      }
      
      if (loadout.tacticalBriefing.keyWarnings?.length) {
        md += `**⚠️ 关键警告**：\n\n`;
        loadout.tacticalBriefing.keyWarnings.forEach(w => {
          md += `- ${w}\n`;
        });
        md += '\n';
      }
    }
    
    md += `### 🔫 推荐武器（按机制评分排序）\n\n`;
    md += '| 排名 | 武器名称 | 伤害 | 穿甲 | 机制得分 | 推荐理由 |\n';
    md += '| :---: | :--- | ---: | :---: | ---: | :--- |\n';
    
    loadout.primaryWeapons.forEach((w, i) => {
      md += `| ${i + 1} | ${w.nameZh} | ${w.damage || '-'} | ${w.armorPenetration || '-'} | **${w.score}** | ${w.recommendations?.join('; ') || '-'}`;
      md += '\n';
    });
    
    md += '\n';
    
    if (loadout.keyWarnings?.length) {
      md += `### ⚠️ 注意事项\n\n`;
      loadout.keyWarnings.forEach(w => {
        md += `- ${w}\n`;
      });
      md += '\n';
    }
    
    if (loadout.spawnInfo?.averageInterval) {
      md += `### 👹 敌人生成分析\n\n`;
      md += `- 平均生成间隔：${loadout.spawnInfo.averageInterval}\n`;
      md += `- 难度系数：${loadout.spawnInfo.difficultyMultiplier}x\n\n`;
    }
    
    md += '---\n\n';
  }
  
  md += '## 💡 机制引擎说明\n\n';
  md += '本配装推荐基于以下机制数据动态计算：\n\n';
  md += '1. **伤害系统**：伤害类型、护甲穿透、阵营弱点、状态效果\n';
  md += '2. **生成机制**：巡逻队规则、玩家数系数、距离影响\n';
  md += '3. **协同系统**：武器协同、战备协同、环境匹配\n';
  md += '4. **战术情报**：任务类型策略、难度缩放、推荐路线\n';
  
  return md;
}

function generateSmartLoadoutGuide(difficulty = DEFAULT_DIFFICULTY, faction = 'terminids') {
  console.log('🚀 使用机制引擎生成智能配装推荐...\n');
  
  const data = loadData();
  const loadouts = generateLoadoutsWithEngine(data, faction, difficulty);
  const mechanicsReport = generateMechanicsReport();
  
  let md = generateLoadoutMarkdownWithEngine(loadouts);
  
  md += `\n## 📊 深度机制数据概览\n\n`;
  md += `- 机制版本：${mechanicsReport.mechanicsVersion || 'N/A'}\n`;
  md += `- 伤害类型：${mechanicsReport.damageTypes?.length || 0}种\n`;
  md += `- 支持阵营：${mechanicsReport.factions?.join('、') || 'N/A'}\n`;
  md += `- 任务类型：${mechanicsReport.missionTypes?.join('、') || 'N/A'}\n`;
  md += `- 难度级别：${mechanicsReport.difficultyLevels?.join('、') || 'N/A'}\n`;
  
  writeMarkdownFile(getZhStatsFilePath('helldivers2-smart-loadout-guide.md'), md);
  
  console.log(`\n📊 生成了 ${loadouts.length} 套基于机制的智能配装方案`);
  console.log(`📁 输出文件：${getZhStatsFilePath('helldivers2-smart-loadout-guide.md')}`);
  console.log(`🔧 使用机制引擎：${mechanicsReport.mechanicsVersion || 'v2.0.0'}`);
  
  return { loadouts, mechanicsReport };
}

function testMechanicsEngine() {
  console.log('🧪 测试机制引擎...\n');
  
  const tests = [];
  
  const testDamage = mechanicsEngine.calculateEffectiveDamage({
    baseDamage: 100,
    damageType: 'fire',
    weaponAP: 2,
    enemyAV: 1,
    faction: 'terminids',
    range: 'optimal'
  });
  
  tests.push({
    name: '火焰武器对终结族伤害计算',
    input: 'baseDamage=100, AP=2, AV=1, faction=terminids',
    output: testDamage.effectiveDamage,
    expected: '>=150 (终结族对火焰150%加成)',
    pass: testDamage.effectiveDamage >= 150
  });
  
  const testSpawn = mechanicsEngine.getSpawnInterval('terminids', 4, 100, 'helldive');
  tests.push({
    name: '敌人生成间隔计算',
    input: 'faction=terminids, players=4, distance=100m, difficulty=helldive',
    output: testSpawn.finalInterval,
    expected: '<= 10秒 (高难度更快)',
    pass: testSpawn.finalInterval <= 10
  });
  
  const testBriefing = mechanicsEngine.generateTacticalBriefing({
    faction: 'automatons',
    missionType: 'eliminate',
    difficulty: 'challenging',
    teamSize: 4
  });
  
  tests.push({
    name: '战术简报生成',
    input: 'faction=automatons, missionType=eliminate',
    output: testBriefing?.enemyAnalysis?.nameZh,
    expected: '机器人',
    pass: testBriefing?.enemyAnalysis?.nameZh === '机器人'
  });
  
  const testScore = mechanicsEngine.calculateWeaponScoreWithMechanics(
    { damageType: 'arc', armorPenetration: 'heavy', damage: 200, fireRate: 600 },
    { faction: 'automatons', missionType: 'destroy', difficulty: 'hard' }
  );
  
  tests.push({
    name: '武器综合评分',
    input: '电弧+重型穿甲 vs 机器人',
    output: testScore.total,
    expected: '>= 50 (电弧对机器人高效)',
    pass: testScore.total >= 50
  });
  
  console.log('\n📋 测试结果：\n');
  
  let passed = 0;
  tests.forEach((test, i) => {
    const status = test.pass ? '✅' : '❌';
    console.log(`${status} 测试${i + 1}: ${test.name}`);
    console.log(`   输入: ${test.input}`);
    console.log(`   输出: ${test.output}`);
    console.log(`   预期: ${test.expected}`);
    console.log();
    if (test.pass) passed++;
  });
  
  console.log(`\n📊 通过: ${passed}/${tests.length}`);
  
  return { tests, passed, total: tests.length };
}

module.exports = {
  generateLoadoutsWithEngine,
  generateSmartLoadoutGuide,
  testMechanicsEngine,
  generateTacticalLoadout,
  DEFAULT_DIFFICULTY,
  FACTION_NAMES,
  MISSION_TYPE_MAP
};