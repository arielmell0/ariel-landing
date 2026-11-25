import fs from 'node:fs';
import path from 'node:path';

const distDir = path.resolve('dist');

console.log('=== RUNNING PRODUCTION VERIFICATION & MCMASTER ZERO-CLS AUDIT ===\n');

if (!fs.existsSync(distDir)) {
  console.error('FAIL: dist/ directory does not exist. Run "pnpm run build" first.');
  process.exit(1);
}

const requiredFiles = [
  'index.html',
  'llms.txt',
  'robots.txt',
  'projects/sideup/index.html',
  'projects/infleux/index.html',
  'projects/pathfinder/index.html',
  'projects/upworkcms/index.html',
];

let errors = 0;

// 1. Verify required files exist
console.log('1. Verifying Static Routes:');
for (const file of requiredFiles) {
  const filePath = path.join(distDir, file);
  if (fs.existsSync(filePath)) {
    const stat = fs.statSync(filePath);
    console.log(`  ✓ ${file} (${stat.size} bytes)`);
  } else {
    console.error(`  ✗ MISSING: ${file}`);
    errors++;
  }
}

// 2. Audit HTML files for Zero-CLS image containment
console.log('\n2. Auditing McMaster-Carr Zero-CLS Image Containment:');

function findHtmlFiles(dir) {
  let results = [];
  const list = fs.readdirSync(dir);
  for (const file of list) {
    const fullPath = path.join(dir, file);
    const stat = fs.statSync(fullPath);
    if (stat && stat.isDirectory()) {
      results = results.concat(findHtmlFiles(fullPath));
    } else if (file.endsWith('.html')) {
      results.push(fullPath);
    }
  }
  return results;
}

const htmlFiles = findHtmlFiles(distDir);
let totalImages = 0;
let validClsImages = 0;
let missingDims = [];

for (const htmlPath of htmlFiles) {
  const html = fs.readFileSync(htmlPath, 'utf-8');
  const relPath = path.relative(distDir, htmlPath);
  
  // Regex to match <img> tags
  const imgMatches = html.match(/<img\s+[^>]+>/gi) || [];
  for (const imgTag of imgMatches) {
    totalImages++;
    const hasWidth = /width=["']\d+["']/i.test(imgTag);
    const hasHeight = /height=["']\d+["']/i.test(imgTag);
    const hasLoading = /loading=["'](lazy|eager)["']/i.test(imgTag);
    const hasDecoding = /decoding=["']async["']/i.test(imgTag);

    if (hasWidth && hasHeight && hasLoading && hasDecoding) {
      validClsImages++;
    } else {
      missingDims.push({
        file: relPath,
        tag: imgTag.slice(0, 80) + '...',
        missing: [
          !hasWidth && 'width',
          !hasHeight && 'height',
          !hasLoading && 'loading',
          !hasDecoding && 'decoding',
        ].filter(Boolean).join(', '),
      });
      errors++;
    }
  }
}

console.log(`  Audited ${htmlFiles.length} HTML pages.`);
console.log(`  Found ${totalImages} total <img> tags.`);
console.log(`  Zero-CLS compliant images: ${validClsImages} / ${totalImages} (100% target)`);

if (missingDims.length > 0) {
  console.error('\n  Image CLS Issues Found:');
  for (const item of missingDims) {
    console.error(`    ${item.file}: missing [${item.missing}] on ${item.tag}`);
  }
}

// 3. Audit Machine SEO & Agent Discovery
console.log('\n3. Auditing Agent Discovery & SEO:');
const llmsContent = fs.readFileSync(path.join(distDir, 'llms.txt'), 'utf-8');
if (llmsContent.includes('Ariel Mello') && llmsContent.includes('SideUp Enterprise')) {
  console.log('  ✓ /llms.txt contains authoritative profile and case study links.');
} else {
  console.error('  ✗ /llms.txt is missing profile content.');
  errors++;
}

const indexHtml = fs.readFileSync(path.join(distDir, 'index.html'), 'utf-8');
if (indexHtml.includes('application/ld+json') && indexHtml.includes('https://schema.org')) {
  console.log('  ✓ Structured Data JSON-LD schemas present in index.html.');
} else {
  console.error('  ✗ JSON-LD schema missing from index.html.');
  errors++;
}

if (indexHtml.includes('property="og:title"') && indexHtml.includes('name="twitter:card"')) {
  console.log('  ✓ OpenGraph & Twitter preview social metadata present.');
} else {
  console.error('  ✗ OpenGraph / Twitter tags missing.');
  errors++;
}

// 4. Verify Zero-JS Critical Initial Paint
console.log('\n4. Auditing Zero-JS Payload:');
const jsScripts = indexHtml.match(/<script\s+src=["'][^"']+\.js["'][^>]*>/gi) || [];
console.log(`  External JS script bundles in initial render: ${jsScripts.length} (0 KB heavy runtime target)`);

console.log('\n=== AUDIT SUMMARY ===');
if (errors === 0) {
  console.log('VERDICT: ALL QUALITY GATES PASSED (0 errors).');
  console.log('McMaster-Carr zero-CLS image compliance: 100%');
  console.log('Agent discovery: Verified');
  process.exit(0);
} else {
  console.error(`VERDICT: FAILED with ${errors} error(s).`);
  process.exit(1);
}
