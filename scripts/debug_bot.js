const https = require('https');

const options = {
  hostname: 'helldivers.wiki.gg',
  path: '/wiki/CQC-19_Stun_Lance',
  headers: {
    'User-Agent': 'Googlebot/2.1 (+http://www.google.com/bot.html)',
    'Accept': 'text/html',
    'Accept-Language': 'en',
  }
};

https.get(options, (res) => {
  let data = '';
  res.on('data', chunk => data += chunk);
  res.on('end', () => {
    console.log('Status:', res.statusCode);
    console.log('Length:', data.length);
    console.log('First 300:', data.substring(0, 300));
    console.log('Has Detailed:', data.includes('Detailed Weapon Statistics'));
    console.log('Has table:', data.includes('<table'));
  });
}).on('error', err => console.log('Error:', err.message));