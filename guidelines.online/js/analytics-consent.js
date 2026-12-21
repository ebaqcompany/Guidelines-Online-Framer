/* Optional, first-party-controlled Google Analytics for public marketing pages. */
(() => {
    'use strict';

    const script = document.currentScript;
    const hostname = window.location.hostname;
    if (!script || hostname !== 'www.guidelines.online' || window.location.protocol !== 'https:') return;

    // Each public HTML file explicitly declares its canonical pathname. Don't use raw
    // pathname/query/hash as event data, even if this script is copied to another page.
    const normalize = (path) => path === '/' ? path : path.replace(/\/$/, '');
    const publicPage = script.dataset.publicPage;
    if (!publicPage || normalize(window.location.pathname) !== normalize(publicPage)) return;

    const stream = 'G-TR8QGWFBLF';
    const consentCookie = 'go_analytics_consent';
    const cookieAttrs = '; Domain=guidelines.online; Path=/; Secure; SameSite=Lax';
    const disabledKey = 'ga-disable-' + stream;
    const canMeasure = script.dataset.measure !== 'off';
    let initialized = false;
    const denyAds = {
        ad_storage: 'denied',
        ad_user_data: 'denied',
        ad_personalization: 'denied',
    };

    function getChoice() {
        const choices = document.cookie.split(';').map((item) => item.trim()).filter((item) => item.startsWith(consentCookie + '='));
        // If preferences ever disagree, be conservative.
        if (choices.includes(consentCookie + '=no')) return 'no';
        return choices.includes(consentCookie + '=yes') ? 'yes' : null;
    }

    function originOnly(value) {
        try {
            const u = new URL(value);
            return ['http:', 'https:'].includes(u.protocol) && !u.username && !u.password ? u.origin : '';
        } catch {
            return '';
        }
    }

    function start() {
        if (!canMeasure || initialized || getChoice() !== 'yes') return;
        initialized = true;
        window[disabledKey] = false;
        window.dataLayer = window.dataLayer || [];
        function gtag() { window.dataLayer.push(arguments); }
        gtag('consent', 'default', { ...denyAds, analytics_storage: 'granted' });
        gtag('js', new Date());
        const page = {
            page_location: 'https://www.guidelines.online' + publicPage,
            page_referrer: originOnly(document.referrer),
        };
        gtag('config', stream, {
            ...page,
            send_page_view: false,
            allow_google_signals: false,
            allow_ad_personalization_signals: false,
            cookie_domain: 'guidelines.online',
            cookie_flags: 'SameSite=Lax;Secure',
        });
        gtag('event', 'page_view', { ...page, send_to: stream });
        const tag = document.createElement('script');
        tag.async = true;
        tag.referrerPolicy = 'no-referrer';
        tag.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(stream);
        document.head.append(tag);
    }

    function stop() {
        window[disabledKey] = true;
        // Don't emit a Google consent update/ping when the user opts out. Stop the tag
        // first and clear its first-party identifiers at both cookie scopes.
        for (const key of ['_ga', '_ga_' + stream.slice(2)]) {
            document.cookie = key + '=; Max-Age=0; Path=/; Secure; SameSite=Lax';
            document.cookie = key + '=; Max-Age=0' + cookieAttrs;
        }
    }

    const preferences = document.createElement('button');
    preferences.type = 'button';
    preferences.className = 'go-analytics-preferences';
    preferences.textContent = 'Analytics preferences';
    preferences.setAttribute('aria-controls', 'go-analytics-choice');
    preferences.setAttribute('aria-expanded', 'false');
    const panel = document.createElement('aside');
    panel.id = 'go-analytics-choice';
    panel.setAttribute('aria-label', 'Optional analytics');
    panel.innerHTML = '<p><strong>Optional analytics</strong><br>Help us understand which pages are useful. Google Analytics is off unless you allow it. <a href="/privacy#analytics">Privacy details</a></p><div><button type="button" data-go-choice="no">No thanks</button><button type="button" data-go-choice="yes">Allow analytics</button></div>';
    const accept = panel.querySelector('[data-go-choice="yes"]');
    const decline = panel.querySelector('[data-go-choice="no"]');
    const inferred = document.querySelector('[data-go-analytics-slot]') || document.querySelector('footer .footer-links') || document.querySelector('footer');
    if (inferred) {
        inferred.append(preferences);
    } else {
        const container = document.createElement('div');
        container.className = 'go-analytics-footer';
        container.append(preferences);
        document.body.append(container);
    }
    document.body.append(panel);

    function panelVisible(visible) {
        panel.hidden = !visible;
        preferences.setAttribute('aria-expanded', String(visible));
        accept.textContent = getChoice() === 'yes' ? 'Keep analytics on' : 'Allow analytics';
        decline.textContent = getChoice() === 'yes' ? 'Turn off analytics' : 'No thanks';
    }

    function choose(value) {
        document.cookie = consentCookie + '=' + value + '; Max-Age=15552000' + cookieAttrs;
        panelVisible(false);
        preferences.focus({ preventScroll: true });
        if (value === 'no') {
            stop();
        } else {
            window[disabledKey] = false;
            start();
        }
    }

    preferences.addEventListener('click', () => {
        panelVisible(panel.hidden);
        if (!panel.hidden) decline.focus({ preventScroll: true });
    });
    panel.addEventListener('keydown', (event) => {
        if (event.key === 'Escape') {
            panelVisible(false);
            preferences.focus({ preventScroll: true });
        }
    });
    accept.addEventListener('click', () => choose('yes'));
    decline.addEventListener('click', () => choose('no'));

    window[disabledKey] = getChoice() !== 'yes';
    panelVisible(getChoice() === null && canMeasure);
    start();

    // Re-read a choice made on another subdomain/window before tracking resumes.
    function syncChoice() {
        if (getChoice() === 'yes') {
            window[disabledKey] = false;
            start();
        } else {
            stop();
        }
    }
    window.addEventListener('pageshow', syncChoice);
    document.addEventListener('visibilitychange', () => {
        if (!document.hidden) syncChoice();
    });
})();
