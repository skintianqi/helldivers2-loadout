const { getStatsFilePath, getZhStatsFilePath } = require('../utils/paths');
const { readJsonFile, writeJsonFile } = require('../utils/fileHelper');
const { getEnemyTranslation, getEnemyDescTranslation, convertToArrows } = require('../utils/translations');

function translateEnemies() {
  const data = readJsonFile(getStatsFilePath('enemy-敌人.json'));
  if (!data) return null;
  
  const translated = {};
  for (const [factionKey, faction] of Object.entries(data)) {
    translated[factionKey] = {
      name: faction.name,
      subfactions: faction.subfactions.map(subfaction => ({
        name: subfaction.name,
        enemies: subfaction.enemies.map(enemy => {
          const desc = getEnemyDescTranslation(enemy.description);
          if (!desc && enemy.description !== desc) {
            console.log(`⚠️ 未找到翻译: ${enemy.description}`);
          }
          return {
            name: enemy.nameZh || getEnemyTranslation(enemy.name) || enemy.name,
            nameEn: enemy.name,
            description: desc || enemy.description,
            health: enemy.health,
            damage: enemy.damage,
            armor: enemy.armor,
            weaknesses: enemy.weaknesses,
            resistances: enemy.resistances,
            behavior: enemy.behavior,
            faction: enemy.faction,
            minimumDifficulty: enemy.minimumDifficulty,
            sizeClass: enemy.sizeClass,
            damageType: enemy.damageType,
            fireDamageMultiplier: enemy.fireDamageMultiplier,
            spawning: enemy.spawning,
            anatomy: enemy.anatomy,
            loot: enemy.loot
          };
        })
      }))
    };
  }
  
  writeJsonFile(getZhStatsFilePath('enemy-敌人.json'), translated);
  console.log('✅ 敌人数据翻译完成');
  return translated;
}

function translateWeapons() {
  const data = readJsonFile(getStatsFilePath('weapon-武器.json'));
  if (!data) return null;
  
  const translated = {};
  for (const [categoryKey, category] of Object.entries(data)) {
    translated[categoryKey] = {};
    for (const [subcategoryKey, subcategory] of Object.entries(category)) {
      if (Array.isArray(subcategory)) {
        translated[categoryKey][subcategoryKey] = subcategory.map(weapon => ({
          name: weapon.nameZh || weapon.name,
          nameEn: weapon.name,
          description: weapon.description,
          category: weapon.category,
          weaponType: weapon.weaponType,
          firingModes: weapon.firingModes,
          traits: weapon.traits,
          damage: weapon.damage,
          armorDamage: weapon.armorDamage,
          armorPenetration: weapon.armorPenetration,
          fireRate: weapon.fireRate,
          dps: weapon.dps,
          magazineSize: weapon.magazineSize,
          reserveMagazines: weapon.reserveMagazines,
          ergonomics: weapon.ergonomics,
          recoil: weapon.recoil,
          horizontalRecoil: weapon.horizontalRecoil,
          verticalRecoil: weapon.verticalRecoil,
          spread: weapon.spread,
          sway: weapon.sway,
          startingMags: weapon.startingMags,
          magsFromSupply: weapon.magsFromSupply,
          magsFromAmmoBox: weapon.magsFromAmmoBox,
          projectileMass: weapon.projectileMass,
          projectileVelocity: weapon.projectileVelocity,
          dragFactor: weapon.dragFactor,
          gravityFactor: weapon.gravityFactor,
          penetrationSlowdown: weapon.penetrationSlowdown,
          directPenetration: weapon.directPenetration,
          slightAnglePenetration: weapon.slightAnglePenetration,
          largeAnglePenetration: weapon.largeAnglePenetration,
          extremeAnglePenetration: weapon.extremeAnglePenetration,
          demolitionsForce: weapon.demolitionsForce,
          staggerForce: weapon.staggerForce,
          pushForce: weapon.pushForce,
          source: weapon.source,
          unlockLevel: weapon.unlockLevel,
          warbond: weapon.warbond,
          attachments: weapon.attachments,
          tacticalInfo: weapon.tacticalInfo,
          specialEffect: weapon.specialEffect,
          builtInScope: weapon.builtInScope,
          attackSpeed: weapon.attackSpeed,
          range: weapon.range,
          blastRadius: weapon.blastRadius,
          damageType: weapon.damageType,
          fuseTime: weapon.fuseTime,
          cookable: weapon.cookable,
          capacity: weapon.capacity,
          maxRounds: weapon.maxRounds,
          startingRounds: weapon.startingRounds,
          throwablesFromSupply: weapon.throwablesFromSupply,
          penetration: weapon.penetration,
          aoeEffect: weapon.aoeEffect,
          burnDuration: weapon.burnDuration,
          poisonDuration: weapon.poisonDuration,
          stunDuration: weapon.stunDuration,
          smokeDuration: weapon.smokeDuration,
          flashDuration: weapon.flashDuration,
          chainTargets: weapon.chainTargets,
          submunitions: weapon.submunitions,
          shieldHealth: weapon.shieldHealth,
          shieldDuration: weapon.shieldDuration
        }));
      } else {
        translated[categoryKey][subcategoryKey] = subcategory;
      }
    }
  }
  
  writeJsonFile(getZhStatsFilePath('weapon-武器.json'), translated);
  console.log('✅ 武器数据翻译完成');
  return translated;
}

