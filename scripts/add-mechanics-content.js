const fs = require('fs');
const path = require('path');

const filePath = path.join(__dirname, '../stats/mechanics-机制.json');
const data = JSON.parse(fs.readFileSync(filePath, 'utf8'));

const detailedContent = {
  'Damage': {
    name: 'Damage',
    nameZh: '伤害',
    wikiContent: '伤害类型：Acid（酸液）、Arc（电弧）、Ballistic（弹道）、Explosion（爆炸）、Fire（火焰）、Impact（冲击）、Continuous Laser（持续激光）、Melee（近战）、Gas（气体）。伤害计算：敌人部位伤害、百分比伤害、护甲穿透（AP/AV）、过穿（Cleave）、持久伤害（Durable）、爆炸伤害、结构拆除阈值。护甲穿透与护甲表：各敌人部位与武器的AP/AV匹配关系。伤害比较表与DoT/元素乘区等核心机制。',
    wikiContentZh: '伤害类型：酸液、电弧、弹道、爆炸、火焰、冲击、持续激光、近战、气体。伤害计算：敌人部位伤害、百分比伤害、护甲穿透（AP/AV）、过穿、持久伤害、爆炸伤害、结构拆除阈值。护甲穿透与护甲表：各敌人部位与武器的AP/AV匹配关系。伤害比较表与DoT/元素乘区等核心机制。',
    damageTypes: [
      { name: 'Acid', nameZh: '酸液', description: '腐蚀伤害，可穿透护甲' },
      { name: 'Arc', nameZh: '电弧', description: '电属性伤害，可连锁攻击' },
      { name: 'Ballistic', nameZh: '弹道', description: '常规子弹伤害' },
      { name: 'Explosion', nameZh: '爆炸', description: '范围伤害' },
      { name: 'Fire', nameZh: '火焰', description: '燃烧伤害，造成持续伤害' },
      { name: 'Impact', nameZh: '冲击', description: '冲击伤害，可击退敌人' },
      { name: 'Continuous Laser', nameZh: '持续激光', description: '激光持续伤害' },
      { name: 'Melee', nameZh: '近战', description: '近距离攻击伤害' },
      { name: 'Gas', nameZh: '气体', description: '毒气伤害，造成持续伤害' }
    ]
  },
  'Difficulty': {
    name: 'Difficulty',
    nameZh: '难度',
    wikiContent: '10个难度等级：Trivial（简单）、Easy（普通）、Medium（中等）、Hard（困难）、Challenging（挑战）、Helldive（地狱潜水员）、Super Helldive（超级地狱潜水员）等。各难度奖励倍率：Medal（勋章）、Requisition（补给币）、XP（经验）。敌人与出点变化、新敌人/新结构/新主目标/新副目标解锁，以及地图大小、操作修饰符、样本稀有度等数值信息。',
    wikiContentZh: '10个难度等级：简单、普通、中等、困难、挑战、地狱潜水员、超级地狱潜水员等。各难度奖励倍率：勋章、补给币、经验。敌人与出点变化、新敌人/新结构/新主目标/新副目标解锁，以及地图大小、操作修饰符、样本稀有度等数值信息。',
    difficultyLevels: [
      { level: 'Trivial', levelZh: '简单', description: '适合新手入门' },
      { level: 'Easy', levelZh: '普通', description: '标准游戏体验' },
      { level: 'Medium', levelZh: '中等', description: '需要团队协作' },
      { level: 'Hard', levelZh: '困难', description: '敌人数量增加' },
      { level: 'Challenging', levelZh: '挑战', description: '敌人强度显著提升' },
      { level: 'Helldive', levelZh: '地狱潜水员', description: '高难度挑战' },
      { level: 'Super Helldive', levelZh: '超级地狱潜水员', description: '最高难度' }
    ]
  },
  'Spawn Mechanics': {
    name: 'Spawn Mechanics',
    nameZh: '生成机制',
    wikiContent: '敌人生成类型：静态生成（敌人在据点/目标点固定出现）、增援生成（运输机/虫洞裂口出现）、生成器生成（巢穴/制造机持续生成，未被发现时静止）、巡逻队生成（核心机制）。巡逻队生成规则：生成距离玩家75-150米，每队玩家（>75米分离视为独立小队）单独生成巡逻队；基线生成间隔随玩家数减少（2人×0.833，3人×0.75），不同难度/阵营基线不同；与据点/目标/撤离点距离影响生成，完成主要目标/摧毁据点/靠近目标会增加生成速率；多因素相乘叠加。增援机制：玩家死亡消耗复活点数会增加当前生成池；触发运输机/虫洞裂口可能延迟下一次巡逻队生成（最多延迟基线1/6）。虫洞裂口：属于增援生成的一种，触发可能延迟巡逻队生成；裂口生成敌人不受巡逻队规则影响，独立生成。关键数值：安全泡泡75米、巡逻生成距离125米（波动90-140米）、区域影响150米半径、撤离点影响250米半径、主要目标完成生成速率×0.75、摧毁所有据点生成速率×0.8、区域影响内最高生成速率+50%。',
    wikiContentZh: '敌人生成类型：静态生成（敌人在据点/目标点固定出现）、增援生成（运输机/虫洞裂口出现）、生成器生成（巢穴/制造机持续生成，未被发现时静止）、巡逻队生成（核心机制）。巡逻队生成规则：生成距离玩家75-150米，每队玩家（>75米分离视为独立小队）单独生成巡逻队；基线生成间隔随玩家数减少（2人×0.833，3人×0.75），不同难度/阵营基线不同；与据点/目标/撤离点距离影响生成，完成主要目标/摧毁据点/靠近目标会增加生成速率；多因素相乘叠加。增援机制：玩家死亡消耗复活点数会增加当前生成池；触发运输机/虫洞裂口可能延迟下一次巡逻队生成（最多延迟基线1/6）。虫洞裂口：属于增援生成的一种，触发可能延迟巡逻队生成；裂口生成敌人不受巡逻队规则影响，独立生成。关键数值：安全泡泡75米、巡逻生成距离125米（波动90-140米）、区域影响150米半径、撤离点影响250米半径、主要目标完成生成速率×0.75、摧毁所有据点生成速率×0.8、区域影响内最高生成速率+50%。',
    spawnTypes: [
      { type: 'Static Spawn', typeZh: '静态生成', description: '敌人在据点/目标点固定出现' },
      { type: 'Reinforcement Spawn', typeZh: '增援生成', description: '运输机/虫洞裂口出现' },
      { type: 'Generator Spawn', typeZh: '生成器生成', description: '巢穴/制造机持续生成' },
      { type: 'Patrol Spawn', typeZh: '巡逻队生成', description: '核心机制，根据距离和条件生成' }
    ]
  },
  'Effects': {
    name: 'Effects',
    nameZh: '效果',
    wikiContent: '武器实验/军械库增强：额外标准战技，纯加成不替换现有装备。民主空间站效果：鹰风暴（200米半径，进入目标区不触发，冷却持续，防御任务暂停）、轨道封锁（无法结束进行中的防御任务）、重型弹药分发（加速所有战役进度，外骨骼冷却减少）。环境条件：酸雨（降低双方护甲）、暴风雪（降低移动/视野）、极寒（降低射速/延迟武器过热）、火龙卷（高伤害）、酷热（加速耐力消耗/武器过热）、离子风暴（间歇禁用战技）、流星雨（高伤害）、暴雨（降低视野）、沙尘暴（降低移动/视野）、浓雾（轻微降低视野）、地震（眩晕）、火山活动（火山喷发）、迷雾（降低后勤：提取时间+20-40秒、鹰返回时间+20-30%、弹药补给-20%）。作战修饰符：复杂战技绘图（战技呼叫时间+50%）、轨道波动（战技冷却+25%）、情报不足（隐藏目标位置）、平民与SEAF在区域内（都会出现）、终结者军团（大气孢子、游荡尖叫者）、机械军团（炮艇巡逻）、光晕（利维坦封锁）。敌人力量：各阵营特殊亚种（掠食者/rupture/孢子爆发终结者、喷气突击队、焚烧军团、赛博格、吸收者等）。其他效果：护甲被动（独特玩家能力）、助推器（全队buff）、物理条件（战场负面效果）。',
    wikiContentZh: '武器实验/军械库增强：额外标准战技，纯加成不替换现有装备。民主空间站效果：鹰风暴（200米半径，进入目标区不触发，冷却持续，防御任务暂停）、轨道封锁（无法结束进行中的防御任务）、重型弹药分发（加速所有战役进度，外骨骼冷却减少）。环境条件：酸雨（降低双方护甲）、暴风雪（降低移动/视野）、极寒（降低射速/延迟武器过热）、火龙卷（高伤害）、酷热（加速耐力消耗/武器过热）、离子风暴（间歇禁用战技）、流星雨（高伤害）、暴雨（降低视野）、沙尘暴（降低移动/视野）、浓雾（轻微降低视野）、地震（眩晕）、火山活动（火山喷发）、迷雾（降低后勤：提取时间+20-40秒、鹰返回时间+20-30%、弹药补给-20%）。作战修饰符：复杂战技绘图（战技呼叫时间+50%）、轨道波动（战技冷却+25%）、情报不足（隐藏目标位置）、平民与SEAF在区域内（都会出现）、终结者军团（大气孢子、游荡尖叫者）、机械军团（炮艇巡逻）、光晕（利维坦封锁）。敌人力量：各阵营特殊亚种（掠食者/rupture/孢子爆发终结者、喷气突击队、焚烧军团、赛博格、吸收者等）。其他效果：护甲被动（独特玩家能力）、助推器（全队buff）、物理条件（战场负面效果）。',
    effectCategories: [
      { category: 'Weapon Experiments', categoryZh: '武器实验', description: '额外标准战技' },
      { category: 'Democracy Station', categoryZh: '民主空间站', description: '鹰风暴、轨道封锁、重型弹药分发' },
      { category: 'Environmental Conditions', categoryZh: '环境条件', description: '酸雨、暴风雪、极寒等' },
      { category: 'Operation Modifiers', categoryZh: '作战修饰符', description: '复杂战技绘图、轨道波动等' },
      { category: 'Enemy Forces', categoryZh: '敌人力量', description: '各阵营特殊亚种' },
      { category: 'Other Effects', categoryZh: '其他效果', description: '护甲被动、助推器、物理条件' }
    ]
  },
  'Status Effects': {
    name: 'Status Effects',
    nameZh: '状态效果',
    wikiContent: '击退与布娃娃：敌人被击退/打断动作，不同敌人需要不同击退力；玩家被10+击退力眩晕，25+布娃娃化，Rock Solid被动减少30%击退。酸液溅射：减速，可能持续伤害，持续4秒，由终结者敌人造成。流血：对玩家持续伤害，来自胸部受伤、尖刺植物、带刺铁丝网。火焰：持续伤害，3秒，由火焰武器/战技/敌人造成，对大型敌人伤害更高。燃烧重型：额外火焰DPS，来自鹰式汽油弹空袭、轨道汽油弹覆盖、消耗性汽油弹。气体：持续伤害，对主要健康池，分为Mk1（6秒）和Mk2（10秒）。气体困惑：敌人随机移动/攻击，玩家视野干扰，Mk1持续5秒，Mk2持续9秒。眩晕：敌人无法移动/攻击，玩家减速，分为小型（1.5秒）、中型（3秒）、大型（5秒）、巨大（10秒）、EMS眩晕（特殊云）。',
    wikiContentZh: '击退与布娃娃：敌人被击退/打断动作，不同敌人需要不同击退力；玩家被10+击退力眩晕，25+布娃娃化，Rock Solid被动减少30%击退。酸液溅射：减速，可能持续伤害，持续4秒，由终结者敌人造成。流血：对玩家持续伤害，来自胸部受伤、尖刺植物、带刺铁丝网。火焰：持续伤害，3秒，由火焰武器/战技/敌人造成，对大型敌人伤害更高。燃烧重型：额外火焰DPS，来自鹰式汽油弹空袭、轨道汽油弹覆盖、消耗性汽油弹。气体：持续伤害，对主要健康池，分为Mk1（6秒）和Mk2（10秒）。气体困惑：敌人随机移动/攻击，玩家视野干扰，Mk1持续5秒，Mk2持续9秒。眩晕：敌人无法移动/攻击，玩家减速，分为小型（1.5秒）、中型（3秒）、大型（5秒）、巨大（10秒）、EMS眩晕（特殊云）。',
    statusEffects: [
      { effect: 'Knockback & Ragdoll', effectZh: '击退与布娃娃', duration: '玩家10+击退力眩晕，25+布娃娃化' },
      { effect: 'Acid Splash', effectZh: '酸液溅射', duration: '4秒，减速+持续伤害' },
      { effect: 'Bleeding', effectZh: '流血', duration: '持续伤害' },
      { effect: 'Fire', effectZh: '火焰', duration: '3秒，持续伤害' },
      { effect: 'Incendiary Heavy', effectZh: '燃烧重型', duration: '额外火焰DPS' },
      { effect: 'Gas', effectZh: '气体', duration: 'Mk1 6秒，Mk2 10秒' },
      { effect: 'Gas Confusion', effectZh: '气体困惑', duration: 'Mk1 5秒，Mk2 9秒' },
      { effect: 'Stun', effectZh: '眩晕', duration: '小型1.5秒，中型3秒，大型5秒，巨大10秒' }
    ]
  },
  'Stealth': {
    name: 'Stealth',
    nameZh: '潜行',
    wikiContent: '检测机制：敌人通过声音→视线探测，存在Suspicion（怀疑）/Alert（警觉）/Engaged（交战）三档敌意状态，不同敌人类型探测距离和听觉范围不同，夜间/暴风雪/浓雾等环境会影响探测距离。潜行技巧：利用匍匐降低被发现概率、利用敌人巡逻路径规避、优先击杀能呼叫增援的单位、被警觉后使用烟雾/诱饵/哨戒炮等工具制造混乱并撤退。',
    wikiContentZh: '检测机制：敌人通过声音→视线探测，存在怀疑/警觉/交战三档敌意状态，不同敌人类型探测距离和听觉范围不同，夜间/暴风雪/浓雾等环境会影响探测距离。潜行技巧：利用匍匐降低被发现概率、利用敌人巡逻路径规避、优先击杀能呼叫增援的单位、被警觉后使用烟雾/诱饵/哨戒炮等工具制造混乱并撤退。',
    detectionStates: [
      { state: 'Suspicion', stateZh: '怀疑', description: '敌人开始注意周围' },
      { state: 'Alert', stateZh: '警觉', stateZh: '敌人搜索玩家位置' },
      { state: 'Engaged', stateZh: '交战', description: '敌人发现并攻击玩家' }
    ]
  },
  'Extraction': {
    name: 'Extraction',
    nameZh: '撤离',
    wikiContent: '撤离流程：完成后在主目标区域召唤撤离信标，在信标50m范围内激活撤离终端并输入方向长码；随后进入2分钟（Complex Stratagem Plotting为3分钟）的增援等待期，期间至少一名Helldiver必须留在50m半径范围内，否则撤离将被取消；撤离飞船到达后，所有Hellpod会收缩，飞船停留直至有人登船或任务时间耗尽；登船后禁召增援，随后20秒内撤离。撤离点保护：撤离期间需持续防守50m半径范围、清理着陆区域、Pelican-1在无人登船时会提供200度前向火力覆盖（约3000发子弹，持续8-10分钟）。',
    wikiContentZh: '撤离流程：完成后在主目标区域召唤撤离信标，在信标50m范围内激活撤离终端并输入方向长码；随后进入2分钟（复杂战备绘制为3分钟）的增援等待期，期间至少一名地狱潜水员必须留在50m半径范围内，否则撤离将被取消；撤离飞船到达后，所有Hellpod会收缩，飞船停留直至有人登船或任务时间耗尽；登船后禁召增援，随后20秒内撤离。撤离点保护：撤离期间需持续防守50m半径范围、清理着陆区域、Pelican-1在无人登船时会提供200度前向火力覆盖（约3000发子弹，持续8-10分钟）。',
    extractionSteps: [
      { step: 'Summon Beacon', stepZh: '召唤信标', description: '在主目标区域召唤撤离信标' },
      { step: 'Activate Terminal', stepZh: '激活终端', description: '在信标50m范围内激活撤离终端并输入方向长码' },
      { step: 'Wait for Evac', stepZh: '等待撤离', description: '2分钟等待期，至少1人留在50m范围内' },
      { step: 'Board Ship', stepZh: '登船', description: '登船后禁召增援，20秒内撤离' }
    ]
  }
};

data.universalMechanics.items.forEach(item => {
  if (detailedContent[item.name]) {
    Object.assign(item, detailedContent[item.name]);
  }
});

data.missionRelatedMechanics.items.forEach(item => {
  if (detailedContent[item.name]) {
    Object.assign(item, detailedContent[item.name]);
  }
});

fs.writeFileSync(filePath, JSON.stringify(data, null, 2), 'utf8');

console.log('✅ 已为游戏机制添加详细内容');
