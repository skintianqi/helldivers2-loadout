const http = require('http');
const { performFullUpdate, checkWikiUpdate, startAutoUpdateSchedule, stopAutoUpdateSchedule, getUpdateState } = require('./autoUpdate');
const { getUpdateStatus } = require('./versionManager');

let server = null;

function createServer(port = 3000) {
  server = http.createServer(async (req, res) => {
    res.setHeader('Content-Type', 'application/json; charset=utf-8');
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST');
    
    const { method, url } = req;
    
    if (method === 'OPTIONS') {
      res.writeHead(200);
      res.end();
      return;
    }
    
    try {
      let body = '';
      await new Promise((resolve) => {
        req.on('data', chunk => body += chunk);
        req.on('end', resolve);
      });
      
      let jsonBody = {};
      if (body) {
        jsonBody = JSON.parse(body);
      }
      
      switch (url) {
        case '/api/status':
          res.writeHead(200);
          res.end(JSON.stringify(getUpdateState(), null, 2));
          break;
          
        case '/api/check-update':
          const checkResult = await checkWikiUpdate();
          res.writeHead(200);
          res.end(JSON.stringify(checkResult, null, 2));
          break;
          
        case '/api/update':
          const updateResult = await performFullUpdate();
          res.writeHead(updateResult.success ? 200 : 500);
          res.end(JSON.stringify(updateResult, null, 2));
          break;
          
        case '/api/start-schedule':
          const hours = jsonBody.hours || 24;
          startAutoUpdateSchedule(hours);
          res.writeHead(200);
          res.end(JSON.stringify({
            success: true,
            message: `定时更新已启动，每 ${hours} 小时检查一次`
          }, null, 2));
          break;
          
        case '/api/stop-schedule':
          stopAutoUpdateSchedule();
          res.writeHead(200);
          res.end(JSON.stringify({
            success: true,
            message: '定时更新已停止'
          }, null, 2));
          break;
          
        case '/api/history':
          const status = getUpdateStatus();
          res.writeHead(200);
          res.end(JSON.stringify({
            version: status.version,
            updateCount: status.updateCount,
            changelog: status.changelog
          }, null, 2));
          break;
          
        default:
          res.writeHead(404);
          res.end(JSON.stringify({
            error: 'Not found',
            endpoints: [
              { method: 'GET', path: '/api/status', description: '获取当前状态' },
              { method: 'GET', path: '/api/check-update', description: '检查是否有更新' },
              { method: 'POST', path: '/api/update', description: '执行更新' },
              { method: 'POST', path: '/api/start-schedule', description: '启动定时更新' },
              { method: 'POST', path: '/api/stop-schedule', description: '停止定时更新' },
              { method: 'GET', path: '/api/history', description: '获取更新历史' }
            ]
          }, null, 2));
      }
    } catch (error) {
      res.writeHead(500);
      res.end(JSON.stringify({
        success: false,
        error: error.message
      }, null, 2));
    }
  });
  
  server.listen(port, () => {
    console.log(`🌐 更新服务已启动，监听端口: ${port}`);
    console.log(`📡 访问地址: http://localhost:${port}`);
    console.log('');
    console.log('可用接口:');
    console.log('  GET  /api/status        - 获取当前状态');
    console.log('  GET  /api/check-update  - 检查是否有更新');
    console.log('  POST /api/update        - 执行更新');
    console.log('  POST /api/start-schedule - 启动定时更新');
    console.log('  POST /api/stop-schedule  - 停止定时更新');
    console.log('  GET  /api/history       - 获取更新历史');
  });
  
  return server;
}

function stopServer() {
  if (server) {
    server.close(() => {
      console.log('⏹️ 更新服务已停止');
    });
    server = null;
  }
}

module.exports = {
  createServer,
  stopServer
};