function translateStratagems() {
  const data = readJsonFile(getStatsFilePath('stratagem-战备.json'));
  if (!data) return null;
  
  const translated = {};
  for (const [categoryKey, category] of Object.entries(data)) {
    translated[categoryKey] = {};
    for (const [subcategoryKey, subcategory] of Object.entries(category)) {
      if (Array.isArray(subcategory)) {
        translated[categoryKey][subcategoryKey] = subcategory.map(stratagem => {
          const t = { ...stratagem };
          t.name = stratagem.nameZh || stratagem.name;
          t.nameEn = stratagem.name;
          if (stratagem.stratagemCode) t.stratagemCode = convertToArrows(stratagem.stratagemCode);
          return t;
        });
      } else {
        translated[categoryKey][subcategoryKey] = subcategory;
      }
    }
  }
  
  writeJsonFile(getZhStatsFilePath('stratagem-战备.json'), translated);
  console.log('✅ 战备数据翻译完成');
  return translated;
}

function translateArmor() {
  const data = readJsonFile(getStatsFilePath('armor-护甲.json'));
  if (!data) return null;
  
  const translated = {};
  for (const [categoryKey, category] of Object.entries(data)) {
    if (categoryKey === 'passives') {
      translated[categoryKey] = {
        name: category.name,
        description: category.description,
        items: category.items.map(item => ({
          name: item.nameZh || item.name,
          nameEn: item.name,
          description: item.descriptionZh || item.description,
          descriptionEn: item.description
        }))
      };
    } else {
      translated[categoryKey] = {
        name: category.nameZh || category.name,
        nameEn: category.name,
        description: category.description,
        items: category.items.map(item => ({
          name: item.nameZh || item.name,
          nameEn: item.name,
          armorType: item.armorType,
          passiveAbility: item.passiveAbilityZh || item.passiveAbility,
          passiveAbilityEn: item.passiveAbility,
          passiveDescription: item.passiveDescriptionZh || item.passiveDescription,
          passiveDescriptionEn: item.passiveDescription,
          description: item.description,
          unlockMedals: item.unlockMedals,
          helmetMedals: item.helmetMedals,
          warbond: item.warbond,
          releaseDate: item.releaseDate,
          armorRating: item.armorRating,
          movementSpeed: item.movementSpeed,
          weightCapacity: item.weightCapacity,
          specialEffect: item.specialEffect,
          effect: item.effect
        }))
      };
    }
  }
  
  writeJsonFile(getZhStatsFilePath('armor-护甲.json'), translated);
  console.log('✅ 护甲数据翻译完成');
  return translated;
}

