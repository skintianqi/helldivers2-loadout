const { getZhStatsFilePath } = require('../utils/paths');
const { writeMarkdownFile } = require('../utils/fileHelper');

function generateDataManual(enemies, weapons, stratagems, armor, missions, boosters) {
  let md = '# Helldivers 2 数据手册\n\n';
  
  md += generateEnemySection(enemies);
  md += generateWeaponSection(weapons);
  md += generateArmorSection(armor);
  md += generateStratagemSection(stratagems);
  md += generateMissionSection(missions);
  md += generateBoosterSection(boosters);
  
  writeMarkdownFile(getZhStatsFilePath('helldivers2-data-manual.md'), md);
  console.log('✅ Markdown手册生成完成');
}

function generateEnemySection(enemies) {
  let md = '## 👾 敌人\n\n';
  for (const [, faction] of Object.entries(enemies)) {
    md += `### ${faction.name}\n\n`;
    for (const subfaction of faction.subfactions) {
      md += `#### ${subfaction.name}\n\n`;
      
      for (const enemy of subfaction.enemies) {
        md += `##### ${enemy.name} (${enemy.nameEn})\n\n`;
        if (enemy.description) {
          md += `> ${enemy.description}\n\n`;
        }
        
        md += '**基本信息**\n\n';
        md += '| 属性 | 值 |\n';
        md += '| :--- | :--- |\n';
        md += `| 阵营 | ${enemy.faction || '-'} |\n`;
        md += `| 最低难度 | ${enemy.minimumDifficulty || '-'} |\n`;
        md += `| 体型等级 | ${enemy.sizeClass || '-'} |\n`;
        md += `| 伤害类型 | ${enemy.damageType || '-'} |\n`;
        md += `| 火焰伤害倍率 | ${enemy.fireDamageMultiplier || '-'} |\n`;
        
        md += '\n**属性**\n\n';
        md += '| 属性 | 值 |\n';
        md += '| :--- | :--- |\n';
        md += `| 生命值 | ${typeof enemy.health === 'number' ? enemy.health : (enemy.health || '-')} |\n`;
        md += `| 伤害 | ${typeof enemy.damage === 'object' ? JSON.stringify(enemy.damage) : (enemy.damage || '-')} |\n`;
        md += `| 护甲 | ${enemy.armor || '-'} |\n`;
        if (enemy.weaknesses && enemy.weaknesses.length > 0) {
          md += `| 弱点 | ${enemy.weaknesses.join(', ')} |\n`;
        }
        if (enemy.resistances && enemy.resistances.length > 0) {
          md += `| 抗性 | ${enemy.resistances.join(', ')} |\n`;
        }
        
        md += '\n**行为**\n\n';
        md += `${enemy.behavior || '-'} \n\n`;
        
        md += '**生成方式**\n\n';
        md += `${enemy.spawning || '-'} \n\n`;
        
        if (enemy.anatomy && enemy.anatomy.length > 0) {
          md += '**身体部位**\n\n';
          md += '| 部位名称 | 生命值 | 护甲 | 位置 | 耐久度 | %至主体 | 是否致命 |\n';
          md += '| :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n';
          for (const part of enemy.anatomy) {
            md += `| ${part.part || '-'} | ${part.health || '-'} | ${part.armor || '-'} | ${part.location || '-'} | ${part.durable || '-'} | ${part.toMain || '-'} | ${part.fatal || '-'} |\n`;
          }
          md += '\n';
        }
        
        md += '---\n\n';
      }
    }
  }
  return md;
}

