const https = require('https');
const cheerio = require('cheerio');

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
  const $ = cheerio.load(html);
  
  const h2s = [];
  $('h2').each((i, el) => h2s.push($(el).text().trim()));
  console.log('H2s:', JSON.stringify(h2s));
  
  const h3s = [];
  $('h3').each((i, el) => h3s.push($(el).text().trim()));
  console.log('H3s:', JSON.stringify(h3s));
  
  const test = $('h2').filter(function() {
    return $(this).text().includes('Detailed');
  });
  console.log('Filtered H2 count:', test.length);
  if (test.length > 0) {
    console.log('Found:', test.text().trim());
    const parent = test.parent();
    console.log('Parent tag:', parent.prop('tagName'));
    console.log('Parent children tags:', parent.children().map((i, el) => el.tagName).get().join(','));
    
    let next = test.next();
    let count = 0;
    while (next.length && count < 10) {
      console.log(`Sibling ${count}: ${next.prop('tagName')} - ${next.text().substring(0, 80).trim()}`);
      next = next.next();
      count++;
    }
  }
  
  console.log('\nAll tables on page:', $('table').length);
}

debug().catch(console.error);