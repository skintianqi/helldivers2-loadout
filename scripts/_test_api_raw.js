const https = require('https');
const fs = require('fs');

function fetchUrl(url) {
  return new Promise((resolve, reject) => {
    const options = {
      headers: {
        'User-Agent': 'Mozilla/5.0 (compatible; HelldiversWikiScraper/1.0)',
        'Accept': 'application/json'
      }
    };
    https.get(url, options, (res) => {
      let data = '';
      res.on('data', (chunk) => { data += chunk; });
      res.on('end', () => {
        try {
          resolve(JSON.parse(data));
        } catch {
          resolve(data);
        }
      });
    }).on('error', reject);
  });
}

async function test() {
  const template = 'G-6 FRAG';
  const encoded = encodeURIComponent(`{{Attack_Data_Weapon|${template}}}`);
  const url = `https://helldivers.wiki.gg/api.php?action=expandtemplates&text=${encoded}&prop=wikitext&format=json`;
  
  const json = await fetchUrl(url);
  const html = json.expandtemplates?.wikitext || '';
  
  fs.writeFileSync('scripts/_api_g6_raw.html', html, 'utf-8');
  console.log('Saved raw HTML to scripts/_api_g6_raw.html');
  console.log('Length:', html.length);
  console.log('\n=== FULL HTML ===');
  console.log(html);
}

test().catch(e => console.error(e));