function generateWeaponSection(weapons) {
  let md = '## 🔫 武器\n\n';
  const weaponCategoryNames = {
    'primary': '主武器',
    'secondary': '副武器',
    'throwable': '投掷物',
    'support': '支援武器'
  };
  const weaponSubcategoryNames = {
    'assaultRifle': '突击步枪',
    'marksmanRifle': '狙击步枪',
    'submachineGun': '冲锋枪',
    'shotgun': '霰弹枪',
    'energy': '能量武器',
    'special': '特殊武器',
    'explosive': '爆炸武器',
    'pistol': '手枪',
    'melee': '近战武器',
    'standard': '标准'
  };
  
  for (const [categoryKey, category] of Object.entries(weapons)) {
    md += `### ${weaponCategoryNames[categoryKey] || categoryKey}\n\n`;
    for (const [subcategoryKey, subcategory] of Object.entries(category)) {
      if (!Array.isArray(subcategory) || subcategory.length === 0) continue;
      md += `#### ${weaponSubcategoryNames[subcategoryKey] || subcategoryKey}\n\n`;
      
      for (const weapon of subcategory) {
        md += `##### ${weapon.name} (${weapon.nameEn})\n\n`;
        if (weapon.description) {
          md += `> ${weapon.description}\n\n`;
        }
        
        md += '**基本属性**\n\n';
        md += '| 属性 | 值 |\n';
        md += '| :--- | :--- |\n';
        md += `| 类别 | ${weapon.category || '-'} |\n`;
        md += `| 武器类型 | ${weapon.weaponType || '-'} |\n`;
        md += `| 发射模式 | ${weapon.firingModes || '-'} |\n`;
        md += `| 特性 | ${weapon.traits || '-'} |\n`;
        md += `| 伤害 | ${typeof weapon.damage === 'object' ? JSON.stringify(weapon.damage) : weapon.damage || '-'} |\n`;
        md += `| 护甲伤害 | ${typeof weapon.armorDamage === 'object' ? JSON.stringify(weapon.armorDamage) : weapon.armorDamage || '-'} |\n`;
        md += `| 穿甲等级 | ${typeof weapon.armorPenetration === 'object' ? JSON.stringify(weapon.armorPenetration) : weapon.armorPenetration || '-'} |\n`;
        md += `| 射速 | ${typeof weapon.fireRate === 'object' ? JSON.stringify(weapon.fireRate) : weapon.fireRate || '-'} |\n`;
        md += `| DPS | ${typeof weapon.dps === 'object' ? JSON.stringify(weapon.dps) : weapon.dps || '-'} |\n`;
        md += `| 弹夹容量 | ${typeof weapon.magazineSize === 'object' ? JSON.stringify(weapon.magazineSize) : weapon.magazineSize || '-'} |\n`;
        md += `| 备用弹匣 | ${weapon.reserveMagazines || '-'} |\n`;
        md += `| 解锁等级 | ${weapon.unlockLevel || '-'} |\n`;
        md += `| 战券 | ${weapon.warbond || '-'} |\n`;
        md += `| 来源 | ${weapon.source || '-'} |\n`;
        
        md += '\n**操控属性**\n\n';
        md += '| 属性 | 值 |\n';
        md += '| :--- | :--- |\n';
        md += `| 人机工程学 | ${weapon.ergonomics || '-'} |\n`;
        md += `| 后座力 | ${typeof weapon.recoil === 'object' ? JSON.stringify(weapon.recoil) : weapon.recoil || '-'} |\n`;
        md += `| 水平后座 | ${typeof weapon.horizontalRecoil === 'object' ? JSON.stringify(weapon.horizontalRecoil) : weapon.horizontalRecoil || '-'} |\n`;
        md += `| 垂直后座 | ${typeof weapon.verticalRecoil === 'object' ? JSON.stringify(weapon.verticalRecoil) : weapon.verticalRecoil || '-'} |\n`;
        md += `| 散布 | ${typeof weapon.spread === 'object' ? JSON.stringify(weapon.spread) : weapon.spread || '-'} |\n`;
        md += `| 晃动 | ${weapon.sway || '-'} |\n`;
        md += `| 初始弹匣 | ${weapon.startingMags || '-'} |\n`;
        md += `| 补给弹匣 | ${weapon.magsFromSupply || '-'} |\n`;
        md += `| 弹药箱弹匣 | ${weapon.magsFromAmmoBox || '-'} |\n`;
        
        if (weapon.projectileMass || weapon.projectileVelocity) {
          md += '\n**弹药属性**\n\n';
          md += '| 属性 | 值 |\n';
          md += '| :--- | :--- |\n';
          md += `| 弹丸质量 | ${weapon.projectileMass || '-'} |\n`;
          md += `| 初速 | ${weapon.projectileVelocity || '-'} |\n`;
          md += `| 阻力系数 | ${weapon.dragFactor || '-'} |\n`;
          md += `| 重力系数 | ${weapon.gravityFactor || '-'} |\n`;
          md += `| 穿甲减速 | ${weapon.penetrationSlowdown || '-'} |\n`;
          md += `| 正面穿甲 | ${weapon.directPenetration || '-'} |\n`;
          md += `| 小角度穿甲 | ${weapon.slightAnglePenetration || '-'} |\n`;
          md += `| 大角度穿甲 | ${weapon.largeAnglePenetration || '-'} |\n`;
          md += `| 极限角度穿甲 | ${weapon.extremeAnglePenetration || '-'} |\n`;
        }
        
        if (weapon.demolitionsForce || weapon.staggerForce || weapon.pushForce) {
          md += '\n**特殊效果**\n\n';
          md += '| 属性 | 值 |\n';
          md += '| :--- | :--- |\n';
          md += `| 爆破力 | ${weapon.demolitionsForce || '-'} |\n`;
          md += `| 击晕力 | ${weapon.staggerForce || '-'} |\n`;
          md += `| 推力 | ${weapon.pushForce || '-'} |\n`;
          if (weapon.specialEffect) {
            md += `| 特殊效果 | ${weapon.specialEffect} |\n`;
          }
        }
        
        if (weapon.attachments) {
          const attachmentNames = {
            optics: '光学瞄具',
            magazine: '弹匣',
            muzzle: '枪口装置',
            underbarrel: '下挂配件'
          };
          for (const [attType, atts] of Object.entries(weapon.attachments)) {
            if (atts && atts.length > 0) {
              md += `\n**${attachmentNames[attType] || attType}**\n\n`;
              md += '| 名称 | 解锁等级 | 解锁成本 | 效果 |\n';
              md += '| :--- | :--- | :--- | :--- |\n';
              for (const att of atts) {
                md += `| ${att.name || '-'} | ${att.unlockLevel || '-'} | ${att.unlockCost || '-'} | ${att.effect || '-'} |\n`;
              }
            }
          }
        }
        
        if (weapon.tacticalInfo) {
          md += `\n**战术信息**\n\n${weapon.tacticalInfo}\n\n`;
        }
        
        md += '\n---\n\n';
      }
    }
  }
  return md;
}

