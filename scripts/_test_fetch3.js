const https = require('https');
const zlib = require('zlib');
const fs = require('fs');

const url = 'https://helldivers.wiki.gg/wiki/G-6_Frag';

const options = {
  headers: {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Accept-Encoding': 'identity',
    'Connection': 'keep-alive'
  }
};

function fetchPage(url) {
  return new Promise((resolve, reject) => {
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
  const html = await fetchPage(url);
  console.log('HTML length:', html.length);
  
  if (html.includes('Blocked') || html.includes('blocked')) {
    console.log('BLOCKED! First 500 chars:');
    console.log(html.substring(0, 500));
  } else {
    console.log('First 500 chars:');
    console.log(html.substring(0, 500));
    
    fs.writeFileSync('scripts/_test_g6_frag2.html', html, 'utf-8');
    console.log('Saved to scripts/_test_g6_frag2.html');
  }
}

test().catch(e => console.error(e));