const https = require('https');

function fetch(url) {
  return new Promise((resolve, reject) => {
    https.get(url, {headers: {'User-Agent': 'Mozilla/5.0'}}, (res) => {
      let d = '';
      res.on('data', c => d += c);
      res.on('end', () => resolve(d));
    }).on('error', reject);
  });
}

async function debug() {
  const html = await fetch('https://helldivers.wiki.gg/wiki/CQC-19_Stun_Lance');
  console.log('HTML length:', html.length);
  console.log('\nFirst 3000 chars:');
  console.log(html.substring(0, 3000));
  console.log('\n\nLast 2000 chars:');
  console.log(html.substring(html.length - 2000));
}

debug().catch(console.error);