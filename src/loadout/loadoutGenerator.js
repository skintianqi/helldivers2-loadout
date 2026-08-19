const { getStatsFilePath, getZhStatsFilePath } = require('../utils/paths');
const { readJsonFile, writeMarkdownFile } = require('../utils/fileHelper');
const { convertToArrows } = require('../utils/translations');

const DEFAULT_DIFFICULTY = 'n10';

function loadData() {
  return {
    weapons: readJsonFile(getStatsFilePath('weapon-武器.json')),
    armor: readJsonFile(getStatsFilePath('armor-护甲.json')),
    stratagems: readJsonFile(getStatsFilePath('stratagem-战备.json')),
    enemies: readJsonFile(getStatsFilePath('enemy-敌人.json'))
  };
}

function getThrowableList(weapons) {
  const throwables = [];
  if (weapons.throwable) {
    for (const [subcat, items] of Object.entries(weapons.throwable)) {
      if (Array.isArray(items)) {
        for (const item of items) {
          throwables.push({
            name: item.nameZh || item.name,
            nameEn: item.name,
            armorPenetration: item.armorPenetration,
            damage: item.damage,
            description: item.description,
            type: subcat === 'standard' ? '标准' : '特殊'
          });
        }
      }
    }
  }
  return throwables;
}

function getStratagemByName(stratagems, name) {
  for (const [, category] of Object.entries(stratagems)) {
    for (const [, subcategory] of Object.entries(category)) {
      if (Array.isArray(subcategory)) {
        const found = subcategory.find(s => s.name === name || s.nameZh === name);
        if (found) return found;
      }
    }
  }
  return null;
}

