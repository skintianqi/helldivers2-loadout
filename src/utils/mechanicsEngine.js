const fs = require('fs');
const path = require('path');

const ROOT_DIR = path.join(__dirname, '../../');
const ZH_STATS_DIR = path.join(ROOT_DIR, 'zh-stats');

let mechanicsDeepData = null;

function loadMechanicsData() {
  if (mechanicsDeepData) return mechanicsDeepData;
  
  const filePath = path.join(ZH_STATS_DIR, 'mechanics-deep-深度机制.json');
  if (!fs.existsSync(filePath)) {
    console.error('深度机制数据文件不存在:', filePath);
    return null;
  }
  
  mechanicsDeepData = JSON.parse(fs.readFileSync(filePath, 'utf-8'));
  return mechanicsDeepData;
}

function resetCache() {
  mechanicsDeepData = null;
}

function getDamageTypeInfo(damageType) {
  const data = loadMechanicsData();
  if (!data || !data.damageSystem) return null;
  return data.damageSystem.damageTypes[damageType] || null;
}

function getArmorLevelInfo(level) {
  const data = loadMechanicsData();
  if (!data || !data.damageSystem || !data.damageSystem.armorPierceSystem) return null;
  return data.damageSystem.armorPierceSystem.levels[level] || null;
}

function getHitResult(weaponAP, enemyAV) {
  const data = loadMechanicsData();
  if (!data || !data.damageSystem || !data.damageSystem.armorPierceSystem) return null;
  
  const hitResults = data.damageSystem.armorPierceSystem.hitResult;
  
  if (weaponAP > enemyAV) {
    return {
      type: 'red',
      multiplier: hitResults.redHitmarker.damageMultiplier,
      description: hitResults.redHitmarker.description
    };
  } else if (weaponAP === enemyAV) {
    return {
      type: 'white',
      multiplier: hitResults.whiteHitmarker.damageMultiplier,
      description: hitResults.whiteHitmarker.description
    };
  } else {
    return {
      type: 'ricochet',
      multiplier: hitResults.ricochet.damageMultiplier,
      description: hitResults.ricochet.description
    };
  }
}

function getFactionMultiplier(damageType, faction) {
  const data = loadMechanicsData();
  if (!data || !data.damageSystem || !data.damageSystem.factionWeaknesses) return 1.0;
  
  const factionData = data.damageSystem.factionWeaknesses[faction];
  if (!factionData || !factionData.damageMultipliers) return 1.0;
  
  const multiplierMap = {
    'ballistic': 'ballistic',
    'explosion': 'explosion',
    'fire': 'fire',
    'plasma': 'plasma',
    'arc': 'arc',
    'acid': 'acid',
    'gas': 'gas',
    'impact': 'impact',
    'continuousLaser': 'ballistic',
    'melee': 'ballistic',
    'heavyAP': 'heavyAP'
  };
  
  const key = multiplierMap[damageType] || damageType;
  return factionData.damageMultipliers[key] || 1.0;
}

function calculateEffectiveDamage(options) {
  const {
    baseDamage,
    damageType,
    weaponAP = 0,
    enemyAV = 0,
    faction,
    range = 'optimal',
    isCrit = false
  } = options;
  
  if (baseDamage === undefined || baseDamage === null) {
    return { effectiveDamage: 0, breakdown: {} };
  }
  
  const hitResult = getHitResult(weaponAP, enemyAV);
  const hitMultiplier = hitResult ? hitResult.multiplier : 1.0;
  
  if (hitMultiplier === 0) {
    return {
      effectiveDamage: 0,
      hitResult: 'ricochet',
      breakdown: { base: baseDamage, hitMultiplier: 0, final: 0 }
    };
  }
  
  const factionMultiplier = getFactionMultiplier(damageType, faction);
  
  let rangeMultiplier = 1.0;
  if (range === 'mid') rangeMultiplier = 0.8;
  if (range === 'far') rangeMultiplier = 0.5;
  
  let critMultiplier = 1.0;
  if (isCrit) critMultiplier = 1.5;
  
  let effectiveDamage = baseDamage * hitMultiplier * factionMultiplier * rangeMultiplier * critMultiplier;
  effectiveDamage = Math.round(effectiveDamage);
  
  const damageInfo = getDamageTypeInfo(damageType);
  let dotDamage = 0;
  if (damageInfo && damageInfo.dot) {
    dotDamage = Math.round(baseDamage * damageInfo.dot.totalDotDamage);
  }
  
  return {
    effectiveDamage,
    dotDamage,
    totalDamage: effectiveDamage + dotDamage,
    hitResult: hitResult?.type || 'normal',
    breakdown: {
      base: baseDamage,
      hitMultiplier,
      factionMultiplier,
      rangeMultiplier,
      critMultiplier,
      final: effectiveDamage,
      dot: dotDamage
    }
  };
}