function translateMissions() {
  const data = readJsonFile(getStatsFilePath('mission-任务.json'));
  if (!data) return null;
  
  const translated = {};
  for (const [categoryKey, category] of Object.entries(data)) {
    translated[categoryKey] = {
      name: category.nameZh || category.name,
      nameEn: category.name,
      description: category.descriptionZh || category.description,
      items: category.items.map(item => ({
        name: item.nameZh || item.name,
        nameEn: item.name,
        description: item.descriptionZh || item.description,
        difficulty: item.difficultyZh || item.difficulty,
        difficultyEn: item.difficulty,
        duration: item.duration,
        objectiveType: item.objectiveType,
        enemies: item.enemies,
        recommendedLoadout: item.recommendedLoadout,
        rewards: item.rewards,
        wikiUrl: item.wikiUrl,
        wikiContent: item.wikiContent
      }))
    };
  }
  
  writeJsonFile(getZhStatsFilePath('mission-任务.json'), translated);
  console.log('✅ 任务数据翻译完成');
  return translated;
}

function translateBoosters() {
  const data = readJsonFile(getStatsFilePath('booster-强化.json'));
  if (!data) return null;
  
  const translated = {
    boosters: data.boosters.map(booster => {
      const t = { ...booster };
      t.name = booster.nameZh || booster.name;
      t.nameEn = booster.name;
      t.description = booster.descriptionZh || booster.description;
      t.descriptionEn = booster.description;
      t.warbond = booster.warbondZh || booster.warbond;
      t.warbondEn = booster.warbond;
      t.price = booster.priceZh || booster.price;
      t.priceEn = booster.price;
      return t;
    })
  };
  
  writeJsonFile(getZhStatsFilePath('booster-强化.json'), translated);
  console.log('✅ 强化数据翻译完成');
  return translated;
}

