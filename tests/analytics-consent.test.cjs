const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { test } = require('node:test');
const assert = require('node:assert/strict');
const vm = require('node:vm');
const code = readFileSync(join(__dirname, '../guidelines.online/js/analytics-consent.js'), 'utf8');
const streamline = 'G-TR8QGWFBLF';
const disabledKey = 'ga-disable-' + streamline;

function setup({ cookies = {}, hostname = 'www.guidelines.online', path = '/', publicPage = '/', measure, scheme = 'https:', hasFooterSlot = false } = {}) {
    const values = new Map(Object.entries(cookies));
    const writes = [];
    class Element {
        constructor(tag) {
            this.tagName = tag;
            this.children = [];
            this.events = {};
            this.attrs = {};
        }
        querySelector(sel) { return this[sel] ||= new Element('button'); }
        setAttribute(name, value) { this.attrs[name] = value; }
        append(element) { this.children.push(element); }
        addEventListener(event, fn) { this.events[event] = fn; }
        focus() {}
        fire(event) { this.events[event]?.(); }
    }
    const doc = new Element('document');
    doc.head = new Element('head');
    doc.body = new Element('body');
    const slot = hasFooterSlot ? new Element('div') : null;
    const legacyFooter = new Element('footer');
    doc.querySelector = (selector) => selector === '[data-go-analytics-slot]' ? slot : selector === 'footer .footer-links' ? legacyFooter : null;
    doc.referrer = 'https://example.com/path?q=personal@example.com#private';
    doc.currentScript = { dataset: { publicPage, measure } };
    doc.createElement = (tag) => new Element(tag);
    Object.defineProperty(doc, 'cookie', {
        get: () => [...values].map(([name, v]) => name+'='+v).join('; '),
        set: (change) => {
            writes.push(change);
            const [key,value] = change.split(';')[0].split('=');
            if (change.includes('Max-Age=0')) values.delete(key);
            else values.set(key,value);
        },
    });
    const win = new Element('window');
    win.location = { hostname, pathname:path, protocol:scheme, search:'?email=foo@example.com', hash:'#sensitive' };
    vm.runInNewContext(code, { window:win, document:doc, URL, Date, encodeURIComponent });
    const panel = doc.body.children.find((el) => el.id === 'go-analytics-choice');
    return { doc, win, values, writes, panel, slot, legacyFooter, choose: (v) => panel.querySelector('[data-go-choice="' + v + '"]').fire('click') };
}

test('no permission and explicitly declined: neither loads Google nor queues data', () => {
    for (const cookies of [{}, { go_analytics_consent:'no' }]) {
        const { doc, win, panel } = setup({ cookies });
        assert.equal(doc.head.children.length, 0);
        assert.equal(win.dataLayer, undefined);
        assert.equal(win[disabledKey], true);
        assert.equal(panel.hidden, !!cookies.go_analytics_consent);
    }
});
test('opt-in loads one tag, queues the exact sanitized pageview once, and disables ads', () => {
    const { doc, win, writes, choose } = setup({ path:'/mcp/docs/', publicPage:'/mcp/docs' });
    choose('yes');
    win.fire('pageshow');
    choose('yes');
    assert.equal(doc.head.children.length, 1);
    assert.equal(doc.head.children[0].src, 'https://www.googletagmanager.com/gtag/js?id=' + streamline);
    assert.equal(doc.head.children[0].referrerPolicy, 'no-referrer');
    assert.equal(win[disabledKey], false);
    assert.match(writes[0], /^go_analytics_consent=yes; Max-Age=\d+; Domain=guidelines\.online; Path=\/; Secure; SameSite=Lax$/);
    const commands = win.dataLayer.map((x) => [...x]);
    const cfg = commands.find((x) => x[0] === 'config')[2];
    assert.equal(cfg.send_page_view, false);
    assert.equal(cfg.allow_google_signals, false);
    assert.equal(cfg.allow_ad_personalization_signals, false);
    const choice = commands.find((x) => x[0] === 'consent')[2];
    assert.equal(choice.ad_storage, 'denied');
    assert.equal(choice.ad_user_data, 'denied');
    assert.equal(choice.ad_personalization, 'denied');
    const events = commands.filter((x) => x[0] === 'event');
    assert.equal(events.length, 1);
    assert.equal(events[0][1], 'page_view');
    assert.equal(events[0][2].page_location, 'https://www.guidelines.online/mcp/docs');
    assert.equal(events[0][2].page_referrer, 'https://example.com');
    assert.doesNotMatch(JSON.stringify(commands), /@|sensitive|private/);
});
test('revoking disables collection immediately and expires first-party analytics cookies', () => {
    const { win, doc, values, choose, writes } = setup({ cookies:{ go_analytics_consent:'yes', _ga:'existing', _ga_TR8QGWFBLF:'existing' } });
    const before = win.dataLayer.length;
    choose('no');
    assert.equal(win[disabledKey], true);
    assert.equal(win.dataLayer.length, before);
    assert.equal(doc.head.children.length, 1);
    assert.equal(values.get('go_analytics_consent'), 'no');
    assert.equal(values.has('_ga'), false);
    assert.equal(values.has('_ga_TR8QGWFBLF'), false);
    assert.equal(writes.filter((s) => s.includes('Max-Age=0')).length, 4);
});
test('existing choice applies to all supported pages, not legal pages or private or staging routes', () => {
    const cookies = { go_analytics_consent:'yes' };
    assert.equal(setup({ cookies, path:'/blog/brand-kit', publicPage:'/blog/brand-kit' }).doc.head.children.length, 1);
    assert.equal(setup({ cookies, path:'/privacy', publicPage:'/privacy', measure:'off' }).doc.head.children.length, 0);
    assert.equal(setup({ cookies, path:'/oauth/authorize', publicPage:'/' }).doc.head.children.length, 0);
    assert.equal(setup({ cookies, hostname:'preview.vercel.app' }).doc.head.children.length, 0);
    assert.equal(setup({ cookies, scheme:'http:' }).doc.head.children.length, 0);
});

test('uses the muted shared footer slot before the legacy footer and keeps preferences operable', () => {
    const { slot, legacyFooter, panel, doc } = setup({ hasFooterSlot:true, cookies:{ go_analytics_consent:'no' } });
    assert.equal(legacyFooter.children.length, 0);
    assert.equal(slot.children.length, 1);
    const button = slot.children[0];
    assert.equal(button.className, 'go-analytics-preferences');
    assert.equal(button.attrs['aria-controls'], panel.id);
    assert.equal(panel.hidden, true);
    button.fire('click');
    assert.equal(button.attrs['aria-expanded'], 'true');
    assert.equal(panel.hidden, false);
    assert.equal(doc.head.children.length, 0);
});