function generateLoadouts(data, faction = 'terminids', difficulty = DEFAULT_DIFFICULTY) {
  const weapons = data.weapons;
  const stratagems = data.stratagems;

  const loadouts = [];

  loadouts.push({
    name: '火焰风暴',
    description: '利用火焰武器快速清理虫群，适合新手玩家',
    difficulty: difficulty,
    mainWeapon: {
      name: 'FLAM-66 Torcher',
      nameZh: 'FLAM-66 火炬手',
      reason: '大面积燃烧伤害，克制终结族弱点'
    },
    secondaryWeapon: {
      name: 'P-2 Peacemaker',
      nameZh: 'P-2 和平使者',
      reason: '射速快，应急补刀'
    },
    throwable: {
      name: 'G-10 Incendiary',
      nameZh: 'G-10 燃烧手雷',
      reason: '燃烧伤害，配合火焰武器'
    },
    armor: {
      name: 'SC-37 Legionnaire Armor',
      nameZh: 'SC-37 军团护甲',
      reason: '弹药容量+10%，续航更强'
    },
    stratagems: [
      {
        name: 'Eagle Napalm Airstrike',
        nameZh: '飞鹰凝固汽油弹空袭',
        code: convertToArrows(getStratagemByName(stratagems, 'Eagle Napalm Airstrike')?.stratagemCode),
        reason: '快速燃烧区域'
      },
      {
        name: 'GR-8 Recoilless Rifle',
        nameZh: 'GR-8 无后坐力步枪',
        code: convertToArrows(getStratagemByName(stratagems, 'GR-8 Recoilless Rifle')?.stratagemCode),
        reason: '反坦克武器，应对冲锋者和泰坦'
      },
      {
        name: 'Orbital Precision Strike',
        nameZh: '轨道精确打击',
        code: convertToArrows(getStratagemByName(stratagems, 'Orbital Precision Strike')?.stratagemCode),
        reason: '免费，精准击杀精英'
      },
      {
        name: 'B-1 Supply Pack',
        nameZh: 'B-1 补给背包',
        code: convertToArrows(getStratagemByName(stratagems, 'B-1 Supply Pack')?.stratagemCode),
        reason: '团队弹药补给'
      }
    ]
  });

  loadouts.push({
    name: '弹幕压制',
    description: '高射速武器压制虫群，配合范围空袭快速清场',
    difficulty: difficulty,
    mainWeapon: {
      name: 'StA-52 Assault Rifle',
      nameZh: 'StA-52 突击步枪',
      reason: '850rpm高射速，50发弹匣，压制效果极佳'
    },
    secondaryWeapon: {
      name: 'P-19 Redeemer',
      nameZh: 'P-19 救赎者',
      reason: '90伤害，高单发伤害应急'
    },
    throwable: {
      name: 'G-6 Frag',
      nameZh: 'G-6 破片手雷',
      reason: '爆炸伤害，清理集群'
    },
    armor: {
      name: 'SA-88 Speed Demon',
      nameZh: 'SA-88 速度恶魔',
      reason: '移动速度+15%，灵活走位'
    },
    stratagems: [
      {
        name: 'Eagle Strafing Run',
        nameZh: '飞鹰扫射',
        code: convertToArrows(getStratagemByName(stratagems, 'Eagle Strafing Run')?.stratagemCode),
        reason: '15秒冷却，快速压制'
      },
      {
        name: 'FAF-14 Spear',
        nameZh: 'FAF-14 长矛',
        code: convertToArrows(getStratagemByName(stratagems, 'FAF-14 Spear')?.stratagemCode),
        reason: '反坦克飞弹，高伤害穿甲'
      },
      {
        name: 'SH-20 Ballistic Shield Backpack',
        nameZh: 'SH-20 弹道护盾背包',
        code: convertToArrows(getStratagemByName(stratagems, 'SH-20 Ballistic Shield Backpack')?.stratagemCode),
        reason: '推进时保护自己'
      },
      {
        name: 'MG-43 Machine Gun',
        nameZh: 'MG-43 机枪',
        code: convertToArrows(getStratagemByName(stratagems, 'MG-43 Machine Gun')?.stratagemCode),
        reason: '据点防御'
      }
    ]
  });

  loadouts.push({
    name: '爆炸清场',
    description: '爆炸伤害兼顾虫群和精英，适合面对大型虫巢',
    difficulty: difficulty,
    mainWeapon: {
      name: 'CB-9 Exploding Crossbow',
      nameZh: 'CB-9 爆炸弩',
      reason: '300爆炸伤害，中型穿甲，AOE清场'
    },
    secondaryWeapon: {
      name: 'P-4 Senator',
      nameZh: 'P-4 参议员',
      reason: '150伤害，重型穿甲，应对精英'
    },
    throwable: {
      name: 'TED-63 Dynamite',
      nameZh: 'TED-63 炸药',
      reason: '重型穿甲，高伤害爆炸'
    },
    armor: {
      name: 'MA-45 Heavy Infantry',
      nameZh: 'MA-45 重型步兵',
      reason: '爆炸抗性+15%，减少自伤'
    },
    stratagems: [
      {
        name: 'Orbital 120mm HE Barrage',
        nameZh: '轨道120mm高爆弹幕',
        code: convertToArrows(getStratagemByName(stratagems, 'Orbital 120mm HE Barrage')?.stratagemCode),
        reason: '大范围爆炸'
      },
      {
        name: 'RS-422 Railgun',
        nameZh: 'RS-422 电磁炮',
        code: convertToArrows(getStratagemByName(stratagems, 'RS-422 Railgun')?.stratagemCode),
        reason: '反坦克电磁炮，一击必杀重型单位'
      },
      {
        name: 'Orbital Precision Strike',
        nameZh: '轨道精确打击',
        code: convertToArrows(getStratagemByName(stratagems, 'Orbital Precision Strike')?.stratagemCode),
        reason: '免费，精准击杀精英'
      },
      {
        name: 'B-1 Supply Pack',
        nameZh: 'B-1 补给背包',
        code: convertToArrows(getStratagemByName(stratagems, 'B-1 Supply Pack')?.stratagemCode),
        reason: '保证弹药续航'
      }
    ]
  });

  loadouts.push({
    name: '激光收割',
    description: '无后座力激光武器，精准高效清理',
    difficulty: difficulty,
    mainWeapon: {
      name: 'LAS-5 Scythe',
      nameZh: 'LAS-5 镰刀',
      reason: '0后座力，800rpm高射速，40发弹匣'
    },
    secondaryWeapon: {
      name: 'P-113 Verdict',
      nameZh: 'P-113 裁决',
      reason: '中型穿甲，75伤害'
    },
    throwable: {
      name: 'G-13 Incendiary Impact',
      nameZh: 'G-13 燃烧冲击手雷',
      reason: '冲击触发燃烧，精准打击'
    },
    armor: {
      name: 'MC-20 Commando',
      nameZh: 'MC-20 突击队员',
      reason: '暴击伤害+15%，提升输出'
    },
    stratagems: [
      {
        name: 'LAS-98 Laser Cannon',
        nameZh: 'LAS-98 激光大炮',
        code: convertToArrows(getStratagemByName(stratagems, 'LAS-98 Laser Cannon')?.stratagemCode),
        reason: '部署式激光支援'
      },
      {
        name: 'EAT-17 Expendable Anti-Tank',
        nameZh: 'EAT-17 一次性反坦克武器',
        code: convertToArrows(getStratagemByName(stratagems, 'EAT-17 Expendable Anti-Tank')?.stratagemCode),
        reason: '便携反坦克武器，应对冲锋者'
      },
      {
        name: 'AX/LAS-5 Rover',
        nameZh: 'AX/LAS-5 漫游者',
        code: convertToArrows(getStratagemByName(stratagems, 'AX/LAS-5 Rover')?.stratagemCode),
        reason: 'AI自动攻击'
      },
      {
        name: 'B-1 Supply Pack',
        nameZh: 'B-1 补给背包',
        code: convertToArrows(getStratagemByName(stratagems, 'B-1 Supply Pack')?.stratagemCode),
        reason: '弹药补给'
      }
    ]
  });

  return loadouts;
}