function generateArmorSection(armor) {
  let md = '## 🛡️ 护甲\n\n';
  for (const [, category] of Object.entries(armor)) {
    md += `### ${category.name}\n\n`;
    md += `> ${category.description}\n\n`;
    md += '| 中文名称 | 英文名称 | 护甲类型 | 被动能力 | 护甲等级 | 移动速度 | 负重容量 | 特殊效果 | 解锁勋章 | 头盔勋章 | 战券 |\n';
    md += '| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n';
    for (const item of category.items) {
      md += `| ${item.name} | ${item.nameEn} | ${item.armorType || '-'} | ${item.passiveAbility || '-'} | ${item.armorRating || '-'} | ${item.movementSpeed || '-'} | ${item.weightCapacity || '-'} | ${item.specialEffect || '-'} | ${item.unlockMedals || '-'} | ${item.helmetMedals || '-'} | ${item.warbond || '-'} |\n`;
    }
    md += '\n';
  }
  return md;
}

function generateStratagemSection(stratagems) {
  let md = '## 📋 战备\n\n';
  const stratagemCategoryNames = {
    'offensive': '进攻战备',
    'defensive': '防御战备',
    'support': '支援战备'
  };
  const stratagemSubcategoryNames = {
    'orbital': '轨道支援',
    'eagle': '飞鹰支援',
    'supportWeapon': '支援武器',
    'barrier': '护盾',
    'mine': '地雷',
    'medical': '医疗',
    'vehicle': '载具/装备'
  };
  
  for (const [categoryKey, category] of Object.entries(stratagems)) {
    md += `### ${stratagemCategoryNames[categoryKey] || categoryKey}\n\n`;
    for (const [subcategoryKey, subcategory] of Object.entries(category)) {
      if (!Array.isArray(subcategory) || subcategory.length === 0) continue;
      md += `#### ${stratagemSubcategoryNames[subcategoryKey] || subcategoryKey}\n\n`;
      
      for (const stratagem of subcategory) {
        md += `##### ${stratagem.name} (${stratagem.nameEn})\n\n`;
        if (stratagem.description) {
          md += `> ${stratagem.description}\n\n`;
        }
        
        md += '**基本信息**\n\n';
        md += '| 属性 | 值 |\n';
        md += '| :--- | :--- |\n';
        md += `| 类型 | ${stratagem.type || '-'} |\n`;
        md += `| 来源 | ${stratagem.source || '-'} |\n`;
        md += `| 解锁等级 | ${stratagem.unlockLevel || '-'} |\n`;
        md += `| 成本 | ${stratagem.cost || '-'} |\n`;
        md += `| 战备代码 | ${stratagem.stratagemCode || '-'} |\n`;
        
        md += '\n**战备统计**\n\n';
        md += '| 属性 | 值 |\n';
        md += '| :--- | :--- |\n';
        if (stratagem.callInTime) {
          md += `| 呼叫时间（标准） | ${stratagem.callInTime.standard || '-'} |\n`;
          md += `| 呼叫时间（升级后） | ${stratagem.callInTime.upgraded || '-'} |\n`;
        }
        md += `| 使用次数 | ${stratagem.uses || stratagem.maxUses || '-'} |\n`;
        if (stratagem.cooldown) {
          if (typeof stratagem.cooldown === 'object') {
            md += `| 冷却时间（标准） | ${stratagem.cooldown.standard || '-'} |\n`;
            md += `| 冷却时间（士气加成） | ${stratagem.cooldown.withAugmentation || '-'} |\n`;
          } else {
            md += `| 冷却时间 | ${stratagem.cooldown} |\n`;
          }
        }
        
        md += '\n**属性**\n\n';
        md += '| 属性 | 值 |\n';
        md += '| :--- | :--- |\n';
        const damage = typeof stratagem.damage === 'object' ? JSON.stringify(stratagem.damage) : stratagem.damage;
        md += `| 伤害 | ${damage || '-'} |\n`;
        const armorPen = typeof stratagem.armorPenetration === 'object' ? JSON.stringify(stratagem.armorPenetration) : stratagem.armorPenetration;
        md += `| 穿甲 | ${armorPen || '-'} |\n`;
        if (stratagem.fireRate) {
          const fireRate = typeof stratagem.fireRate === 'object' ? JSON.stringify(stratagem.fireRate) : stratagem.fireRate;
          md += `| 射速 | ${fireRate} |\n`;
        }
        if (stratagem.magazineSize) {
          const magSize = typeof stratagem.magazineSize === 'object' ? JSON.stringify(stratagem.magazineSize) : stratagem.magazineSize;
          md += `| 弹匣容量 | ${magSize} |\n`;
        }
        md += `| 爆炸半径 | ${stratagem.blastRadius || stratagem.radius || '-'} |\n`;
        if (stratagem.shieldHealth) {
          md += `| 护盾生命值 | ${stratagem.shieldHealth} |\n`;
        }
        
        if (stratagem.specialEffect) {
          md += `\n**特殊效果**\n\n${stratagem.specialEffect}\n\n`;
        }
        
        if (stratagem.tacticalInfo) {
          md += `**战术信息**\n\n${stratagem.tacticalInfo}\n\n`;
        }
        
        md += '---\n\n';
      }
    }
  }
  return md;
}

