const { getStatsFilePath, getZhStatsFilePath } = require("../utils/paths");
const { readJsonFile, writeJsonFile } = require("../utils/fileHelper");
const { convertToArrows } = require("../utils/translations");

function translateStratagems() {
  const data = readJsonFile(getStatsFilePath("stratagem-战备.json"));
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

  writeJsonFile(getZhStatsFilePath("stratagem-战备.json"), translated);
  console.log("✅ 战备数据翻译完成");
  return translated;
}

module.exports = translateStratagems;