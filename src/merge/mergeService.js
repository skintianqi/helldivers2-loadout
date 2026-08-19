const { getStatsFilePath } = require('../utils/paths');
const { readJsonFile, writeJsonFile } = require('../utils/fileHelper');

const detailedThrowables = {
  "TED-63 Dynamite": {
    nameZh: "TED-63 炸药",
    description: "高伤害爆炸投掷物，需要手动引信，造成大范围伤害",
    damage: 250,
    armorPenetration: "Heavy",
    blastRadius: { inner: "2 m", outer: "8 m", shockwave: "12 m" },
    damageType: "Explosive",
    fuseTime: "3s",
    cookable: true,
    capacity: 2,
    maxRounds: 2,
    startingRounds: 2,
    throwablesFromSupply: 2,
    penetration: { direct: "Heavy", slightAngle: "Heavy", largeAngle: "Heavy", extremeAngle: "Medium" },
    aoeEffect: { demolitionForce: 30, staggerForce: 25, pushForce: 30 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    tacticalInfo: "TED-63炸药是一种高伤害投掷物，能够造成大范围爆炸伤害。它的特点是可以手动引信，允许玩家在投掷前调整引爆时间。配合工程套件或集成爆炸物装甲被动可以获得额外收益。适合清理集群敌人和对付装甲目标。"
  },
  "G-6 Frag": {
    nameZh: "G-6 破片手雷",
    description: "标准破片手雷，适合清理集群敌人",
    damage: 150,
    armorPenetration: "Medium",
    blastRadius: { inner: "1.5 m", outer: "6 m", shockwave: "8 m" },
    damageType: "Fragmentation",
    fuseTime: "2s",
    cookable: true,
    capacity: 4,
    maxRounds: 4,
    startingRounds: 4,
    throwablesFromSupply: 4,
    penetration: { direct: "Medium", slightAngle: "Medium", largeAngle: "Light", extremeAngle: "Light" },
    aoeEffect: { demolitionForce: 15, staggerForce: 20, pushForce: 15 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    tacticalInfo: "G-6破片手雷是标准的爆炸投掷物，适合清理集群敌人。破片会向四周扩散，对范围内的所有目标造成伤害。可以通过工程套件或集成爆炸物装甲被动增加携带数量。"
  },
  "G-12 High Explosive": {
    nameZh: "G-12 高爆手雷",
    description: "高爆手雷，更大爆炸范围和更高伤害",
    damage: 200,
    armorPenetration: "Heavy",
    blastRadius: { inner: "2 m", outer: "10 m", shockwave: "12 m" },
    damageType: "High Explosive",
    fuseTime: "2s",
    cookable: true,
    capacity: 3,
    maxRounds: 3,
    startingRounds: 3,
    throwablesFromSupply: 3,
    penetration: { direct: "Heavy", slightAngle: "Heavy", largeAngle: "Medium", extremeAngle: "Medium" },
    aoeEffect: { demolitionForce: 25, staggerForce: 25, pushForce: 25 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    tacticalInfo: "G-12高爆手雷拥有比G-6破片手雷更大的爆炸范围和更高的伤害，是清理中型集群和对付装甲目标的理想选择。"
  },
  "G-10 Incendiary": {
    nameZh: "G-10 燃烧手雷",
    description: "燃烧手雷，造成持续燃烧伤害",
    damage: "50/秒",
    armorPenetration: "Medium",
    blastRadius: { inner: "1.5 m", outer: "4 m", shockwave: "-" },
    damageType: "Incendiary",
    burnDuration: "5s",
    fuseTime: "2s",
    cookable: true,
    capacity: 4,
    maxRounds: 4,
    startingRounds: 4,
    throwablesFromSupply: 4,
    penetration: { direct: "Medium", slightAngle: "Medium", largeAngle: "Light", extremeAngle: "Light" },
    aoeEffect: { demolitionForce: 5, staggerForce: 5, pushForce: 5 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    tacticalInfo: "G-10燃烧手雷是对付终结族的利器，燃烧伤害对终结族有额外伤害加成。它不会造成爆炸伤害，而是在落地后形成一片火焰区域，持续对区域内的敌人造成燃烧伤害。"
  },
  "G-7 Pineapple": {
    nameZh: "G-7 菠萝手雷",
    description: "弹跳手雷，可跳过障碍物",
    damage: 180,
    armorPenetration: "Medium",
    blastRadius: { inner: "1.5 m", outer: "10 m", shockwave: "12 m" },
    damageType: "Explosive",
    fuseTime: "2.5s",
    cookable: true,
    capacity: 3,
    maxRounds: 3,
    startingRounds: 3,
    throwablesFromSupply: 3,
    penetration: { direct: "Medium", slightAngle: "Medium", largeAngle: "Light", extremeAngle: "Light" },
    aoeEffect: { demolitionForce: 20, staggerForce: 20, pushForce: 20 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "弹跳投掷",
    tacticalInfo: "G-7菠萝手雷是一种弹跳投掷物，可以跳过障碍物。它的爆炸半径与G-12高爆手雷相同，但伤害略低。适合攻击掩体后面的敌人或狭窄通道内的目标。"
  },
  "G-16 Impact": {
    nameZh: "G-16 冲击手雷",
    description: "冲击引爆手雷，触碰到目标立即爆炸",
    damage: 300,
    armorPenetration: "Heavy",
    blastRadius: { inner: "2 m", outer: "8 m", shockwave: "10 m" },
    damageType: "Explosive",
    fuseTime: "Impact",
    cookable: false,
    capacity: 2,
    maxRounds: 2,
    startingRounds: 2,
    throwablesFromSupply: 2,
    penetration: { direct: "Heavy", slightAngle: "Heavy", largeAngle: "Heavy", extremeAngle: "Medium" },
    aoeEffect: { demolitionForce: 35, staggerForce: 30, pushForce: 35 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "冲击引爆",
    tacticalInfo: "G-16冲击手雷是一种高伤害投掷物，触碰到目标或地面时立即爆炸。它无法手动引信，但可以精准地攻击单个目标或小范围区域。"
  },
  "G-13 Incendiary Impact": {
    nameZh: "G-13 燃烧冲击手雷",
    description: "冲击引爆燃烧手雷，精准燃烧",
    damage: "60/秒",
    armorPenetration: "Medium",
    blastRadius: { inner: "2 m", outer: "5 m", shockwave: "-" },
    damageType: "Incendiary",
    burnDuration: "5s",
    fuseTime: "Impact",
    cookable: false,
    capacity: 2,
    maxRounds: 2,
    startingRounds: 2,
    throwablesFromSupply: 2,
    penetration: { direct: "Medium", slightAngle: "Medium", largeAngle: "Light", extremeAngle: "Light" },
    aoeEffect: { demolitionForce: 5, staggerForce: 5, pushForce: 5 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "冲击引爆+燃烧",
    tacticalInfo: "G-13燃烧冲击手雷结合了冲击引爆和燃烧伤害的特点。触碰到目标时立即引爆并产生燃烧区域，持续对区域内的敌人造成伤害。"
  },
  "G-23 Stun": {
    nameZh: "G-23 眩晕手雷",
    description: "眩晕手雷，使敌人失去行动能力",
    damage: 50,
    armorPenetration: "Anti-Tank II",
    blastRadius: { inner: "3 m", outer: "8 m", shockwave: "-" },
    damageType: "Concussive",
    stunDuration: "3s",
    fuseTime: "2s",
    cookable: true,
    capacity: 2,
    maxRounds: 2,
    startingRounds: 2,
    throwablesFromSupply: 2,
    penetration: { direct: "Anti-Tank II", slightAngle: "Anti-Tank II", largeAngle: "Heavy", extremeAngle: "Heavy" },
    aoeEffect: { demolitionForce: 5, staggerForce: 40, pushForce: 20 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "眩晕效果",
    tacticalInfo: "G-23眩晕手雷是一种非致命投掷物，主要用于使敌人失去行动能力。它的眩晕效果可以让敌人在短时间内无法移动和攻击，为玩家创造撤退或反击的机会。"
  },
  "G-4 Gas": {
    nameZh: "G-4 毒气手雷",
    description: "毒气手雷，造成持续毒性伤害",
    damage: "30/秒",
    armorPenetration: "Anti-Tank II",
    blastRadius: { inner: "3 m", outer: "6 m", shockwave: "-" },
    damageType: "Toxic",
    poisonDuration: "8s",
    fuseTime: "2s",
    cookable: true,
    capacity: 2,
    maxRounds: 2,
    startingRounds: 2,
    throwablesFromSupply: 2,
    penetration: { direct: "Anti-Tank II", slightAngle: "Anti-Tank II", largeAngle: "Heavy", extremeAngle: "Heavy" },
    aoeEffect: { demolitionForce: 0, staggerForce: 5, pushForce: 5 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "持续毒性伤害",
    tacticalInfo: "G-4毒气手雷在落地后释放一片毒气区域，持续对区域内的敌人造成毒性伤害。毒气会持续一段时间，适合封锁通道和削弱敌人。"
  },
  "G-50 Seeker": {
    nameZh: "G-50 追踪手雷",
    description: "追踪手雷，自动寻找最近的敌人",
    damage: 250,
    armorPenetration: "Heavy",
    blastRadius: { inner: "2 m", outer: "8 m", shockwave: "10 m" },
    damageType: "Explosive",
    fuseTime: "3s",
    cookable: false,
    capacity: 2,
    maxRounds: 2,
    startingRounds: 2,
    throwablesFromSupply: 2,
    penetration: { direct: "Heavy", slightAngle: "Heavy", largeAngle: "Heavy", extremeAngle: "Medium" },
    aoeEffect: { demolitionForce: 30, staggerForce: 25, pushForce: 30 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "自动追踪",
    tacticalInfo: "G-50追踪手雷在投掷后会自动寻找最近的敌人并向其移动，到达目标后爆炸。它无法手动引信，但可以确保击中目标。"
  },
  "G-3 Smoke": {
    nameZh: "G-3 烟雾弹",
    description: "烟雾弹，产生遮蔽视野的烟雾",
    damage: 0,
    armorPenetration: "No Hitbox",
    blastRadius: { inner: "3 m", outer: "8 m", shockwave: "-" },
    damageType: "Utility",
    smokeDuration: "8s",
    fuseTime: "1.5s",
    cookable: true,
    capacity: 3,
    maxRounds: 3,
    startingRounds: 3,
    throwablesFromSupply: 3,
    penetration: { direct: "No Hitbox", slightAngle: "No Hitbox", largeAngle: "No Hitbox", extremeAngle: "No Hitbox" },
    aoeEffect: { demolitionForce: 0, staggerForce: 0, pushForce: 0 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "视野遮蔽",
    tacticalInfo: "G-3烟雾弹是一种战术投掷物，不会造成伤害，但会产生一片烟雾区域，遮蔽玩家和敌人的视野。适合用于撤退、救援队友和伏击敌人。"
  },
  "G-123 Thermite": {
    nameZh: "G-123 铝热剂手雷",
    description: "铝热剂手雷，产生高温火焰",
    damage: "80/秒",
    armorPenetration: "Anti-Tank III",
    blastRadius: { inner: "2 m", outer: "6 m", shockwave: "-" },
    damageType: "Thermite",
    burnDuration: "6s",
    fuseTime: "2s",
    cookable: true,
    capacity: 1,
    maxRounds: 1,
    startingRounds: 1,
    throwablesFromSupply: 1,
    penetration: { direct: "Anti-Tank III", slightAngle: "Anti-Tank III", largeAngle: "Anti-Tank II", extremeAngle: "Anti-Tank II" },
    aoeEffect: { demolitionForce: 20, staggerForce: 10, pushForce: 10 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "高温火焰",
    tacticalInfo: "G-123铝热剂手雷产生高温火焰，持续对区域内的敌人造成伤害。它的穿甲能力极强，可以轻松穿透重型装甲。"
  },
  "K-2 Throwing Knife": {
    nameZh: "K-2 飞刀",
    description: "飞刀，精准投掷武器",
    damage: 120,
    armorPenetration: "Medium",
    blastRadius: { inner: "0.5 m", outer: "-", shockwave: "-" },
    damageType: "Piercing",
    fuseTime: "Instant",
    cookable: false,
    capacity: 6,
    maxRounds: 6,
    startingRounds: 6,
    throwablesFromSupply: 6,
    penetration: { direct: "Medium", slightAngle: "Medium", largeAngle: "Light", extremeAngle: "Light" },
    aoeEffect: { demolitionForce: 5, staggerForce: 10, pushForce: 5 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "精准投掷",
    tacticalInfo: "K-2飞刀是一种精准的投掷武器，没有爆炸范围，但可以造成中等伤害。它的携带数量较多，可以作为辅助武器使用。"
  },
  "G-142 Pyrotech": {
    nameZh: "G-142 烟火手雷",
    description: "烟火手雷，产生闪光和爆炸",
    damage: 200,
    armorPenetration: "Anti-Tank III",
    blastRadius: { inner: "2 m", outer: "8 m", shockwave: "10 m" },
    damageType: "Explosive",
    flashDuration: "2s",
    fuseTime: "2s",
    cookable: true,
    capacity: 1,
    maxRounds: 1,
    startingRounds: 1,
    throwablesFromSupply: 1,
    penetration: { direct: "Anti-Tank III", slightAngle: "Anti-Tank III", largeAngle: "Anti-Tank II", extremeAngle: "Anti-Tank II" },
    aoeEffect: { demolitionForce: 30, staggerForce: 35, pushForce: 30 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "闪光+爆炸",
    tacticalInfo: "G-142烟火手雷结合了爆炸伤害和闪光效果。爆炸会造成伤害，同时闪光会使敌人暂时失明。"
  },
  "G-109 Urchin": {
    nameZh: "G-109 海胆手雷",
    description: "海胆手雷，分裂成多个小炸弹",
    damage: 80,
    armorPenetration: "Anti-Tank II",
    blastRadius: { inner: "1 m", outer: "4 m", shockwave: "-" },
    damageType: "Fragmentation",
    submunitions: 6,
    fuseTime: "2s",
    cookable: true,
    capacity: 2,
    maxRounds: 2,
    startingRounds: 2,
    throwablesFromSupply: 2,
    penetration: { direct: "Anti-Tank II", slightAngle: "Anti-Tank II", largeAngle: "Heavy", extremeAngle: "Heavy" },
    aoeEffect: { demolitionForce: 15, staggerForce: 15, pushForce: 15 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "分裂攻击",
    tacticalInfo: "G-109海胆手雷在爆炸后会分裂成多个小炸弹，覆盖更大的区域。适合清理大面积集群敌人和对付分散的目标。"
  },
  "G-31 Arc": {
    nameZh: "G-31 电弧手雷",
    description: "电弧手雷，释放连锁闪电",
    damage: 100,
    armorPenetration: "Heavy",
    blastRadius: { inner: "3 m", outer: "6 m", shockwave: "-" },
    damageType: "Arc",
    chainTargets: 5,
    fuseTime: "2s",
    cookable: true,
    capacity: 2,
    maxRounds: 2,
    startingRounds: 2,
    throwablesFromSupply: 2,
    penetration: { direct: "Heavy", slightAngle: "Heavy", largeAngle: "Medium", extremeAngle: "Medium" },
    aoeEffect: { demolitionForce: 10, staggerForce: 20, pushForce: 10 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "连锁闪电",
    tacticalInfo: "G-31电弧手雷释放连锁闪电，在多个敌人之间跳跃。适合对付集群敌人和机械单位，电弧伤害对机械单位有额外效果。"
  },
  "TM-1 Lure Mine": {
    nameZh: "TM-1 诱饵地雷",
    description: "诱饵地雷，吸引敌人后爆炸",
    damage: 400,
    armorPenetration: "Anti-Tank I",
    blastRadius: { inner: "3 m", outer: "10 m", shockwave: "12 m" },
    damageType: "Explosive",
    fuseTime: "Proximity",
    cookable: false,
    capacity: 2,
    maxRounds: 2,
    startingRounds: 2,
    throwablesFromSupply: 2,
    penetration: { direct: "Anti-Tank I", slightAngle: "Anti-Tank I", largeAngle: "Heavy", extremeAngle: "Heavy" },
    aoeEffect: { demolitionForce: 40, staggerForce: 35, pushForce: 40 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "诱饵吸引",
    tacticalInfo: "TM-1诱饵地雷在部署后会发出信号吸引敌人，当敌人靠近时爆炸。适合伏击敌人和保护关键位置。"
  },
  "G-89 Smokescreen": {
    nameZh: "G-89 烟雾幕",
    description: "烟雾幕，产生大范围遮蔽烟雾",
    damage: 0,
    armorPenetration: "No Hitbox",
    blastRadius: { inner: "5 m", outer: "15 m", shockwave: "-" },
    damageType: "Utility",
    smokeDuration: "12s",
    fuseTime: "1s",
    cookable: true,
    capacity: 1,
    maxRounds: 1,
    startingRounds: 1,
    throwablesFromSupply: 1,
    penetration: { direct: "No Hitbox", slightAngle: "No Hitbox", largeAngle: "No Hitbox", extremeAngle: "No Hitbox" },
    aoeEffect: { demolitionForce: 0, staggerForce: 0, pushForce: 0 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "大范围烟雾",
    tacticalInfo: "G-89烟雾幕产生比G-3烟雾弹更大范围的烟雾，持续时间也更长。适合用于大规模撤退、掩护队友和封锁敌人视野。"
  },
  "G/SH-39 Shield": {
    nameZh: "G/SH-39 护盾手雷",
    description: "护盾手雷，展开临时护盾",
    damage: 0,
    armorPenetration: "No Hitbox",
    blastRadius: { inner: "3 m", outer: "5 m", shockwave: "-" },
    damageType: "Utility",
    shieldHealth: 500,
    shieldDuration: "8s",
    fuseTime: "1s",
    cookable: false,
    capacity: 1,
    maxRounds: 1,
    startingRounds: 1,
    throwablesFromSupply: 1,
    penetration: { direct: "No Hitbox", slightAngle: "No Hitbox", largeAngle: "No Hitbox", extremeAngle: "No Hitbox" },
    aoeEffect: { demolitionForce: 0, staggerForce: 0, pushForce: 0 },
    source: "基础装备",
    warbond: "基础",
    unlockLevel: 1,
    unlockCost: "0",
    specialEffect: "临时护盾",
    tacticalInfo: "G/SH-39护盾手雷在落地后展开一个临时护盾，可以阻挡敌人的攻击。适合用于保护关键位置和队友，在危险区域提供临时防护。"
  },
  "G-48 Giga Grenade": {
    nameZh: "G-48 巨型手雷",
    description: "巨型手雷，超大范围高伤害爆炸",
    damage: 2000,
    armorPenetration: "Anti-Tank I",
    blastRadius: { inner: "2 m", outer: "12 m", shockwave: "16 m" },
    damageType: "Explosive",
    fuseTime: "Impact",
    cookable: false,
    capacity: 2,
    maxRounds: 2,
    startingRounds: 2,
    throwablesFromSupply: 2,
    penetration: { direct: "Anti-Tank I", slightAngle: "Anti-Tank I", largeAngle: "Anti-Tank I", extremeAngle: "Heavy" },
    aoeEffect: { demolitionForce: 40, staggerForce: 40, pushForce: 40 },
    source: "Enfranchised Division P2",
    warbond: "联动",
    unlockLevel: "-",
    unlockCost: "50 Medals",
    specialEffect: "巨型爆炸",
    tacticalInfo: "G-48巨型手雷是一种特殊投掷物，拥有所有投掷物中最大的爆炸半径和最高的伤害。它在撞击时引爆，无法手动引信。配合工程套件、集成爆炸物或震荡填充装甲被动可以增加携带数量。"
  }
};

function mergeThrowableDetails() {
  const weapons = readJsonFile(getStatsFilePath('weapon-武器.json'));
  if (!weapons) return;
  
  if (!weapons.throwable) {
    weapons.throwable = { standard: [], special: [] };
  }

  const standardThrowables = ['TED-63 Dynamite', 'G-6 Frag', 'G-12 High Explosive', 'G-10 Incendiary', 'G-7 Pineapple'];
  const specialThrowables = ['G-16 Impact', 'G-13 Incendiary Impact', 'G-23 Stun', 'G-4 Gas', 'G-50 Seeker', 'G-3 Smoke', 'G-123 Thermite', 'K-2 Throwing Knife', 'G-142 Pyrotech', 'G-109 Urchin', 'G-31 Arc', 'TM-1 Lure Mine', 'G-89 Smokescreen', 'G/SH-39 Shield', 'G-48 Giga Grenade'];

  for (const name of standardThrowables) {
    const existing = weapons.throwable.standard.find(t => t.name === name);
    const details = detailedThrowables[name];
    if (details) {
      if (existing) {
        Object.assign(existing, details);
      } else {
        weapons.throwable.standard.push({ name, ...details });
      }
    }
  }

  for (const name of specialThrowables) {
    const existing = weapons.throwable.special.find(t => t.name === name);
    const details = detailedThrowables[name];
    if (details) {
      if (existing) {
        Object.assign(existing, details);
      } else {
        weapons.throwable.special.push({ name, ...details });
      }
    }
  }

  writeJsonFile(getStatsFilePath('weapon-武器.json'), weapons);
  console.log('✅ 投掷物详细信息已补充完成');
  console.log(`📊 标准投掷物: ${weapons.throwable.standard.length} 个`);
  console.log(`📊 特殊投掷物: ${weapons.throwable.special.length} 个`);
}

function mergeWeaponDetails(detailedWeapons) {
  const weapons = readJsonFile(getStatsFilePath('weapon-武器.json'));
  if (!weapons) return;
  
  for (const category of Object.values(weapons)) {
    for (const subcategory of Object.values(category)) {
      if (Array.isArray(subcategory)) {
        for (const weapon of subcategory) {
          const name = weapon.name;
          if (detailedWeapons[name]) {
            Object.assign(weapon, detailedWeapons[name]);
          }
        }
      }
    }
  }
  
  writeJsonFile(getStatsFilePath('weapon-武器.json'), weapons);
  console.log('✅ 武器数据合并完成');
}

function mergeEnemyDetails(detailedEnemies) {
  const enemies = readJsonFile(getStatsFilePath('enemy-敌人.json'));
  if (!enemies) return;
  
  for (const [, faction] of Object.entries(enemies)) {
    for (const subfaction of faction.subfactions) {
      for (const enemy of subfaction.enemies) {
        const name = enemy.name;
        if (detailedEnemies[name]) {
          Object.assign(enemy, detailedEnemies[name]);
        }
      }
    }
  }
  
  writeJsonFile(getStatsFilePath('enemy-敌人.json'), enemies);
  console.log('✅ 敌人数据合并完成');
}

function mergeStratagemDetails(detailedStratagems) {
  const stratagems = readJsonFile(getStatsFilePath('stratagem-战备.json'));
  if (!stratagems) return;
  
  for (const [, category] of Object.entries(stratagems)) {
    for (const [, subcategory] of Object.entries(category)) {
      if (Array.isArray(subcategory)) {
        for (const item of subcategory) {
          const name = item.name || item.nameEn;
          if (detailedStratagems[name]) {
            Object.assign(item, detailedStratagems[name]);
          }
        }
      }
    }
  }
  
  writeJsonFile(getStatsFilePath('stratagem-战备.json'), stratagems);
  console.log('✅ 战备数据合并完成');
}

function mergeAllDetails(detailedData = {}) {
  console.log('🚀 开始合并所有详细数据...\n');
  
  if (detailedData.weapons) {
    mergeWeaponDetails(detailedData.weapons);
  }
  
  if (detailedData.enemies) {
    mergeEnemyDetails(detailedData.enemies);
  }
  
  if (detailedData.stratagems) {
    mergeStratagemDetails(detailedData.stratagems);
  }
  
  mergeThrowableDetails();
  
  console.log('\n✅ 所有数据合并完成！');
}

module.exports = {
  mergeThrowableDetails,
  mergeWeaponDetails,
  mergeEnemyDetails,
  mergeStratagemDetails,
  mergeAllDetails,
  detailedThrowables
};