const fs = require('fs');
const path = require('path');
const { ROOT_DIR } = require('../utils/paths');

const VERSION_FILE = path.join(ROOT_DIR, 'version.json');

function getCurrentVersion() {
  if (fs.existsSync(VERSION_FILE)) {
    try {
      return JSON.parse(fs.readFileSync(VERSION_FILE, 'utf-8'));
    } catch (e) {
      console.error('❌ 读取版本文件失败:', e.message);
    }
  }
  return {
    version: '1.0.0',
    lastUpdate: null,
    updateCount: 0,
    changelog: [],
    wikiSnapshot: {}
  };
}

function saveVersion(versionData) {
  fs.writeFileSync(VERSION_FILE, JSON.stringify(versionData, null, 2), 'utf-8');
}

function incrementVersion(type = 'patch') {
  const version = getCurrentVersion();
  const [major, minor, patch] = version.version.split('.').map(Number);
  
  switch (type) {
    case 'major':
      version.version = `${major + 1}.0.0`;
      break;
    case 'minor':
      version.version = `${major}.${minor + 1}.0`;
      break;
    case 'patch':
    default:
      version.version = `${major}.${minor}.${patch + 1}`;
      break;
  }
  
  version.updateCount++;
  version.lastUpdate = new Date().toISOString();
  saveVersion(version);
  return version;
}

function addChangelog(message) {
  const version = getCurrentVersion();
  version.changelog.unshift({
    date: new Date().toISOString(),
    version: version.version,
    message: message
  });
  if (version.changelog.length > 50) {
    version.changelog = version.changelog.slice(0, 50);
  }
  saveVersion(version);
}

function updateWikiSnapshot(snapshot) {
  const version = getCurrentVersion();
  version.wikiSnapshot = {
    timestamp: new Date().toISOString(),
    ...snapshot
  };
  saveVersion(version);
}

function getUpdateStatus() {
  const version = getCurrentVersion();
  const now = new Date();
  const lastUpdate = version.lastUpdate ? new Date(version.lastUpdate) : null;
  const hoursSinceLastUpdate = lastUpdate 
    ? Math.floor((now - lastUpdate) / (1000 * 60 * 60)) 
    : null;
  
  return {
    version: version.version,
    lastUpdate: version.lastUpdate,
    updateCount: version.updateCount,
    hoursSinceLastUpdate,
    changelog: version.changelog.slice(0, 10),
    wikiSnapshot: version.wikiSnapshot
  };
}

module.exports = {
  getCurrentVersion,
  saveVersion,
  incrementVersion,
  addChangelog,
  updateWikiSnapshot,
  getUpdateStatus
};