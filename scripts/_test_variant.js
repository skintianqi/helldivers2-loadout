
// Simulate the execution context
const console = { log: (...args) => process.stdout.write(args.join(' ') + '\n') };
const document = { getElementById: () => ({ addEventListener: () => {} }) };

const ENEMY_INTEL_TYPE = {
    '轻型': { key: 'light' }, '中型': { key: 'medium' },
    '重型': { key: 'heavy' }, '空中': { key: 'air' },
    'BOSS': { key: 'boss' }
};
const ENEMY_INTEL_FACTION = { terminids: {}, automatons: {}, illuminate: {} };
const ENEMY_ARMOR_TO_APNUM = {};
const VARIANT_ENEMY_DATA_PRESENCE = true;

const VARIANT_ENEMY_DATA = {
    terminids: {
      normal: {
        name: '基础终结族',
        description: '标准虫群，以食腐虫、武斗虫、强袭虫等为主',
        threats: ['虫群数量多', '近战威胁大', '远程酸液攻击'],
        strategy: '使用爆炸武器清杂，重型穿甲武器对付重甲单位',
        enemies: [
          { name: '食腐虫', type: '轻型', threat: '低', weakpoint: '全身', counter: '任意武器', armor: '无' },
          { name: '猛扑虫', type: '轻型', threat: '低', weakpoint: '全身', counter: '任意武器', armor: '无' },
          { name: '酸液食腐虫', type: '轻型', threat: '中', weakpoint: '头部', counter: '中距离武器', armor: '无' },
          { name: '追猎虫', type: '轻型', threat: '中', weakpoint: '全身', counter: '高射速武器', armor: '无' },
          { name: '尖啸虫', type: '轻型', threat: '低', weakpoint: '全身', counter: '击落巢穴', armor: '无' },
          { name: '追踪虫', type: '中型', threat: '高', weakpoint: '全身', counter: '烟雾+高伤害', armor: '无' },
          { name: '武斗虫', type: '中型', threat: '中', weakpoint: '腹部/腿', counter: '霰弹/穿甲', armor: '无' },
          { name: '酸液武斗虫', type: '中型', threat: '中', weakpoint: '腹部/腿', counter: '远程击杀', armor: '无' },
          { name: '终结族指挥官', type: '中型', threat: '高', weakpoint: '全身', counter: '穿甲+火力', armor: '轻型' },
          { name: '虫窝护卫', type: '中型', threat: '高', weakpoint: '背后', counter: '背后击杀', armor: '重型' },
          { name: '抚育喷涌虫', type: '重型', threat: '高', weakpoint: '头部/背部', counter: '爆炸武器', armor: '重型' },
          { name: '强袭虫', type: '重型', threat: '极高', weakpoint: '腹部', counter: '重型穿甲', armor: '重型' },
          { name: '穿刺虫', type: '重型', threat: '高', weakpoint: '全身', counter: '重型穿甲', armor: '重型' },
          { name: '吐酸泰坦', type: 'BOSS', threat: '极高', weakpoint: '全身', counter: '战备/重型穿甲', armor: '重型' }
        ,
          { name: '狂暴武斗虫', type: '中型', threat: '中', weakpoint: '腹部/腿', counter: '霰弹/穿甲', armor: '无' },
          { name: '胆汁喷涌虫', type: '重型', threat: '高', weakpoint: '头部/背部', counter: '爆炸武器', armor: '重型' },
          { name: '阿尔法指挥官', type: '中型', threat: '高', weakpoint: '全身', counter: '穿甲+火力', armor: '轻型' },
          { name: '孢子强袭虫', type: '重型', threat: '极高', weakpoint: '腹部', counter: '重型穿甲', armor: '重型' },
          { name: '巨兽级强袭虫', type: '重型', threat: '极高', weakpoint: '腹部', counter: '重型穿甲', armor: '重型' },
          { name: '蟑龙', type: '空中', threat: '高', weakpoint: '背部翅膀', counter: '对空武器', armor: '重型' },
          { name: '霸王虫', type: 'BOSS', threat: '极高', weakpoint: '全身', counter: '战备/重型穿甲', armor: '重型' }
        ,
          { name: '乱斗者', type: '轻型', threat: '低', weakpoint: '头部', counter: '爆头', armor: '无' },
          { name: '突入者', type: '轻型', threat: '中', weakpoint: '头部/喷气背包', counter: '打掉背包', armor: '无' },
          { name: '强化侦察纵步者', type: '中型', threat: '中', weakpoint: '背部机器人', counter: '重型穿甲', armor: '中型' },
          { name: '巨型炙焰者', type: '重型', threat: '极高', weakpoint: '眼部/背部', counter: 'AT武器/热炸药', armor: '重型' },
          { name: '巨型碾压者', type: '重型', threat: '极高', weakpoint: '眼部/背部', counter: 'AT武器/热炸药', armor: '重型' },
          { name: '战争纵步者', type: '重型', threat: '极高', weakpoint: '背部', counter: '重型穿甲', armor: '重型' },
          { name: '碎裂坦克', type: '重型', threat: '极高', weakpoint: '后部', counter: 'AT武器/手榴弹', armor: '重型' },
          { name: '铁幕坦克', type: '重型', threat: '极高', weakpoint: '后部', counter: 'AT武器/手榴弹', armor: '重型' }
        ,
          { name: '喷气旅士兵', type: '轻型', threat: '低', weakpoint: '喷气背包', counter: '打掉背包', armor: '无' },
          { name: '喷气机枪劫掠者', type: '轻型', threat: '中', weakpoint: '喷气背包', counter: '打掉背包', armor: '无' },
          { name: '喷气巨型炙焰者', type: '重型', threat: '极高', weakpoint: '喷气背包', counter: '打掉背包', armor: '重型' },
          { name: '喷气巨型碾压者', type: '重型', threat: '极高', weakpoint: '喷气背包', counter: '打掉背包', armor: '重型' }
        ,
          { name: '崇高监视者', type: '中型', threat: '高', weakpoint: '全身', counter: '爆炸/高射速', armor: '轻型' },
          { name: '新月监视者', type: '中型', threat: '高', weakpoint: '全身', counter: '爆炸/高射速', armor: '轻型' },
          { name: '刺鲼', type: '空中', threat: '高', weakpoint: '核心发光点', counter: '优先击落', armor: '无' },
          { name: '穿梭舰', type: '空中', threat: '低', weakpoint: '推进器', counter: '击落', armor: '无' },
          { name: '利维坦', type: '重型', threat: '极高', weakpoint: '全身', counter: '重型穿甲', armor: '重型' },
          { name: '光能族母舰', type: 'BOSS', threat: '中', weakpoint: '全身', counter: '战备攻击', armor: '重型' }
        ,
          { name: 'Wretch', type: '轻型', threat: '中', weakpoint: '全身', counter: '任意武器', armor: '无' },
          { name: 'Crusher', type: '重型', threat: '高', weakpoint: '全身', counter: '重型穿甲', armor: '中型' }
        ]
      },
      predator: {
        name: '掠食变体',
        description: '额外刷新掠食追猎虫、掠食追踪虫，更加具有攻击性',
        threats: ['隐形伏击', '跳跃攻击', '追击能力强'],
        strategy: '保持移动，使用中距离武器，注意背后',
        enemies: [
          { name: '掠食追猎虫', type: '中型', threat: '高', weakpoint: '全身', counter: 'SMG/霰弹', armor: '无' },
          { name: '掠食追踪虫', type: '中型', threat: '高', weakpoint: '全身', counter: '电击/眩晕', armor: '无' },
          { name: '食腐虫', type: '轻型', threat: '低', weakpoint: '全身', counter: '任意武器', armor: '无' },
          { name: '武斗虫', type: '中型', threat: '中', weakpoint: '腹部/腿', counter: '霰弹/穿甲', armor: '无' }
        ]
      },
      'spore-burst': {
        name: '孢裂变体',
        description: '孢子类变种，死亡时会爆炸产生孢子云',
        threats: ['死亡爆炸', '孢子云DoT', '群体伤害'],
        strategy: '保持距离击杀，使用火焰/能量武器避免爆炸',
        enemies: [
          { name: '孢裂食腐虫', type: '轻型', threat: '中', weakpoint: '全身', counter: '火焰/能量', armor: '无' },
          { name: '孢裂追猎虫', type: '轻型', threat: '中', weakpoint: '全身', counter: '火焰/能量', armor: '无' },
          { name: '孢裂武斗虫', type: '中型', threat: '高', weakpoint: '头部', counter: '火焰/能量', armor: '无' },
          { name: '孢裂泰坦', type: 'BOSS', threat: '极高', weakpoint: '全身', counter: '战备/重型穿甲', armor: '重型' }
        ]
      },
      rupture: {
        name: '爆裂变体',
        description: '穴居变种，从地下突然钻出攻击',
        threats: ['突然袭击', '地下钻出', '位置不确定性'],
        strategy: '注意地面动静，保持警戒，使用范围武器',
        enemies: [
          { name: '爆裂武斗虫', type: '中型', threat: '高', weakpoint: '侧面/背后', counter: '爆炸武器', armor: '中型' },
          { name: '爆裂喷涌虫', type: '重型', threat: '高', weakpoint: '头部', counter: '爆炸武器', armor: '重型' },
          { name: '爆裂强袭虫', type: '重型', threat: '极高', weakpoint: '腹部', counter: '重型穿甲', armor: '重型' }
        ]
      }
    },
    automatons: {
      normal: {
        name: '基础机器人',
        description: '标准机器人部队，以士兵机、劫掠者、蹂躏者为主',
        threats: ['远程火力', '重型装甲', '空投增援'],
        strategy: '使用电弧/等离子武器，优先破坏指挥单位',
        enemies: [
          { name: '士兵机', type: '轻型', threat: '低', weakpoint: '头部', counter: '爆头', armor: '无' },
          { name: '劫掠者', type: '轻型', threat: '低', weakpoint: '头部', counter: '爆头', armor: '无' },
          { name: '机枪劫掠者', type: '轻型', threat: '中', weakpoint: '头部', counter: '爆头', armor: '无' },
          { name: '火箭掠夺者', type: '轻型', threat: '中', weakpoint: '头部', counter: '爆头', armor: '无' },
          { name: '蹂躏者', type: '中型', threat: '中', weakpoint: '头部', counter: '中距离武器', armor: '轻型' },
          { name: '机械统帅', type: '中型', threat: '高', weakpoint: '全身', counter: '优先击杀', armor: '轻型' },
          { name: '侦察纵步者', type: '中型', threat: '中', weakpoint: '背部机器人', counter: '重型穿甲', armor: '中型' },
          { name: '狂暴者', type: '中型', threat: '高', weakpoint: '头部/胸部', counter: '高射速', armor: '无' },
          { name: '重型蹂躏者', type: '重型', threat: '高', weakpoint: '背部背包', counter: '绕后破坏', armor: '重型' },
          { name: '火箭蹂躏者', type: '中型', threat: '高', weakpoint: '头部/腹部', counter: '爆炸武器', armor: '中型' },
          { name: '巨型无畏者', type: '重型', threat: '极高', weakpoint: '眼部/背部', counter: 'AT武器/热炸药', armor: '重型' },
          { name: '湮灭坦克', type: '重型', threat: '极高', weakpoint: '后部', counter: 'AT武器/手榴弹', armor: '重型' },
          { name: '移动工厂', type: '重型', threat: '极高', weakpoint: '眼部/底部', counter: '重型战备', armor: '重型' },
          { name: '炮艇', type: '空中', threat: '极高', weakpoint: '推进器', counter: 'AT武器', armor: '重型' },
          { name: '运输船', type: '空中', threat: '低', weakpoint: '推进器', counter: '击落', armor: '无' }
        ]
      },
      predator: {
        name: '喷气旅',
        description: '装备喷气背包的机器人，能够跳跃远距离',
        threats: ['机动跳跃', '立体攻击', '快速突进'],
        strategy: '注意上方和侧翼，使用高射速武器',
        enemies: [
          { name: '喷气机械统帅', type: '轻型', threat: '中', weakpoint: '喷气背包', counter: '打掉背包', armor: '无' },
          { name: '喷气蹂躏者', type: '中型', threat: '高', weakpoint: '喷气背包', counter: '打掉背包', armor: '中型' },
          { name: '喷气巨型碾压者', type: '重型', threat: '极高', weakpoint: '喷气背包', counter: '打掉背包', armor: '重型' }
        ]
      },
      'spore-burst': {
        name: '炽灼部队',
        description: '火焰类机器人，装备火焰喷射器和燃烧武器',
        threats: ['火焰伤害', '持续灼烧', '近距离危险'],
        strategy: '保持距离，使用电弧武器，避免近身',
        enemies: [
          { name: '炙焰装甲兵', type: '轻型', threat: '中', weakpoint: '背部气罐', counter: '打掉气罐', armor: '无' },
          { name: '烈焰机枪蹂躏者', type: '中型', threat: '高', weakpoint: '背部气罐', counter: '打掉气罐', armor: '中型' },
          { name: '烈焰蹂躏者', type: '中型', threat: '高', weakpoint: '头部/腹部', counter: '头部击杀', armor: '中型' },
          { name: '烈焰火箭劫掠者', type: '中型', threat: '高', weakpoint: '头部/腹部', counter: '头部击杀', armor: '中型' },
          { name: '巨型烈焰轰炸者', type: '重型', threat: '极高', weakpoint: '全身', counter: '爆炸/热炸药', armor: '重型' }
        ]
      },
      rupture: {
        name: '生化人军团',
        description: '机械增强的人类士兵，装备特殊武器',
        threats: ['精确射击', '战术配合', '智能目标'],
        strategy: '使用重型穿甲武器，优先击杀指挥官',
        enemies: [
          { name: '激进先锋', type: '中型', threat: '中', weakpoint: '头部', counter: '爆头', armor: '轻型' },
          { name: '惑乱者', type: '中型', threat: '高', weakpoint: '头部', counter: '快速接近', armor: '中型' },
          { name: '噪轰引擎', type: '重型', threat: '高', weakpoint: '全身', counter: '重型穿甲', armor: '重型' }
        ]
      }
    },
    illuminate: {
      normal: {
        name: '基础光能族',
        description: '标准光能族部队，以无票者、守望者、监视者为主',
        threats: ['能量护盾', '空中单位', '群体冲锋'],
        strategy: '使用爆炸武器破盾，注意空中目标',
        enemies: [
          { name: '无票者', type: '轻型', threat: '低', weakpoint: '头部', counter: '爆头', armor: '无' },
          { name: '守望者', type: '空中', threat: '中', weakpoint: '核心发光点', counter: '优先击落', armor: '无' },
          { name: '监视者', type: '中型', threat: '中', weakpoint: '全身', counter: '爆炸/高射速', armor: '轻型' },
          { name: '新月监视者', type: '中型', threat: '高', weakpoint: '全身', counter: '爆炸/高射速', armor: '轻型' },
          { name: '猎杀器', type: '重型', threat: '极高', weakpoint: '护盾发生器', counter: '破坏护盾', armor: '重型' },
          { name: '肉瘤体', type: '重型', threat: '极高', weakpoint: '全身', counter: '爆炸武器', armor: '重型' }
        ]
      },
      predator: {
        name: '占领者',
        description: '有人驾驶的光能族战争机器，火力更强',
        threats: ['重型护甲', '等离子武器', '高伤害'],
        strategy: '使用重型穿甲武器，优先攻击驾驶员',
        enemies: [
          { name: '证真者', type: '中型', threat: '高', weakpoint: '全身', counter: '爆炸/高射速', armor: '中型' },
          { name: '御门者', type: '重型', threat: '极高', weakpoint: '全身', counter: '重型穿甲', armor: '重型' },
          { name: '突入者', type: '空中', threat: '中', weakpoint: '核心发光点', counter: '优先击落', armor: '无' }
        ]
      },
      'spore-burst': {
        name: '无脑群盲',
        description: '极端数量的光能族，以无票者和肉瘤体为主',
        threats: ['数量压制', '群体冲锋', '肉瘤体爆炸'],
        strategy: '使用爆炸武器清群，保持移动',
        enemies: [
          { name: '无票者', type: '轻型', threat: '低', weakpoint: '头部', counter: '爆头', armor: '无' },
          { name: '肉瘤体', type: '重型', threat: '极高', weakpoint: '全身', counter: '爆炸武器', armor: '重型' }
        ]
      }
    }
  }

// Count entries
const allEnemies = [];
for (const [faction, variants] of Object.entries(VARIANT_ENEMY_DATA)) {
    for (const [vKey, vData] of Object.entries(variants)) {
        for (const e of (vData.enemies || [])) {
            allEnemies.push(e.name);
        }
    }
}
console.log('Total enemies in VARIANT:', allEnemies.length);
console.log('First 5:', allEnemies.slice(0, 5));
console.log('Last 5:', allEnemies.slice(-5));
console.log('RESULT: SYNTAX OK');
