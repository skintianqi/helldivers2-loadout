const cheerio = require('cheerio');

async function fetchPage(url) {
  try {
    const response = await fetch(url, {
      headers: {
        'User-Agent': 'Mozilla/5.0 (compatible; HelldiversScraper/1.0; +https://helldivers.wiki.gg)',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
      },
    });
    if (!response.ok) {
      console.log('HTTP status:', response.status);
      return null;
    }
    return await response.text();
  } catch (err) {
    console.log('Error:', err.message);
    return null;
  }
}

async function debug() {
  const url = 'https://helldivers.wiki.gg/wiki/CQC-19_Stun_Lance';
  const html = await fetchPage(url);
  if (!html) return;
  
  console.log('HTML length:', html.length);
  
  if (html.includes('Blocked') || html.includes('cloudflare')) {
    console.log('Still blocked...');
    return;
  }
  
  const $ = cheerio.load(html);
  const title = $('title').text();
  console.log('Title:', title);
  
  const h2s = [];
  $('h2').each((i, el) => h2s.push($(el).text().trim()));
  console.log('H2s:', JSON.stringify(h2s.slice(0, 10)));
  
  const tables = $('table');
  console.log('Tables:', tables.length);
  
  if (tables.length > 0) {
    const firstTable = tables.first();
    const rows = firstTable.find('tr');
    console.log('First table rows:', rows.length);
    rows.each((i, el) => {
      const cells = $(el).find('td, th');
      if (cells.length >= 2) {
        console.log(`  ${$(cells[0]).text().trim()} => ${$(cells[1]).text().trim()}`);
      }
    });
  }
}

debug().catch(console.error);