function getSpawnInterval(baseFaction, playerCount, distanceFromObjective, difficultyLevel) {
  const data = loadMechanicsData();
  if (!data || !data.spawnSystem) return 10;
  
  const spawnRules = data.spawnSystem.patrolSpawnRules;
  const baseSpawn = spawnRules.baseSpawnInterval[baseFaction] || 10;
  
  const playerMultMap = spawnRules.playerCountMultiplier;
  const playerKeys = ['1_player', '2_players', '3_players', '4_players'];
  const playerCountKey = playerKeys[Math.min(playerCount - 1, 3)];
  const playerMult = playerMultMap[playerCountKey] || 1.0;
  
  let distanceMult = 1.0;
  if (distanceFromObjective < 50) {
    distanceMult = 0.5;
  } else if (distanceFromObjective > 150) {
    distanceMult = 1.5;
  }
  
  const difficultyData = data.spawnSystem.difficultyModifiers?.levelMultpliers;
  let difficultyMult = 1.0;
  if (difficultyData && difficultyData[difficultyLevel]) {
    difficultyMult = difficultyData[difficultyLevel].spawnRate || 1.0;
  }
  
  const interval = baseSpawn * playerMult * distanceMult / difficultyMult;
  
  return {
    baseInterval: baseSpawn,
    playerMultiplier: playerMult,
    distanceMultiplier: distanceMult,
    difficultyMultiplier: difficultyMult,
    finalInterval: Math.round(interval * 10) / 10
  };
}

function detectWeaponSynergies(weapons, stratagems) {
  const data = loadMechanicsData();
  if (!data || !data.synergySystem) return [];
  
  const synergies = [];
  
  for (const weapon of weapons) {
    for (const synergy of data.synergySystem.weaponSynergies) {
      if (synergy.combination.includes(weapon.type || weapon)) {
        synergies.push({
          type: 'weapon_synergy',
          components: synergy.combination,
          description: synergy.description,
          multiplier: synergy.multiplier
        });
      }
    }
  }
  
  for (const stratagem of stratagems) {
    for (const synergy of data.synergySystem.stratagemSynergies) {
      if (synergy.combination.includes(stratagem.type || stratagem)) {
        synergies.push({
          type: 'stratagem_synergy',
          components: synergy.combination,
          description: synergy.description,
          effect: synergy.effect || synergy.damageWindow
        });
      }
    }
  }
  
  return synergies;
}

function getRecommendedDamageTypes(missionType, faction) {
  const data = loadMechanicsData();
  if (!data || !data.tacticalIntelligence || !data.tacticalIntelligence.missionTypeStrategies) return [];
  
  const strategy = data.tacticalIntelligence.missionTypeStrategies[missionType];
  if (!strategy) return [];
  
  const recommendedDamageTypes = strategy.recommendedDamageTypes.map(type => ({
    type,
    factionBonus: getFactionMultiplier(type, faction)
  }));
  
  return {
    missionType: strategy.primaryGoal,
    recommendedDamageTypes: recommendedDamageTypes,
    keyMechanics: strategy.keyMechanics,
    tacticalFlow: strategy.tacticalFlow
  };
}

