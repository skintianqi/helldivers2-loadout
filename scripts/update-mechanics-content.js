const fs = require('fs');
const path = require('path');

const filePath = path.join(__dirname, '../stats/mechanics-机制.json');
const data = JSON.parse(fs.readFileSync(filePath, 'utf8'));

const additionalContent = {
  'Achievements': {
    wikiContent: '成就总数为38个（含3个隐藏成就）。按解锁条件分为：全成就、高难度通关、任务完成、武器/装备使用、收集与资源、击杀目标、战术目标、多人协作、探索与时机、新手教程等类别。各成就有特定的解锁条件与数值要求。',
    wikiContentZh: '成就总数为38个（含3个隐藏成就）。按解锁条件分为：全成就、高难度通关、任务完成、武器/装备使用、收集与资源、击杀目标、战术目标、多人协作、探索与时机、新手教程等类别。各成就有特定的解锁条件与数值要求。',
    achievementCategories: [
      { category: 'High Difficulty', categoryZh: '高难度通关', description: '在高难度下完成任务' },
      { category: 'Mission Completion', categoryZh: '任务完成', description: '完成各种任务类型' },
      { category: 'Weapon/Equipment', categoryZh: '武器/装备使用', description: '使用特定武器或装备' },
      { category: 'Collection & Resources', categoryZh: '收集与资源', description: '收集资源或样本' },
      { category: 'Kill Targets', categoryZh: '击杀目标', description: '击杀特定敌人或数量' },
      { category: 'Tactical Objectives', categoryZh: '战术目标', description: '完成战术目标' },
      { category: 'Multiplayer', categoryZh: '多人协作', description: '与队友协作完成目标' },
      { category: 'Exploration', categoryZh: '探索与时机', description: '探索地图或把握时机' },
      { category: 'Tutorial', categoryZh: '新手教程', description: '完成新手教程' }
    ]
  },
  'Ranks': {
    wikiContent: '完成任意任务后累计经验值，每5级（50级以上每10级）提升一个军衔。经验值按所选难度进行乘数加成，难度从Trivial（+0%）到Super Helldive。低等级解锁基础武器与技能，每5/10级解锁新技能或装备槽位，每5级获得对应军衔头衔，可装备于Armory→Character。等级上限150级（版本1.000.200提升）。',
    wikiContentZh: '完成任意任务后累计经验值，每5级（50级以上每10级）提升一个军衔。经验值按所选难度进行乘数加成，难度从简单（+0%）到超级地狱潜水员。低等级解锁基础武器与技能，每5/10级解锁新技能或装备槽位，每5级获得对应军衔头衔，可装备于军械库→角色。等级上限150级（版本1.000.200提升）。',
    rankSystem: [
      { level: '1-5', levelZh: '1-5级', description: '解锁基础武器与技能' },
      { level: '5-50', levelZh: '5-50级', description: '每5级提升军衔，解锁新技能' },
      { level: '50-150', levelZh: '50-150级', description: '每10级提升军衔，解锁装备槽位' }
    ]
  },
  'The Galactic War': {
    wikiContent: '战争进度通过行星健康值（基础1,000,000，区域按类型额外增加HP）、敌对抵抗（每小时再生百分比）、影响值（任务难度与活跃玩家数加权）计算。阵营影响通过Warp Links连接与派系控制体现。玩家的任务行动会影响银河系的势力分布。',
    wikiContentZh: '战争进度通过行星健康值（基础1,000,000，区域按类型额外增加HP）、敌对抵抗（每小时再生百分比）、影响值（任务难度与活跃玩家数加权）计算。阵营影响通过Warp Links连接与派系控制体现。玩家的任务行动会影响银河系的势力分布。',
    warMechanics: [
      { mechanic: 'Planet Health', mechanicZh: '行星健康值', description: '基础1,000,000 HP，区域按类型额外增加' },
      { mechanic: 'Enemy Resistance', mechanicZh: '敌对抵抗', description: '每小时再生百分比' },
      { mechanic: 'Influence', mechanicZh: '影响值', description: '任务难度与活跃玩家数加权' },
      { mechanic: 'Warp Links', mechanicZh: '传送链接', description: '阵营连接与派系控制' }
    ]
  },
  'Environmental Hazards': {
    wikiContent: '天气效果：酸雨（降低双方护甲）、暴风雪（降低移动/视野）、极寒（降低射速/延迟武器过热）、高温（加速耐力消耗/武器过热）、雷暴（间歇禁用战技）、流星雨（高伤害）、沙尘暴（降低移动/视野）、浓雾（轻微降低视野）。自然危险：酸性花、虫矿、冰植、尖刺植物、火山植物、熔岩、火山喷发。人造危险：损坏的地狱火炸弹、油桶、叉车、汽车、自动机械地雷、铁丝网、帝制炸药。',
    wikiContentZh: '天气效果：酸雨（降低双方护甲）、暴风雪（降低移动/视野）、极寒（降低射速/延迟武器过热）、高温（加速耐力消耗/武器过热）、雷暴（间歇禁用战技）、流星雨（高伤害）、沙尘暴（降低移动/视野）、浓雾（轻微降低视野）。自然危险：酸性花、虫矿、冰植、尖刺植物、火山植物、熔岩、火山喷发。人造危险：损坏的地狱火炸弹、油桶、叉车、汽车、自动机械地雷、铁丝网、帝制炸药。',
    hazardCategories: [
      { category: 'Weather Effects', categoryZh: '天气效果', examples: '酸雨、暴风雪、极寒、高温、雷暴、流星雨、沙尘暴、浓雾' },
      { category: 'Natural Hazards', categoryZh: '自然危险', examples: '酸性花、虫矿、冰植、尖刺植物、火山植物、熔岩、火山喷发' },
      { category: 'Man-made Hazards', categoryZh: '人造危险', examples: '损坏的地狱火炸弹、油桶、叉车、汽车、自动机械地雷、铁丝网、帝制炸药' }
    ]
  }
};