function translateCombat() {
  const data = readJsonFile(getStatsFilePath('combat-战斗.json'));
  if (!data) return null;
  
  const translated = {};
  
  for (const [key, section] of Object.entries(data)) {
    if (key === 'quickMelee') {
      translated[key] = {
        name: section.nameZh || section.name,
        nameEn: section.name,
        description: section.descriptionZh || section.description,
        descriptionEn: section.description,
        data: section.data
      };
    } else if (key === 'killStreaks') {
      translated[key] = {
        name: section.nameZh || section.name,
        nameEn: section.name,
        description: section.descriptionZh || section.description,
        descriptionEn: section.description,
        levels: section.levels.map(level => ({
          range: level.range,
          color: level.colorZh || level.color,
          colorEn: level.color,
          description: level.descriptionZh || level.description,
          descriptionEn: level.description
        }))
      };
    } else if (key === 'pinging') {
      translated[key] = {
        name: section.nameZh || section.name,
        nameEn: section.name,
        description: section.descriptionZh || section.description,
        descriptionEn: section.description,
        features: {
          duration: section.features.durationZh || section.features.duration,
          durationEn: section.features.duration,
          response: section.features.responseZh || section.features.response,
          responseEn: section.features.response,
          limit: section.features.limitZh || section.features.limit,
          limitEn: section.features.limit,
          sideObjectives: section.features.sideObjectivesZh || section.features.sideObjectives,
          sideObjectivesEn: section.features.sideObjectives
        }
      };
    } else if (key === 'firingWeapons') {
      const firingWeaponsTranslated = {
        name: section.nameZh || section.name,
        nameEn: section.name,
        description: section.descriptionZh || section.description,
        descriptionEn: section.description
      };
      for (const [subKey, subSection] of Object.entries(section)) {
        if (subKey !== 'name' && subKey !== 'nameZh' && subKey !== 'description' && subKey !== 'descriptionZh') {
          firingWeaponsTranslated[subKey] = {
            name: subSection.nameZh || subSection.name,
            nameEn: subSection.name,
            description: subSection.descriptionZh || subSection.description,
            descriptionEn: subSection.description
          };
        }
      }
      translated[key] = firingWeaponsTranslated;
    } else if (key === 'damageMechanics') {
      translated[key] = {
        name: section.nameZh || section.name,
        nameEn: section.name,
        description: section.descriptionZh || section.description,
        descriptionEn: section.description,
        hitmarkers: {
          red: {
            name: section.hitmarkers.red.nameZh || section.hitmarkers.red.name,
            nameEn: section.hitmarkers.red.name,
            description: section.hitmarkers.red.descriptionZh || section.hitmarkers.red.description,
            descriptionEn: section.hitmarkers.red.description
          },
          white: {
            name: section.hitmarkers.white.nameZh || section.hitmarkers.white.name,
            nameEn: section.hitmarkers.white.name,
            description: section.hitmarkers.white.descriptionZh || section.hitmarkers.white.description,
            descriptionEn: section.hitmarkers.white.description
          },
          ricochet: {
            name: section.hitmarkers.ricochet.nameZh || section.hitmarkers.ricochet.name,
            nameEn: section.hitmarkers.ricochet.name,
            description: section.hitmarkers.ricochet.descriptionZh || section.hitmarkers.ricochet.description,
            descriptionEn: section.hitmarkers.ricochet.description
          }
        }
      };
    } else if (key === 'weaponTypes') {
      translated[key] = {
        name: section.nameZh || section.name,
        nameEn: section.name,
        description: section.descriptionZh || section.description,
        descriptionEn: section.description,
        additionalAttacks: {
          name: section.additionalAttacks.nameZh || section.additionalAttacks.name,
          nameEn: section.additionalAttacks.name,
          description: section.additionalAttacks.descriptionZh || section.additionalAttacks.description,
          descriptionEn: section.additionalAttacks.description
        }
      };
    } else {
      translated[key] = {
        name: section.nameZh || section.name,
        nameEn: section.name,
        description: section.descriptionZh || section.description,
        descriptionEn: section.description
      };
    }
  }
  
  writeJsonFile(getZhStatsFilePath('combat-战斗.json'), translated);
  console.log('✅ 战斗数据翻译完成');
  return translated;
}

