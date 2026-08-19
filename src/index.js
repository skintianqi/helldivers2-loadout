module.exports = {
  utils: {
    paths: require('./utils/paths'),
    fileHelper: require('./utils/fileHelper'),
    translations: require('./utils/translations')
  },
  fetch: require('./fetch'),
  translate: require('./translate'),
  merge: require('./merge'),
  generate: {
    generateDataManual: require('./generate/generateDataManual')
  },
  loadout: require('./loadout/loadoutGenerator'),
  update: require('./update')
};