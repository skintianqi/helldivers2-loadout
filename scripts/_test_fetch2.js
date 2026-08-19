const https = require('https');
const fs = require('fs');

const url = 'https://helldivers.wiki.gg/wiki/G-6_Frag';

const options = {
  headers: {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'none',
    'Sec-Fetch-User': '?1',
    'Cache-Control': 'max-age=0'
  }
};

function fetchPage(url) {
  return new Promise((resolve, reject) => {
    https.get(url, options, (res) => {
      let data = '';
      const chunks = [];
      res.on('data', (chunk) => { 
        chunks.push(chunk);
        data += chunk;
      });
      res.on('end', () => {
        const body = Buffer.concat(chunks);
        console.log('Status:', res.statusCode);
        console.log('Content-Type:', res.headers['content-type']);
        resolve(data);
      });
    }).on('error', reject);
  });
}

async function test() {
  const html = await fetchPage(url);
  console.log('HTML length:', html.length);
  
  if (html.includes('Blocked')) {
    console.log('BLOCKED! First 500 chars:');
    console.log(html.substring(0, 500));
  } else {
    console.log('First 500 chars:');
    console.log(html.substring(0, 500));
  }
}

test().catch(e => console.error(e));