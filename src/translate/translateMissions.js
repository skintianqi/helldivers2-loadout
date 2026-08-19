const { getStatsFilePath, getZhStatsFilePath } = require('../utils/paths');
const { readJsonFile, writeJsonFile } = require('../utils/fileHelper');

function translateMissions() {
  const data = readJsonFile(getStatsFilePath('mission-任务.json'));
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
        description: item.description,
        difficulty: item.difficulty,
        duration: item.duration,
        objectiveType: item.objectiveType,
        enemies: item.enemies,
        recommendedLoadout: item.recommendedLoadout,
        rewards: item.rewards
      }))
    };
  }
  
  writeJsonFile(getZhStatsFilePath('mission-任务.json'), translated);
  console.log('✅ 任务数据翻译完成');
  return translated;
}

module.exports = translateMissions;