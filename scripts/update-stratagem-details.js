const fs = require('fs');
const path = require('path');

const stratagemData = require('../stats/stratagem-战备.json');
const stratagemDetails = require('../wiki-data/stratagem-details.json');

function mergeBaseDetails(stratagem) {
  const details = stratagemDetails[stratagem.name];
  if (details) {
    if (details.stratagemCode) {
      stratagem.stratagemCode = details.stratagemCode;
    }
    if (details.source) {
      stratagem.source = details.source;
    }
    if (details.unlockLevel !== undefined && details.unlockLevel !== null) {
      stratagem.unlockLevel = details.unlockLevel;
    }
    if (details.cost) {
      stratagem.cost = details.cost;
    }
    if (details.cooldown) {
      stratagem.cooldown = details.cooldown;
    }
  }
}

function main() {
  console.log('🚀 开始更新战备基础数据...\n');
  
  let updatedCount = 0;
  
  for (const [categoryKey, category] of Object.entries(stratagemData)) {
    for (const [subcategoryKey, subcategory] of Object.entries(category)) {
      if (Array.isArray(subcategory)) {
        for (const stratagem of subcategory) {
          mergeBaseDetails(stratagem);
          updatedCount++;
        }
      } else if (Array.isArray(category)) {
        for (const stratagem of category) {
          mergeBaseDetails(stratagem);
          updatedCount++;
        }
      }
    }
  }
  
  fs.writeFileSync(path.join(__dirname, '../stats/stratagem-战备.json'), JSON.stringify(stratagemData, null, 2), 'utf8');
  
  console.log('\n📊 更新统计：');
  console.log(`✅ 基础字段更新：${updatedCount}`);
  console.log(`📁 文件已保存`);
}

main();