const { getStatsFilePath, getZhStatsFilePath } = require('../utils/paths');
const { readJsonFile, writeJsonFile } = require('../utils/fileHelper');
const { getEnemyTranslation, getEnemyDescTranslation } = require('../utils/translations');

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

module.exports = translateEnemies;