function calculateWeaponScoreWithMechanics(weapon, config) {
  const { faction, missionType, difficulty = 'medium' } = config;
  const score = {
    total: 0,
    breakdown: {},
    recommendations: []
  };
  
  const factionMult = getFactionMultiplier(weapon.damageType, faction);
  score.breakdown.factionBonus = Math.round((factionMult - 1) * 50);
  
  if (factionMult >= 1.5) {
    score.total += 30;
    score.recommendations.push(`${faction}对${weapon.damageType}伤害有${Math.round(factionMult * 100)}%加成`);
  } else if (factionMult >= 1.2) {
    score.total += 15;
    score.recommendations.push(`${faction}对${weapon.damageType}伤害有${Math.round(factionMult * 100)}%加成`);
  } else if (factionMult <= 0.5) {
    score.total -= 20;
    score.recommendations.push(`${faction}对${weapon.damageType}伤害有抗性`);
  }
  
  const hitResult = getHitResult(weapon.armorPenetration, config.typicalArmor || 'medium');
  if (hitResult && hitResult.multiplier === 1.0) {
    score.total += 20;
    score.breakdown.armorPenBonus = 20;
  } else if (hitResult && hitResult.multiplier === 0.65) {
    score.total += 10;
    score.breakdown.armorPenBonus = 10;
  }
  
  if (typeof weapon.damage === 'number') {
    if (weapon.damage >= 150) {
      score.total += 15;
      score.breakdown.highDamageBonus = 15;
    } else if (weapon.damage >= 80) {
      score.total += 8;
      score.breakdown.midDamageBonus = 8;
    }
  }
  
  if (typeof weapon.fireRate === 'number') {
    if (weapon.fireRate >= 700) {
      score.total += 10;
      score.breakdown.fireRateBonus = 10;
    } else if (weapon.fireRate >= 400) {
      score.total += 5;
      score.breakdown.fireRateBonus = 5;
    }
  }
  
  const synergyTypes = getRecommendedDamageTypes(missionType, faction);
  if (synergyTypes.recommendedDamageTypes) {
    const typeMatch = synergyTypes.recommendedDamageTypes.find(t => 
      t.type === weapon.damageType || 
      (weapon.traits && weapon.traits.some(tr => tr.toLowerCase().includes(t.type?.toLowerCase())))
    );
    if (typeMatch) {
      score.total += 15;
      score.breakdown.missionMatchBonus = 15;
      score.recommendations.push(`匹配${missionType}任务推荐伤害类型`);
    }
  }
  
  const difficultyData = loadMechanicsData()?.spawnSystem?.difficultyModifiers?.levelMultpliers;
  if (difficultyData && difficultyData[difficulty]) {
    const diffMult = difficultyData[difficulty];
    if (diffMult.enemyHealth > 1.5 && weapon.armorPenetration === 'heavy') {
      score.total += 10;
      score.breakdown.difficultyBonus = 10;
      score.recommendations.push(`${difficulty}难度需要重型穿甲武器`);
    }
  }
  
  score.total = Math.max(0, score.total);
  
  return score;
}

function generateTacticalBriefing(config) {
  const { faction, missionType, difficulty, teamSize = 4 } = config;
  const data = loadMechanicsData();
  if (!data) return null;
  
  const briefing = {
    missionAnalysis: {},
    enemyAnalysis: {},
    recommendedDamageTypes: [],
    spawnAnalysis: {},
    environmentalNotes: [],
    tacticalFlow: [],
    keyWarnings: []
  };
  
  const strategy = data.tacticalIntelligence?.missionTypeStrategies?.[missionType];
  if (strategy) {
    briefing.missionAnalysis = {
      goal: strategy.primaryGoal,
      keyMechanics: strategy.keyMechanics,
      flow: strategy.tacticalFlow
    };
    briefing.tacticalFlow = strategy.tacticalFlow;
  }
  
  const factionData = data.damageSystem?.factionWeaknesses?.[faction];
  if (factionData) {
    briefing.enemyAnalysis = {
      name: factionData.name,
      nameZh: factionData.nameZh,
      primaryWeaknesses: factionData.primaryWeaknesses,
      resistances: factionData.resistances,
      notes: factionData.specialNotes
    };
    briefing.recommendedDamageTypes = factionData.primaryWeaknesses.map(w => ({
      type: w,
      multiplier: factionData.damageMultipliers[w] || 1.0,
      description: getDamageTypeInfo(w)?.nameZh || w
    }));
  }
  
  const spawnInterval = getSpawnInterval(faction, teamSize, 100, difficulty);
  briefing.spawnAnalysis = {
    averageInterval: `${spawnInterval.finalInterval}秒`,
    difficultyMultiplier: spawnInterval.difficultyMultiplier,
    note: `敌人每${spawnInterval.finalInterval}秒生成一组巡逻队`
  };
  
  briefing.keyWarnings = [];
  if (faction === 'automatons') {
    briefing.keyWarnings.push('机器人对火焰伤害有50%抗性');
    briefing.keyWarnings.push('电弧伤害效率是普通伤害的2倍');
  }
  if (faction === 'terminids') {
    briefing.keyWarnings.push('终结族对火焰伤害有150%加成');
    briefing.keyWarnings.push('大型终结族需要爆炸/重型穿甲');
  }
  if (difficulty === 'helldive' || difficulty === 'superHelldive') {
    briefing.keyWarnings.push('敌人血量和伤害显著提升');
    briefing.keyWarnings.push('必须配备至少1件重型穿甲武器');
  }
  
  return briefing;
}

