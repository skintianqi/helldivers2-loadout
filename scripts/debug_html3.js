const axios = require('axios');
const cheerio = require('cheerio');

async function fetchPage(url) {
  try {
    const response = await axios.get(url, {
      headers: {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Cache-Control': 'no-cache',
      },
      timeout: 30000,
      maxRedirects: 5,
    });
    return response.data;
  } catch (err) {
    console.log('Error:', err.message);
    return null;
  }
}

async function debug() {
  const html = await fetchPage('https://helldivers.wiki.gg/wiki/CQC-19_Stun_Lance');
  if (!html) return;
  
  console.log('HTML length:', html.length);
  console.log('First 500 chars:', html.substring(0, 500));
  
  if (html.includes('Blocked')) {
    console.log('\nCloudflare blocked! Trying with different approach...');
    const response2 = await axios.get('https://helldivers.wiki.gg/wiki/CQC-19_Stun_Lance', {
      headers: {
        'User-Agent': 'curl/8.0.1',
        'Accept': '*/*',
      },
      timeout: 30000,
    });
    console.log('Curl approach length:', response2.data.length);
    console.log('First 500:', response2.data.substring(0, 500));
  }
}

debug().catch(console.error);