function generateLoadoutMarkdown(loadouts) {
  let md = '# Helldivers 2 配装推荐指南\n\n';
  md += `> 默认难度：${DEFAULT_DIFFICULTY}\n\n`;

  for (const loadout of loadouts) {
    md += `## 🎯 ${loadout.name}\n\n`;
    md += `> ${loadout.description}\n\n`;
    md += `**难度**：${loadout.difficulty}\n\n`;

    md += '### 装备配置\n\n';
    md += '| 装备位置 | 中文名称 | 英文名称 | 推荐理由 |\n';
    md += '| :--- | :--- | :--- | :--- |\n';
    md += `| 主武器 | ${loadout.mainWeapon.nameZh} | ${loadout.mainWeapon.name} | ${loadout.mainWeapon.reason} |\n`;
    md += `| 副武器 | ${loadout.secondaryWeapon.nameZh} | ${loadout.secondaryWeapon.name} | ${loadout.secondaryWeapon.reason} |\n`;
    md += `| 投掷物 | ${loadout.throwable.nameZh} | ${loadout.throwable.name} | ${loadout.throwable.reason} |\n`;
    md += `| 护甲 | ${loadout.armor.nameZh} | ${loadout.armor.name} | ${loadout.armor.reason} |\n`;

    md += '\n### 战备配置\n\n';
    md += '| 战备名称 | 中文名称 | 激活方式 | 推荐理由 |\n';
    md += '| :--- | :--- | :--- | :--- |\n';
    for (const stratagem of loadout.stratagems) {
      md += `| ${stratagem.name} | ${stratagem.nameZh} | ${stratagem.code || '-'} | ${stratagem.reason} |\n`;
    }

    md += '\n---\n\n';
  }

  md += '## 💡 作战小贴士\n\n';
  md += '1. **优先清理远程单位**：胆汁喷吐者（酸液）和猎手（减速）是最大威胁，优先击杀\n';
  md += '2. **利用地形**：终结族无法攀爬，占领高地或利用建筑物进行防守\n';
  md += '3. **保持移动**：不要长时间停留，突袭者会从四面八方跳跃过来\n';
  md += '4. **火焰是王道**：终结族对火焰伤害有额外弱点，火焰武器是东线首选\n';
  md += '5. **注意重型单位**：n10难度下冲锋者、胆汁泰坦和穿刺者威胁极大，使用反坦克武器优先处理\n\n';

  return md;
}

function generateLoadoutGuide(difficulty = DEFAULT_DIFFICULTY) {
  console.log('🚀 开始生成配装推荐...\n');
  
  const data = loadData();
  const loadouts = generateLoadouts(data, 'terminids', difficulty);
  
  const md = generateLoadoutMarkdown(loadouts);
  writeMarkdownFile(getZhStatsFilePath('helldivers2-loadout-guide.md'), md);
  
  console.log(`\n📊 生成了 ${loadouts.length} 套配装方案`);
  console.log(`📁 输出文件：${getZhStatsFilePath('helldivers2-loadout-guide.md')}`);
  
  return loadouts;
}

module.exports = {
  generateLoadouts,
  generateLoadoutMarkdown,
  generateLoadoutGuide,
  DEFAULT_DIFFICULTY,
  loadData,
  getThrowableList,
  getStratagemByName
};