data.universalMechanics.items.forEach(item => {
  if (additionalContent[item.name]) {
    Object.assign(item, additionalContent[item.name]);
  }
});

data.missionRelatedMechanics.items.forEach(item => {
  if (additionalContent[item.name]) {
    Object.assign(item, additionalContent[item.name]);
  }
});

const environmentalItems = [
  ...data.environmentalHazards.weatherEffects.items,
  ...data.environmentalHazards.naturalHazards.flora.items,
  ...data.environmentalHazards.naturalHazards.terrain.items,
  ...data.environmentalHazards.assortedHazards.items,
  ...data.environmentalHazards.automatonHazards.items
];

const hazardDescriptions = {
  'Environmental Conditions': '各种环境条件的综合描述',
  'Acid Storms': '酸雨降低双方护甲值',
  'Blizzards': '暴风雪降低移动速度和视野范围',
  'Extreme Cold': '极寒降低射速，延迟武器过热',
  'Fire Tornados': '火焰龙卷风造成高额伤害',
  'Intense Heat': '酷热加速耐力消耗和武器过热',
  'Ion Storms': '离子风暴间歇禁用战备呼叫',
  'Meteor Storms': '流星雨造成高额伤害',
  'Rainstorms': '暴雨降低视野范围',
  'Sandstorms': '沙尘暴降低移动速度和视野范围',
  'Thick Fog': '浓雾轻微降低视野范围',
  'Tremors': '地震造成眩晕效果',
  'Volcanic Activity': '火山活动造成熔岩喷发',
  'Acid Flower': '酸液花释放酸液造成持续伤害',
  'Bug Mine': '虫雷触发生爆炸伤害',
  'Ice Plant': '冰植物造成减速效果',
  'Moor Mushroom': '沼泽蘑菇释放毒气',
  'Shrub': '灌木可被摧毁获取资源',
  'Spike Plant': '尖刺植物造成流血伤害',
  'Volcano Plant': '火山植物释放火焰',
  'Lava': '熔岩造成持续伤害',
  'Lava Geyser': '熔岩喷泉周期性喷发',
  'Lava Pits': '熔岩坑造成持续伤害',
  'Cars': '车辆可被摧毁或用于撞击',
  'Damaged Hellbomb': '损坏的地狱火炸弹随时可能爆炸',
  'Exploding Barrels': '爆炸桶可被射击引爆',
  'Forklift': '叉车可被摧毁或推动',
  'Automaton Mine': '机器人地雷触发生爆炸',
  'Barbed Wire': '铁丝网造成流血伤害',
  'Despotic Explosive': '暴君炸药造成大范围爆炸'
};

environmentalItems.forEach(item => {
  item.description = hazardDescriptions[item.name] || '环境危险';
});

fs.writeFileSync(filePath, JSON.stringify(data, null, 2), 'utf8');

console.log('✅ 已更新游戏机制详细内容');
