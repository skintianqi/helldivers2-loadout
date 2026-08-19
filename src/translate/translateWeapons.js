const { getStatsFilePath, getZhStatsFilePath } = require('../utils/paths');
const { readJsonFile, writeJsonFile } = require('../utils/fileHelper');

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

module.exports = translateWeapons;