function translateMechanics() {
  const data = readJsonFile(getStatsFilePath('mechanics-机制.json'));
  if (!data) return null;
  
  const translated = {};
  
  function translateItems(items) {
    return items.map(item => {
      const result = {
        name: item.nameZh || item.name,
        nameEn: item.name,
        description: item.descriptionZh || item.description,
        descriptionEn: item.description,
        wikiUrl: item.wikiUrl
      };
      
      if (item.wikiContent) {
        result.wikiContent = item.wikiContentZh || item.wikiContent;
        result.wikiContentEn = item.wikiContent;
      }
      
      if (item.damageTypes) {
        result.damageTypes = item.damageTypes.map(dt => ({
          name: dt.nameZh || dt.name,
          nameEn: dt.name,
          description: dt.description
        }));
      }
      
      if (item.difficultyLevels) {
        result.difficultyLevels = item.difficultyLevels.map(dl => ({
          level: dl.levelZh || dl.level,
          levelEn: dl.level,
          description: dl.description
        }));
      }
      
      if (item.spawnTypes) {
        result.spawnTypes = item.spawnTypes.map(st => ({
          type: st.typeZh || st.type,
          typeEn: st.type,
          description: st.description
        }));
      }
      
      if (item.effectCategories) {
        result.effectCategories = item.effectCategories.map(ec => ({
          category: ec.categoryZh || ec.category,
          categoryEn: ec.category,
          description: ec.description
        }));
      }
      
      if (item.statusEffects) {
        result.statusEffects = item.statusEffects.map(se => ({
          effect: se.effectZh || se.effect,
          effectEn: se.effect,
          duration: se.duration
        }));
      }
      
      if (item.detectionStates) {
        result.detectionStates = item.detectionStates.map(ds => ({
          state: ds.stateZh || ds.state,
          stateEn: ds.state,
          description: ds.description
        }));
      }
      
      if (item.extractionSteps) {
        result.extractionSteps = item.extractionSteps.map(es => ({
          step: es.stepZh || es.step,
          stepEn: es.step,
          description: es.description
        }));
      }
      
      return result;
    });
  }
  
  function translateSimpleItems(items) {
    return items.map(item => ({
      name: item.nameZh || item.name,
      nameEn: item.name,
      description: item.description,
      wikiUrl: item.wikiUrl
    }));
  }
  
  translated.overview = {
    name: data.overview.nameZh || data.overview.name,
    nameEn: data.overview.name,
    description: data.overview.descriptionZh || data.overview.description,
    descriptionEn: data.overview.description,
    wikiUrl: data.overview.wikiUrl
  };
  
  translated.universalMechanics = {
    name: data.universalMechanics.nameZh || data.universalMechanics.name,
    nameEn: data.universalMechanics.name,
    description: data.universalMechanics.descriptionZh || data.universalMechanics.description,
    descriptionEn: data.universalMechanics.description,
    items: translateItems(data.universalMechanics.items)
  };
  
  translated.missionRelatedMechanics = {
    name: data.missionRelatedMechanics.nameZh || data.missionRelatedMechanics.name,
    nameEn: data.missionRelatedMechanics.name,
    description: data.missionRelatedMechanics.descriptionZh || data.missionRelatedMechanics.description,
    descriptionEn: data.missionRelatedMechanics.description,
    items: translateItems(data.missionRelatedMechanics.items)
  };
  
  translated.environmentalHazards = {
    name: data.environmentalHazards.nameZh || data.environmentalHazards.name,
    nameEn: data.environmentalHazards.name,
    description: data.environmentalHazards.descriptionZh || data.environmentalHazards.description,
    descriptionEn: data.environmentalHazards.description,
    weatherEffects: {
      name: data.environmentalHazards.weatherEffects.nameZh || data.environmentalHazards.weatherEffects.name,
      nameEn: data.environmentalHazards.weatherEffects.name,
      items: translateSimpleItems(data.environmentalHazards.weatherEffects.items)
    },
    naturalHazards: {
      name: data.environmentalHazards.naturalHazards.nameZh || data.environmentalHazards.naturalHazards.name,
      nameEn: data.environmentalHazards.naturalHazards.name,
      flora: {
        name: data.environmentalHazards.naturalHazards.flora.nameZh || data.environmentalHazards.naturalHazards.flora.name,
        nameEn: data.environmentalHazards.naturalHazards.flora.name,
        items: translateSimpleItems(data.environmentalHazards.naturalHazards.flora.items)
      },
      terrain: {
        name: data.environmentalHazards.naturalHazards.terrain.nameZh || data.environmentalHazards.naturalHazards.terrain.name,
        nameEn: data.environmentalHazards.naturalHazards.terrain.name,
        items: translateSimpleItems(data.environmentalHazards.naturalHazards.terrain.items)
      }
    },
    assortedHazards: {
      name: data.environmentalHazards.assortedHazards.nameZh || data.environmentalHazards.assortedHazards.name,
      nameEn: data.environmentalHazards.assortedHazards.name,
      items: translateSimpleItems(data.environmentalHazards.assortedHazards.items)
    },
    automatonHazards: {
      name: data.environmentalHazards.automatonHazards.nameZh || data.environmentalHazards.automatonHazards.name,
      nameEn: data.environmentalHazards.automatonHazards.name,
      items: translateSimpleItems(data.environmentalHazards.automatonHazards.items)
    }
  };
  
  translated.operationModifiers = {
    name: data.operationModifiers.nameZh || data.operationModifiers.name,
    nameEn: data.operationModifiers.name,
    description: data.operationModifiers.descriptionZh || data.operationModifiers.description,
    descriptionEn: data.operationModifiers.description,
    general: {
      name: data.operationModifiers.general.nameZh || data.operationModifiers.general.name,
      nameEn: data.operationModifiers.general.name,
      items: translateSimpleItems(data.operationModifiers.general.items)
    },
    terminidSpecific: {
      name: data.operationModifiers.terminidSpecific.nameZh || data.operationModifiers.terminidSpecific.name,
      nameEn: data.operationModifiers.terminidSpecific.name,
      items: translateSimpleItems(data.operationModifiers.terminidSpecific.items)
    },
    automatonSpecific: {
      name: data.operationModifiers.automatonSpecific.nameZh || data.operationModifiers.automatonSpecific.name,
      nameEn: data.operationModifiers.automatonSpecific.name,
      items: translateSimpleItems(data.operationModifiers.automatonSpecific.items)
    },
    illuminateSpecific: {
      name: data.operationModifiers.illuminateSpecific.nameZh || data.operationModifiers.illuminateSpecific.name,
      nameEn: data.operationModifiers.illuminateSpecific.name,
      items: translateSimpleItems(data.operationModifiers.illuminateSpecific.items)
    },
    removed: {
      name: data.operationModifiers.removed.nameZh || data.operationModifiers.removed.name,
      nameEn: data.operationModifiers.removed.name,
      items: translateSimpleItems(data.operationModifiers.removed.items)
    }
  };
  
  translated.navigationLinks = {
    name: data.navigationLinks.nameZh || data.navigationLinks.name,
    nameEn: data.navigationLinks.name,
    acquisitions: {
      name: data.navigationLinks.acquisitions.nameZh || data.navigationLinks.acquisitions.name,
      nameEn: data.navigationLinks.acquisitions.name,
      items: translateSimpleItems(data.navigationLinks.acquisitions.items)
    },
    equipment: {
      name: data.navigationLinks.equipment.nameZh || data.navigationLinks.equipment.name,
      nameEn: data.navigationLinks.equipment.name,
      items: translateSimpleItems(data.navigationLinks.equipment.items)
    },
    gameMechanics: {
      name: data.navigationLinks.gameMechanics.nameZh || data.navigationLinks.gameMechanics.name,
      nameEn: data.navigationLinks.gameMechanics.name,
      items: translateSimpleItems(data.navigationLinks.gameMechanics.items)
    },
    locations: {
      name: data.navigationLinks.locations.nameZh || data.navigationLinks.locations.name,
      nameEn: data.navigationLinks.locations.name,
      items: translateSimpleItems(data.navigationLinks.locations.items)
    },
    story: {
      name: data.navigationLinks.story.nameZh || data.navigationLinks.story.name,
      nameEn: data.navigationLinks.story.name,
      items: translateSimpleItems(data.navigationLinks.story.items)
    }
  };
  
  translated.combatMechanics = {
    name: data.combatMechanics.nameZh || data.combatMechanics.name,
    nameEn: data.combatMechanics.name,
    items: translateSimpleItems(data.combatMechanics.items)
  };
  
  writeJsonFile(getZhStatsFilePath('mechanics-机制.json'), translated);
  console.log('✅ 机制数据翻译完成');
  return translated;
}

function translateAll() {
  console.log('🚀 开始翻译所有数据...\n');
  
  const results = {};
  results.enemies = translateEnemies();
  results.weapons = translateWeapons();
  results.stratagems = translateStratagems();
  results.armor = translateArmor();
  results.missions = translateMissions();
  results.boosters = translateBoosters();
  results.combat = translateCombat();
  results.mechanics = translateMechanics();
  
  console.log('\n✅ 所有数据翻译完成！');
  return results;
}

module.exports = {
  translateEnemies,
  translateWeapons,
  translateStratagems,
  translateArmor,
  translateMissions,
  translateBoosters,
  translateCombat,
  translateMechanics,
  translateAll
};