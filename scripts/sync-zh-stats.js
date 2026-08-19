const fs = require('fs');
const path = require('path');

const sourcePath = path.join(__dirname, '../stats/weapon-武器.json');
const targetPath = path.join(__dirname, '../zh-stats/weapon-武器.json');

const sourceData = JSON.parse(fs.readFileSync(sourcePath, 'utf-8'));

function syncCategory(category) {
  return category.map(weapon => {
    const synced = {};
    for (const [key, value] of Object.entries(weapon)) {
      if (key === 'name') {
        synced['nameEn'] = value;
      } else if (key === 'nameZh') {
        synced['name'] = value;
      } else {
        synced[key] = value;
      }
    }
    return synced;
  });
}

const targetData = {};
for (const [primaryKey, primaryValue] of Object.entries(sourceData)) {
  targetData[primaryKey] = {};
  for (const [categoryKey, categoryValue] of Object.entries(primaryValue)) {
    targetData[primaryKey][categoryKey] = syncCategory(categoryValue);
  }
}

fs.writeFileSync(targetPath, JSON.stringify(targetData, null, 2), 'utf-8');

console.log('✅ zh-stats/weapon-武器.json 同步完成');
