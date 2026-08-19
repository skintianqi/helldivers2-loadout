const axios = require('axios');
const { fetchWikiPages, parseWikiData } = require('../fetch');
const { mergeAllDetails } = require('../merge');
const { translateAll } = require('../translate');
const generateDataManual = require('../generate/generateDataManual');
const { generateLoadoutGuide } = require('../loadout/loadoutGenerator');
const { incrementVersion, addChangelog, updateWikiSnapshot, getUpdateStatus } = require('./versionManager');

const WIKI_URL = 'https://helldivers.wiki.gg/wiki/List_of_weapons';
let updateInterval = null;
let isUpdating = false;

function calculateHash(content) {
  const crypto = require('crypto');
  return crypto.createHash('md5').update(content).digest('hex');
}

async function checkWikiUpdate(force = false) {
  try {
    console.log('🔍 正在检查 Wiki 更新...');
    const response = await axios.get(WIKI_URL, {
      headers: { 
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Cache-Control': 'max-age=0'
      }
    });
    
    const contentHash = calculateHash(response.data);
    const lastModified = response.headers['last-modified'];
    
    const status = getUpdateStatus();
    const hasUpdate = force || !status.wikiSnapshot.contentHash || 
                      status.wikiSnapshot.contentHash !== contentHash;
    
    return {
      hasUpdate,
      lastModified,
      contentHash,
      localSnapshot: status.wikiSnapshot,
      networkAvailable: true
    };
  } catch (error) {
    console.warn('⚠️ 无法连接 Wiki 服务器:', error.message);
    
    const status = getUpdateStatus();
    const hoursSinceLastUpdate = status.hoursSinceLastUpdate;
    const suggestUpdate = hoursSinceLastUpdate !== null && hoursSinceLastUpdate > 24;
    
    return {
      hasUpdate: force || suggestUpdate,
      error: error.message,
      networkAvailable: false,
      suggestUpdate,
      hoursSinceLastUpdate,
      localSnapshot: status.wikiSnapshot
    };
  }
}

async function performFullUpdate() {
  if (isUpdating) {
    console.log('⏳ 更新正在进行中，请稍后...');
    return { success: false, message: '更新正在进行中' };
  }
  
  isUpdating = true;
  const startTime = new Date();
  
  try {
    console.log('\n🚀 开始自动更新...');
    
    console.log('\n--- 1. 抓取 Wiki 页面 ---');
    await fetchWikiPages();
    
    console.log('\n--- 2. 解析数据 ---');
    parseWikiData();
    
    console.log('\n--- 3. 合并详细数据 ---');
    mergeAllDetails();
    
    console.log('\n--- 4. 翻译数据 ---');
    const results = translateAll();
    generateDataManual(results.enemies, results.weapons, results.stratagems, results.armor, results.missions);
    
    console.log('\n--- 5. 生成配装指南 ---');
    generateLoadoutGuide('n10');
    
    const checkResult = await checkWikiUpdate();
    updateWikiSnapshot({
      lastModified: checkResult.lastModified,
      contentHash: checkResult.contentHash
    });
    
    const version = incrementVersion('minor');
    addChangelog(`自动更新数据至版本 ${version.version}`);
    
    const endTime = new Date();
    const duration = Math.floor((endTime - startTime) / 1000);
    
    console.log(`\n🎉 更新完成！版本: ${version.version}`);
    console.log(`⏱️ 耗时: ${duration} 秒`);
    console.log(`📅 更新时间: ${new Date().toLocaleString('zh-CN')}`);
    
    return {
      success: true,
      version: version.version,
      duration,
      message: `更新成功！版本: ${version.version}`
    };
  } catch (error) {
    console.error('❌ 更新失败:', error.message);
    return {
      success: false,
      message: `更新失败: ${error.message}`
    };
  } finally {
    isUpdating = false;
  }
}

function startAutoUpdateSchedule(hours = 24) {
  if (updateInterval) {
    clearInterval(updateInterval);
  }
  
  const intervalMs = hours * 60 * 60 * 1000;
  console.log(`⏰ 定时更新已启动，每 ${hours} 小时检查一次`);
  
  updateInterval = setInterval(async () => {
    console.log(`\n📋 定时检查更新 (${new Date().toLocaleString('zh-CN')})`);
    const checkResult = await checkWikiUpdate();
    
    if (checkResult.hasUpdate) {
      console.log('📢 检测到 Wiki 更新，开始自动更新...');
      await performFullUpdate();
    } else {
      console.log('✅ 暂无更新');
    }
  }, intervalMs);
  
  return updateInterval;
}

function stopAutoUpdateSchedule() {
  if (updateInterval) {
    clearInterval(updateInterval);
    updateInterval = null;
    console.log('⏹️ 定时更新已停止');
  }
}

function getUpdateState() {
  return {
    isUpdating,
    scheduleActive: updateInterval !== null,
    status: getUpdateStatus()
  };
}

module.exports = {
  checkWikiUpdate,
  performFullUpdate,
  startAutoUpdateSchedule,
  stopAutoUpdateSchedule,
  getUpdateState
};