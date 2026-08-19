const https = require('https');
const fs = require('fs');

const weapons = [
  { url: 'TED-63_Dynamite', name: 'TED-63 Dynamite' },
  { url: 'G-6_Frag', name: 'G-6 Frag' },
  { url: 'G-12_High_Explosive', name: 'G-12 High Explosive' },
  { url: 'G-10_Incendiary', name: 'G-10 Incendiary' },
  { url: 'G-7_Pineapple', name: 'G-7 Pineapple' },
  { url: 'G-16_Impact', name: 'G-16 Impact' },
  { url: 'G-13_Incendiary_Impact', name: 'G-13 Incendiary Impact' },
  { url: 'G-23_Stun', name: 'G-23 Stun' },
  { url: 'G-4_Gas', name: 'G-4 Gas' },
  { url: 'G-50_Seeker', name: 'G-50 Seeker' },
  { url: 'G-3_Smoke', name: 'G-3 Smoke' },
  { url: 'G-123_Thermite', name: 'G-123 Thermite' },
  { url: 'K-2_Throwing_Knife', name: 'K-2 Throwing Knife' },
  { url: 'G-142_Pyrotech', name: 'G-142 Pyrotech' },
  { url: 'G-109_Urchin', name: 'G-109 Urchin' },
  { url: 'G-31_Arc', name: 'G-31 Arc' },
  { url: 'TM-1_Lure_Mine', name: 'TM-1 Lure Mine' },
  { url: 'G-89_Smokescreen', name: 'G-89 Smokescreen' },
  { url: 'G/SH-39_Shield', name: 'G/SH-39 Shield' },
  { url: 'G-48_Giga_Grenade', name: 'G-48 Giga Grenade' },
  { url: 'G/40-K_Melta_Mine', name: 'G/40-K Melta Mine' }
];

const BASE_URL = 'https://helldivers.wiki.gg/wiki/';

function fetchPage(url) {
  return new Promise((resolve, reject) => {
    const options = {
      headers: {
        'User-Agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)',
        'Accept': 'text/html',
        'Accept-Language': 'en-US,en;q=0.9'
      }
    };
    https.get(url, options, (res) => {
      let data = '';
      res.on('data', (chunk) => { data += chunk; });
      res.on('end', () => {
        if (res.statusCode === 403 || data.includes('Blocked') || data.includes('Just a second')) {
          reject(new Error(`Blocked (status ${res.statusCode})`));
        } else {
          resolve(data);
        }
      });
    }).on('error', reject);
  });
}

async function main() {
  const results = [];
  
  for (const weapon of weapons) {
    const url = BASE_URL + weapon.url;
    console.log(`Fetching: ${weapon.name}...`);
    
    try {
      const html = await fetchPage(url);
      const outPath = `scripts/_raw_${weapon.url}.html`;
      fs.writeFileSync(outPath, html, 'utf-8');
      console.log(`  -> Saved ${html.length} bytes to ${outPath}`);
      results.push({ name: weapon.name, url: weapon.url, status: 'ok' });
    } catch (error) {
      console.log(`  -> FAILED: ${error.message}`);
      results.push({ name: weapon.name, url: weapon.url, status: 'failed', error: error.message });
    }
    
    await new Promise(r => setTimeout(r, 1500));
  }
  
  fs.writeFileSync('scripts/_fetch_status.json', JSON.stringify(results, null, 2));
  console.log('\nDone! Status saved to scripts/_fetch_status.json');
}

main();