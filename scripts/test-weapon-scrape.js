const https = require('https');

const url = 'https://helldivers.wiki.gg/wiki/AR-23_Liberator';

function fetchWikiPage(url) {
  return new Promise((resolve, reject) => {
    https.get(url, { headers: { 'User-Agent': 'Mozilla/5.0' } }, (res) => {
      let data = '';
      res.on('data', (chunk) => {
        data += chunk;
      });
      res.on('end', () => {
        resolve(data);
      });
    }).on('error', (err) => {
      reject(err);
    });
  });
}

function htmlToMarkdown(html) {
  let md = html;
  md = md.replace(/<h1[^>]*>([\s\S]*?)<\/h1>/gi, '# $1\n\n');
  md = md.replace(/<h2[^>]*>([\s\S]*?)<\/h2>/gi, '## $1\n\n');
  md = md.replace(/<h3[^>]*>([\s\S]*?)<\/h3>/gi, '### $1\n\n');
  md = md.replace(/<h4[^>]*>([\s\S]*?)<\/h4>/gi, '#### $1\n\n');
  md = md.replace(/<a[^>]*href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/gi, '[$2]($1)');
  md = md.replace(/<img[^>]*src="([^"]+)"[^>]*>/gi, '![]($1)');
  md = md.replace(/<strong[^>]*>([\s\S]*?)<\/strong>/gi, '**$1**');
  md = md.replace(/<b[^>]*>([\s\S]*?)<\/b>/gi, '**$1**');
  md = md.replace(/<em[^>]*>([\s\S]*?)<\/em>/gi, '*$1*');
  md = md.replace(/<i[^>]*>([\s\S]*?)<\/i>/gi, '*$1*');
  md = md.replace(/<ul[^>]*>([\s\S]*?)<\/ul>/gi, (match, content) => {
    return content.replace(/<li[^>]*>([\s\S]*?)<\/li>/gi, '- $1\n') + '\n';
  });
  md = md.replace(/<ol[^>]*>([\s\S]*?)<\/ol>/gi, (match, content) => {
    let count = 1;
    return content.replace(/<li[^>]*>([\s\S]*?)<\/li>/gi, () => `${count++}. `) + '\n';
  });
  md = md.replace(/<p[^>]*>([\s\S]*?)<\/p>/gi, '$1\n\n');
  md = md.replace(/<br\s*\/?>/gi, '\n');
  md = md.replace(/<[^>]*>/g, '');
  md = md.replace(/&nbsp;/g, ' ');
  md = md.replace(/&amp;/g, '&');
  md = md.replace(/&lt;/g, '<');
  md = md.replace(/&gt;/g, '>');
  md = md.replace(/&quot;/g, '"');
  md = md.replace(/&apos;/g, "'");
  md = md.replace(/\n{3,}/g, '\n\n');
  md = md.trim();
  return md;
}

function parseMarkdownTable(markdown) {
  const tables = [];
  const tableBlocks = markdown.split('\n\n').filter(block => block.includes('|'));
  
  console.log(`找到 ${tableBlocks.length} 个包含 | 的块`);
  
  for (let i = 0; i < tableBlocks.length; i++) {
    const block = tableBlocks[i];
    const lines = block.split('\n').filter(line => line.trim().startsWith('|'));
    console.log(`块 ${i}: ${lines.length} 行`);
    if (lines.length >= 2) {
      const rows = [];
      for (const line of lines) {
        const cells = line.split('|').map(cell => {
          cell = cell.trim();
          cell = cell.replace(/\[([^\]]+)\]\([^)]+\)/g, '$1');
          cell = cell.replace(/![^\]]+\]\([^)]+\)/g, '');
          return cell;
        }).filter(cell => cell.length > 0);
        if (cells.length > 0) {
          rows.push(cells);
        }
      }
      if (rows.length >= 2) {
        tables.push(rows);
        console.log(`解析出表格，首行: ${rows[0].join(', ')}`);
      }
    }
  }
  
  return tables;
}

async function main() {
  console.log('测试武器数据抓取...\n');
  
  try {
    const html = await fetchWikiPage(url);
    console.log(`HTML长度: ${html.length}`);
    
    const markdown = htmlToMarkdown(html);
    console.log(`\nMarkdown前500字符:`);
    console.log(markdown.substring(0, 500));
    
    const tables = parseMarkdownTable(markdown);
    console.log(`\n解析出 ${tables.length} 个表格`);
    
    if (tables.length > 0) {
      console.log('\n表格1内容:');
      tables[0].forEach(row => {
        console.log(row.join(' | '));
      });
    }
  } catch (error) {
    console.error('错误:', error.message);
  }
}

main();