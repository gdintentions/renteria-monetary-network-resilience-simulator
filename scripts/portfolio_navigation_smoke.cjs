/* Follow the public portfolio's demo -> guide -> evidence -> demo journey. */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const assert = require('node:assert/strict');
const { chromium } = require('playwright');
const root = path.resolve(__dirname, '../hosted_demo');
const artifacts = path.resolve(process.env.PORTFOLIO_ARTIFACTS || 'artifacts/portfolio-navigation/build');
const configuredBase = process.env.PORTFOLIO_BASE_URL;
const checks = [];
const errors = [];
fs.mkdirSync(artifacts, { recursive: true });
let server;
const github = 'https://github.com/gdintentions/renteria-monetary-network-resilience-simulator';

async function localBase() {
  server = http.createServer((request, response) => {
    const pathname = new URL(request.url, 'http://localhost').pathname;
    if (!pathname.startsWith('/portfolio-check/')) { response.writeHead(404).end(); return; }
    let relative = decodeURIComponent(pathname.slice('/portfolio-check/'.length));
    if (!relative || relative.endsWith('/')) relative += 'index.html';
    const file = path.resolve(root, relative);
    if (!file.startsWith(root + path.sep) || !fs.existsSync(file) || !fs.statSync(file).isFile()) {
      response.writeHead(404).end(); return;
    }
    const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.wasm': 'application/wasm' };
    response.writeHead(200, { 'Content-Type': types[path.extname(file)] || 'application/octet-stream' });
    fs.createReadStream(file).pipe(response);
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  return `http://127.0.0.1:${server.address().port}/portfolio-check/`;
}

async function waitForPublication(base) {
  let last;
  for (let attempt = 1; attempt <= 8; attempt++) {
    try {
      for (const relative of ['', 'portfolio.html']) {
        const url = new URL(relative, base); url.searchParams.set('verify', String(Date.now()));
        const response = await fetch(url, { signal: AbortSignal.timeout(15000) });
        assert.equal(response.status, 200, relative + ' must be published');
        const body = await response.text();
        assert(body.includes('class="portfolio-shell"'), relative + ' must have the shared portfolio navigation');
        assert(body.includes('portfolio.css'), relative + ' must include the shared stylesheet');
      }
      return;
    } catch (error) {
      last = error;
      if (attempt < 8) await new Promise(resolve => setTimeout(resolve, 5000));
    }
  }
  throw last;
}

(async () => {
  const base = configuredBase ? new URL('./', configuredBase).href : await localBase();
  let browser;
  try {
    if (configuredBase) await waitForPublication(base);
    browser = await chromium.launch({ headless: true });
    const page = await browser.newPage();
    page.on('pageerror', error => errors.push(error.message));
    const routes = ['', '#governed-rag', 'portfolio.html', 'governed-rag-case-study.html', 'guardrails-lab/', 'jev-support-desk/', 'qrcn/', 'reliability/#tracelens'];
    for (const viewport of [{ width: 1440, height: 1000 }, { width: 390, height: 844 }]) {
      await page.setViewportSize(viewport);
      for (const route of routes) {
        const response = await page.goto(new URL(route, base).href, { waitUntil: 'domcontentloaded' });
        if (response) assert.equal(response.status(), 200, route + ' must load');
        else assert.equal(new URL(page.url()).pathname, new URL(route, base).pathname, 'Hash navigation must retain the requested page');
        const navigation = page.getByRole('navigation', { name: 'Portfolio navigation', exact: true });
        await navigation.waitFor();
        assert(await page.locator('.portfolio-brand').isVisible());
        assert.equal(await navigation.getByRole('link', { name: 'GitHub', exact: true }).getAttribute('href'), github);
        assert.equal(await page.getByRole('link', { name: 'Written portfolio guide', exact: true }).last().getAttribute('href'), github + '/blob/main/START_HERE.md');
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), route + ' must fit the viewport');
        await navigation.getByRole('link', { name: 'Portfolio', exact: true }).click();
        await page.getByRole('heading', { name: 'Explore the connected portfolio.', exact: true }).waitFor();
        assert.equal(new URL(page.url()).pathname, new URL('portfolio.html', base).pathname);
        await page.getByRole('navigation', { name: 'Portfolio navigation', exact: true }).getByRole('link', { name: 'Test results', exact: true }).click();
        assert.equal(new URL(page.url()).hash, '#evidence');
        assert(await page.getByRole('heading', { name: 'Latest test results', exact: true }).isVisible());
        await page.getByRole('navigation', { name: 'Portfolio navigation', exact: true }).getByRole('link', { name: 'Demos', exact: true }).click();
        await page.locator('#home.active').waitFor();
        checks.push({ name: `${viewport.width}px ${route || 'home'} -> portfolio -> results -> demos`, status: 'PASS' });
      }
    }
    await page.goto(new URL('portfolio.html', base).href);
    assert.equal(await page.locator('.portfolio-project-grid > article').count(), 17);
    assert.equal(await page.getByRole('link', { name: 'Audit the HumanityLoop results', exact: true }).getAttribute('href'), github + '/blob/main/portfolio_projects/humanityloop/README.md');
    await page.getByRole('link', { name: 'Open SourceGate demo', exact: true }).click();
    await page.getByRole('heading', { name: 'SourceGate', exact: true }).waitFor();
    assert.equal(new URL(page.url()).hash, '#sourcegate');
    checks.push({ name: 'Project map follows the SourceGate deep link', status: 'PASS' });
    await page.getByRole('navigation', { name: 'Portfolio navigation', exact: true }).getByRole('link', { name: 'Portfolio', exact: true }).click();
    await page.getByRole('link', { name: 'Open QRCN demo', exact: true }).click();
    await page.locator('#run').click();
    assert((await page.locator('#receipt').innerText()).includes('"demo_only": true'));
    checks.push({ name: 'Project map opens the working synthetic QRCN visualizer', status: 'PASS' });
    await page.getByRole('navigation', { name: 'Portfolio navigation', exact: true }).getByRole('link', { name: 'Demos', exact: true }).click();
    await page.locator('a.project[href="#governed-rag"]').click();
    await page.locator('#rag-run').click();
    assert.notEqual(await page.locator('#rag-decision').innerText(), '—');
    assert.match(await page.locator('#rag-release').innerText(), /PENDING/);
    checks.push({ name: 'Shared navigation preserves the withheld-draft RAG interaction', status: 'PASS' });
    await page.goto(new URL('portfolio.html', base).href);
    const firstNavigationLink = page.getByRole('navigation', { name: 'Portfolio navigation', exact: true }).getByRole('link', { name: 'Demos', exact: true });
    await firstNavigationLink.focus(); await page.keyboard.press('Enter');
    await page.locator('#home.active').waitFor();
    checks.push({ name: 'Portfolio navigation supports keyboard activation', status: 'PASS' });
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto(new URL('portfolio.html', base).href);
    await page.screenshot({ path: path.join(artifacts, 'portfolio-mobile.png'), fullPage: true });
    await page.setViewportSize({ width: 1440, height: 1000 });
    await page.screenshot({ path: path.join(artifacts, 'portfolio-desktop.png'), fullPage: true });
    assert.deepEqual(errors, [], 'Navigation and retained interactions must not raise page errors');
    fs.writeFileSync(path.join(artifacts, 'results.json'), JSON.stringify({ timestamp_utc: new Date().toISOString(), source_revision: process.env.GITHUB_SHA || null, base_url: base, scope: 'Desktop/mobile portfolio navigation and retained synthetic interactions', checks, errors }, null, 2));
    console.log('PASS: ' + checks.length + ' portfolio navigation and interaction checks.');
  } finally {
    if (browser) await browser.close();
    if (server) server.close();
  }
})().catch(error => {
  fs.writeFileSync(path.join(artifacts, 'failure.json'), JSON.stringify({ error: error.stack, checks, errors }, null, 2));
  console.error(error); process.exitCode = 1;
});