function generateMissionSection(missions) {
  let md = '## 🎯 任务\n\n';
  for (const [, category] of Object.entries(missions)) {
    md += `### ${category.name}\n\n`;
    md += `> ${category.description}\n\n`;
    md += '| 中文名称 | 英文名称 | 描述 | 难度 | 时长 | 目标类型 | 敌人类型 | 推荐装备 | 奖励 |\n';
    md += '| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n';
    for (const item of category.items) {
      md += `| ${item.name} | ${item.nameEn} | ${item.description || '-'} | ${item.difficulty || '-'} | ${item.duration || '-'} | ${item.objectiveType || '-'} | ${item.enemies || '-'} | ${item.recommendedLoadout || '-'} | ${item.rewards || '-'} |\n`;
    }
    md += '\n';
  }
  return md;
}

function generateBoosterSection(boosters) {
  if (!boosters || !boosters.boosters || boosters.boosters.length === 0) {
    return '';
  }
  
  let md = '## ⚡ 空间强化\n\n';
  md += '| 中文名称 | 英文名称 | 描述 | 战券 | 价格 |\n';
  md += '| :--- | :--- | :--- | :--- | :--- |\n';
  for (const booster of boosters.boosters) {
    md += `| ${booster.name || '-'} | ${booster.nameEn || '-'} | ${booster.description || '-'} | ${booster.warbond || '-'} | ${booster.price || '-'} |\n`;
  }
  md += '\n';
  return md;
}

module.exports = generateDataManual;