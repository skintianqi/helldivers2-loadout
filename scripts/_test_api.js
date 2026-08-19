const https = require('https');

const apiUrl = 'https://helldivers.wiki.gg/api.php?action=expandtemplates&text={{Attack_Data_Weapon|G-6%20FRAG}}&prop=wikitext&format=json';

function fetchPage(url) {
  return new Promise((resolve, reject) => {
    const options = {
      headers: {
        'User-Agent': 'Mozilla/5.0 (compatible; HelldiversScraper/1.0)',
        'Accept': 'application/json'
      }
    };
    https.get(url, options, (res) => {
      let data = '';
      res.on('data', (chunk) => { data += chunk; });
      res.on('end', () => {
        console.log('Status:', res.statusCode);
        resolve(data);
      });
    }).on('error', reject);
  });
}

async function test() {
  const data = await fetchPage(apiUrl);
  console.log('Response length:', data.length);
  console.log('First 500 chars:');
  console.log(data.substring(0, 500));
}

test().catch(e => console.error(e));