function compareWeaponEffectiveness(weaponA, weaponB, config) {
  const { faction, missionType, difficulty = 'medium' } = config;
  
  const scoreA = calculateWeaponScoreWithMechanics(weaponA, config);
  const scoreB = calculateWeaponScoreWithMechanics(weaponB, config);
  
  return {
    winner: scoreA.total > scoreB.total ? weaponA : weaponB,
    scoreA: scoreA.total,
    scoreB: scoreB.total,
    difference: Math.abs(scoreA.total - scoreB.total),
    analysis: [
      `武器A (${weaponA.name}): ${scoreA.total}分 - ${scoreA.recommendations.join('; ')}`,
      `武器B (${weaponB.name}): ${scoreB.total}分 - ${scoreB.recommendations.join('; ')}`,
      scoreA.total > scoreB.total ? '武器A综合得分更高' : '武器B综合得分更高'
    ]
  };
}

function getBestLoadoutRecommendation(config) {
  const {
    faction,
    missionType,
    difficulty = 'medium',
    enemyTypes = [],
    environment = 'normal'
  } = config;
  
  const data = loadMechanicsData();
  if (!data) return null;
  
  const recommendations = {
    analysis: generateTacticalBriefing(config),
    weaponRecommendations: [],
    stratagemRecommendations: [],
    armorRecommendations: [],
    synergyScore: 0
  };
  
  const damageTypes = data.damageSystem?.damageTypes || {};
  const factionData = data.damageSystem?.factionWeaknesses?.[faction];
  
  if (factionData) {
    recommendations.weaponRecommendations = factionData.primaryWeaknesses.map(type => ({
      damageType: type,
      multiplier: factionData.damageMultipliers[type] || 1.0,
      description: damageTypes[type]?.nameZh || type,
      whyItWorks: damageTypes[type]?.baseBehavior || '',
      bonusNote: `对${factionData.nameZh}有${Math.round((factionData.damageMultipliers[type] || 1) * 100)}%伤害加成`
    }));
  }
  
  const missionStrategy = data.tacticalIntelligence?.missionTypeStrategies?.[missionType];
  if (missionStrategy) {
    recommendations.stratagemRecommendations = [
      {
        type: '攻击型',
        examples: ['飞鹰凝固汽油弹空袭', '轨道120mm高爆弹幕'],
        reason: `适合${missionStrategy.primaryGoal}`
      },
      {
        type: '支援型',
        examples: ['B-1补给背包', '医疗支援'],
        reason: '保持持续作战能力'
      },
      {
        type: '防御型',
        examples: ['护盾屏障', 'MG-43机枪'],
        reason: '保护团队安全'
      }
    ];
  }
  
  const envMatchups = data.synergySystem?.environmentWeaponMatchup || [];
  const envMatch = envMatchups.find(m => m.environment === environment);
  if (envMatch) {
    recommendations.environmentalAdvice = {
      bestWeapons: envMatch.bestWeapons,
      worstWeapons: envMatch.worstWeapons,
      reason: envMatch.reason
    };
  }
  
  recommendations.synergyScore = Math.min(100, 
    (recommendations.weaponRecommendations.length * 20) + 
    (recommendations.stratagemRecommendations.length * 15)
  );
  
  return recommendations;
}

function getMechanicSummary() {
  const data = loadMechanicsData();
  if (!data) return null;
  
  return {
    version: data._metadata?.version,
    updated: data._metadata?.updated,
    systems: Object.keys(data).filter(k => k !== '_metadata'),
    damageTypes: Object.keys(data.damageSystem?.damageTypes || {}),
    factions: Object.keys(data.damageSystem?.factionWeaknesses || {}),
    spawnSystem: {
      safeBubble: data.spawnSystem?.coreMechanics?.safeBubble?.radius,
      patrolDistance: data.spawnSystem?.coreMechanics?.patrolSpawnDistance?.base
    },
    missionTypes: Object.keys(data.tacticalIntelligence?.missionTypeStrategies || {}),
    difficultyLevels: Object.keys(data.tacticalIntelligence?.difficultyScaling || {})
  };
}

module.exports = {
  loadMechanicsData,
  resetCache,
  getDamageTypeInfo,
  getArmorLevelInfo,
  getHitResult,
  getFactionMultiplier,
  calculateEffectiveDamage,
  getSpawnInterval,
  detectWeaponSynergies,
  getRecommendedDamageTypes,
  calculateWeaponScoreWithMechanics,
  generateTacticalBriefing,
  compareWeaponEffectiveness,
  getBestLoadoutRecommendation,
  getMechanicSummary
};