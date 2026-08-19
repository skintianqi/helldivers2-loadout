const { fetch, translate, merge, generate, loadout, update } = require('./src');

async function main() {
  const args = process.argv.slice(2);
  const command = args[0];
  
  console.log('🚀 Helldivers 2 数据管理工具\n');
  
  switch (command) {
    case 'fetch':
      await fetch.fetchWikiPages();
      break;
      
    case 'parse':
      fetch.parseWikiData();
      break;
      
    case 'merge':
      merge.mergeAllDetails();
      break;
      
    case 'translate':
      const results = translate.translateAll();
      generate.generateDataManual(results.enemies, results.weapons, results.stratagems, results.armor, results.missions);
      break;
      
    case 'loadout':
      const difficulty = args[1] || 'n10';
      merge.mergeThrowableDetails();
      loadout.generateLoadoutGuide(difficulty);
      break;
      
    case 'all':
      console.log('📋 执行完整流程：抓取 → 解析 → 合并 → 翻译 → 生成配装\n');
      
      console.log('\n--- 1. 抓取 Wiki 页面 ---');
      await fetch.fetchWikiPages();
      
      console.log('\n--- 2. 解析数据 ---');
      fetch.parseWikiData();
      
      console.log('\n--- 3. 合并详细数据 ---');
      merge.mergeAllDetails();
      
      console.log('\n--- 4. 翻译数据 ---');
      const transResults = translate.translateAll();
      generate.generateDataManual(transResults.enemies, transResults.weapons, transResults.stratagems, transResults.armor, transResults.missions);
      
      console.log('\n--- 5. 生成配装指南 ---');
      loadout.generateLoadoutGuide('n10');
      
      console.log('\n🎉 完整流程执行完成！');
      break;
      
    case 'update':
      console.log('📋 执行更新流程：合并 → 翻译 → 生成配装\n');
      
      console.log('\n--- 1. 合并详细数据 ---');
      merge.mergeAllDetails();
      
      console.log('\n--- 2. 翻译数据 ---');
      const updateResults = translate.translateAll();
      generate.generateDataManual(updateResults.enemies, updateResults.weapons, updateResults.stratagems, updateResults.armor, updateResults.missions);
      
      console.log('\n--- 3. 生成配装指南 ---');
      loadout.generateLoadoutGuide('n10');
      
      console.log('\n🎉 更新流程执行完成！');
      break;
      
    case 'check-update':
      console.log('🔍 检查 Wiki 更新...\n');
      const checkResult = await update.autoUpdate.checkWikiUpdate();
      console.log(JSON.stringify(checkResult, null, 2));
      
      if (checkResult.hasUpdate) {
        if (checkResult.suggestUpdate) {
          console.log('\n📢 上次更新已超过24小时，建议手动更新！');
        } else {
          console.log('\n📢 检测到 Wiki 更新！运行 "node main.js auto-update" 进行自动更新');
        }
      } else if (!checkResult.networkAvailable) {
        console.log('\n⚠️ 网络不可用，无法检查远程更新');
        if (checkResult.hoursSinceLastUpdate !== null) {
          console.log(`   上次更新: ${checkResult.hoursSinceLastUpdate} 小时前`);
        }
      } else {
        console.log('\n✅ 当前数据已是最新');
      }
      break;
      
    case 'auto-update':
      console.log('🚀 执行自动更新流程...\n');
      const autoResult = await update.autoUpdate.performFullUpdate();
      console.log('\n📊 更新结果:', autoResult.message);
      break;
      
    case 'watch':
      const watchHours = args[1] ? parseInt(args[1]) : 24;
      console.log(`⏰ 启动定时更新服务，每 ${watchHours} 小时检查一次...\n`);
      update.autoUpdate.startAutoUpdateSchedule(watchHours);
      console.log('按 Ctrl+C 停止服务');
      process.stdin.resume();
      break;
      
    case 'server':
      const serverPort = args[1] ? parseInt(args[1]) : 3000;
      console.log(`🌐 启动更新API服务器...\n`);
      update.updateServer.createServer(serverPort);
      console.log('按 Ctrl+C 停止服务');
      process.stdin.resume();
      break;
      
    case 'status':
      console.log('📊 当前更新状态:\n');
      const status = update.autoUpdate.getUpdateState();
      console.log(JSON.stringify(status, null, 2));
      break;
      
    default:
      console.log('📖 使用方法:');
      console.log('  node main.js fetch          - 抓取 Wiki 页面数据');
      console.log('  node main.js parse          - 解析 Wiki 数据');
      console.log('  node main.js merge          - 合并详细数据');
      console.log('  node main.js translate      - 翻译数据并生成手册');
      console.log('  node main.js loadout [难度] - 生成配装指南（默认 n10）');
      console.log('  node main.js all            - 执行完整流程');
      console.log('  node main.js update         - 执行更新流程（合并+翻译+配装）');
      console.log('');
      console.log('🔄 自动更新命令:');
      console.log('  node main.js check-update   - 检查 Wiki 是否有更新');
      console.log('  node main.js auto-update    - 执行自动更新流程');
      console.log('  node main.js watch [小时]   - 启动定时更新（默认24小时）');
      console.log('  node main.js server [端口]  - 启动更新API服务器（默认3000）');
      console.log('  node main.js status         - 查看当前更新状态');
      break;
  }
}

main().catch(err => {
  console.error('❌ 执行失败:', err.message);
  process.exit(1);
});