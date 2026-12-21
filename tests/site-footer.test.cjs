const { readFileSync, readdirSync } = require('node:fs');
const { join } = require('node:path');
const { test } = require('node:test');
const assert = require('node:assert/strict');

const repo = join(__dirname, '..');
const site = join(repo, 'guidelines.online');
const read = path => readFileSync(path, 'utf8');
const footer = read(join(repo, 'site-src/footer.html')).trim();
const paths = [
    'index.html', 'mcp/docs/index.html', 'design-md/docs/index.html',
    'terms/index.html', 'privacy/index.html',
    ...readdirSync(join(site, 'blog')).filter(path => path.endsWith('.html')).map(path => 'blog/' + path),
];

test('every marketing entry point serves the same static navigation and consent slot', () => {
    for (const path of paths) {
        const source = read(join(site, path));
        assert.equal(source.split(footer).length - 1, 1, path);
        assert.equal(source.split('href="/js/site-footer.css"').length - 1, 1, path);
        assert.match(source, /data-public-page="/, path);
        assert.doesNotMatch(source, /<footer class="footer">/, path);
    }
    for (const url of ['/', '/free-tools', '/design-md/docs', '/mcp/docs', '/blog/', '/terms', '/privacy']) {
        assert.ok(footer.includes('href="' + url + '"'), url);
    }
    assert.match(footer, /data-go-analytics-slot/);
    assert.match(read(join(site, 'index.html')), /<body class="go-marketing-home">/);
    assert.ok(read(join(repo, 'blog-src/build.py')).includes('"site-src", "footer.html"'));
});
