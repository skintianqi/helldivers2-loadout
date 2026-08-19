const path = require('path');

const ROOT_DIR = path.join(__dirname, '../../');
const STATS_DIR = path.join(ROOT_DIR, 'stats');
const ZH_STATS_DIR = path.join(ROOT_DIR, 'zh-stats');
const WIKI_DATA_DIR = path.join(ROOT_DIR, 'wiki-data');

module.exports = {
  ROOT_DIR,
  STATS_DIR,
  ZH_STATS_DIR,
  WIKI_DATA_DIR,
  
  getStatsFilePath: (filename) => path.join(STATS_DIR, filename),
  getZhStatsFilePath: (filename) => path.join(ZH_STATS_DIR, filename),
  getWikiDataFilePath: (filename) => path.join(WIKI_DATA_DIR, filename)
};