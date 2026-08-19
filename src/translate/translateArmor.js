const { getStatsFilePath, getZhStatsFilePath } = require('../utils/paths');
const { readJsonFile, writeJsonFile } = require('../utils/fileHelper');

function translateArmor() {
  const data = readJsonFile(getStatsFilePath('armor-护甲.json'));
  if (!data) return null;
  
  const translated = {};
  for (const [categoryKey, category] of Object.entries(data)) {
    translated[categoryKey] = {
      name: category.nameZh || category.name,
      nameEn: category.name,
      description: category.description,
      items: category.items.map(item => ({
        name: item.nameZh || item.name,
        nameEn: item.name,
        armorRating: item.armorRating,
        movementSpeed: item.movementSpeed,
        staminaRegen: item.staminaRegen,
        effect: item.effect,
        passiveAbility: item.passiveAbilityZh || item.passiveAbility || '',
        passiveAbilityEn: item.passiveAbility || '',
        passiveDescription: item.passiveDescriptionZh || item.passiveDescription || '',
        passiveDescriptionEn: item.passiveDescription || '',
        description: item.description,
        warbond: item.warbond || ''
      }))
    };
  }
  
  writeJsonFile(getZhStatsFilePath('armor-护甲.json'), translated);
  console.log('✅ 护甲数据翻译完成');
  return translated;
}

module.exports = translateArmor;