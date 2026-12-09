#!/usr/bin/env python3
"""Static English and Italian copies of every indexable page, for crawlers that do not run JavaScript
(ChatGPT, Claude, Perplexity: they read only the HTML, so ?lang=en served them Greek).

    python _src/i18n-static/build.py            from the repo root; writes <page>.en.html and <page>.it.html
    python _src/i18n-static/build.py --check    exits 1 if a copy or a head is out of date (run before a commit)

Run it after any change to a page (and after _src/case-pages/build.py / systems.py, which regenerate
pages). Owner decision 2026-12-09. For each page listed in sitemap.xml (plain URLs):

- the copy gets its language's texts written into the HTML: every data-i18n element (escaped),
  data-i18n-html (as markup), data-i18n-placeholder and data-i18n-aria, <html lang>, <title>, the
  meta description and the og:/twitter: title and description (the page's _title / _description);
- its language is fixed: the page's own "?lang= URL param" read is replaced by the literal language, so
  the copy never needs a query string, and its language buttons go to the sibling files;
- it has a static canonical to itself (no canonical script), and links to other copied pages point to
  the same language's copy;
- every version (original and copies) carries the same four hreflang links (el = plain page,
  en/it = the copies, x-default = plain); on the original, ?lang=en|it now canonicalises to the copy.

Copies sit next to the originals (not in /en/), so relative paths for scripts, workers, media and
#anchors work unchanged. Never edit a copy; edit the page and run this.
"""
import html as H, json, os, re, subprocess, sys

SITE = 'https://www.aidedcam.com/'
LANGS = ('en', 'it')
LOCALE = {'en': 'en_GB', 'it': 'it_IT'}


def pages_from_sitemap():
    locs = re.findall(r'<loc>([^<]+)</loc>', open('sitemap.xml', encoding='utf-8').read())
    out = []
    for u in locs:
        if '?' in u or re.search(r'\.(en|it)\.html$', u):
            continue
        p = u[len(SITE):] or 'index.html'
        if p not in out:
            out.append(p)
    return out


def url_of(page, lang=None):
    if lang:
        return SITE + page[:-5] + f'.{lang}.html'
    return SITE if page == 'index.html' else SITE + page


# ---------- translations: the page's own object literal, evaluated by node ----------
def object_literal(src, start):
    """The {...} starting at src[start] == '{', skipping strings, template literals and comments."""
    i, depth, n = start, 0, len(src)
    while i < n:
        c = src[i]
        if c in '"\'`':
            q = c; i += 1
            while i < n and src[i] != q:
                i += 2 if src[i] == '\\' else 1
        elif src.startswith('//', i):
            i = src.index('\n', i)
        elif src.startswith('/*', i):
            i = src.index('*/', i) + 1
        elif c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return src[start:i + 1]
        i += 1
    raise ValueError('unbalanced translations object')


def translations(page, src):
    m = re.search(r'\b(?:var|const|let)\s+translations\s*=\s*\{', src)
    if not m:
        raise SystemExit(f'{page}: no translations object')
    lit = object_literal(src, m.end() - 1)
    js = "process.stdout.write(JSON.stringify(eval('(' + require('fs').readFileSync(0, 'utf8') + ')')))"
    r = subprocess.run(['node', '-e', js], input=lit.encode('utf-8'), capture_output=True)
    if r.returncode:
        raise SystemExit(f'{page}: translations do not evaluate: {r.stderr.decode()[:300]}')
    tr = json.loads(r.stdout.decode('utf-8'))
    # The tool pages load their tool's strings from a classic script (js/<tool>/i18n-*.js, window.XX_I18N)
    # and merge them under the page's own keys, as the pages do at run time.
    for src_path in re.findall(r'<script[^>]*\bsrc="(js/[^"?]*i18n[^"?]*\.js)', src):
        js = ("var window = {}; eval(require('fs').readFileSync(process.argv[1], 'utf8'));"
              "var out = {}; Object.keys(window).forEach(function (k) { ['el','en','it'].forEach(function (l) {"
              " if (window[k] && window[k][l]) out[l] = Object.assign(out[l] || {}, window[k][l]); }); });"
              "process.stdout.write(JSON.stringify(out));")
        r = subprocess.run(['node', '-e', js, src_path], capture_output=True)
        if r.returncode:
            raise SystemExit(f'{page}: {src_path} does not evaluate: {r.stderr.decode()[:300]}')
        mod = json.loads(r.stdout.decode('utf-8'))
        for l in tr:
            tr[l] = {**mod.get(l, {}), **tr[l]}
    return tr


# ---------- HTML: replace the contents of i18n elements ----------
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
OPEN = re.compile(r'<([a-zA-Z][a-zA-Z0-9]*)\b([^<>]*?)\bdata-i18n(-html)?="([^"]+)"([^<>]*)>')


def protected(src):
    """Ranges the element scan must not touch: script and style bodies (scripts build markup strings)."""
    return [(m.start(), m.end()) for m in re.finditer(r'(?is)<(script|style)\b.*?</\1>', src)]


def close_of(src, tag, pos):
    """Index of the </tag> that closes an element whose content starts at pos."""
    depth = 1
    pat = re.compile(r'<(/?)' + tag + r'\b[^>]*?(/?)>', re.I)
    for m in pat.finditer(src, pos):
        if m.group(1):
            depth -= 1
            if depth == 0:
                return m.start()
        elif not m.group(2):
            depth += 1
    raise ValueError(f'no closing </{tag}>')


def set_attr(tag_html, name, value):
    v = H.escape(value, quote=True)
    if re.search(r'\s' + name + r'="', tag_html):
        return re.sub(r'(\s' + name + r'=")[^"]*(")', lambda m: m.group(1) + v + m.group(2), tag_html, count=1)
    return tag_html[:-1].rstrip('/').rstrip() + f' {name}="{v}"' + ('/>' if tag_html.endswith('/>') else '>')


def apply_texts(src, t, page, lang, missing):
    out, i = [], 0
    prot = protected(src)
    def inside(p):
        return any(a <= p < b for a, b in prot)
    while True:
        m = OPEN.search(src, i)
        if not m:
            break
        if inside(m.start()):
            out.append(src[i:m.end()]); i = m.end(); continue
        tag, is_html, key = m.group(1).lower(), m.group(3), m.group(4)
        out.append(src[i:m.start()])
        open_tag = m.group(0)
        if key not in t:
            missing.add(key)
            out.append(open_tag); i = m.end(); continue
        if tag in VOID or open_tag.endswith('/>'):
            out.append(open_tag); i = m.end(); continue
        end = close_of(src, tag, m.end())
        val = t[key]
        out.append(open_tag + (val if is_html else H.escape(val, quote=False)))
        i = end            # resume at the closing tag: nested i18n elements were replaced with the parent
    out.append(src[i:])
    src = ''.join(out)

    def attrs(src, attr, target):
        prot = protected(src)
        def fix(m):
            if any(a <= m.start() < b for a, b in prot):
                return m.group(0)
            key = re.search(attr + r'="([^"]+)"', m.group(0)).group(1)
            if key not in t:
                missing.add(key); return m.group(0)
            return set_attr(m.group(0), target, t[key])
        return re.sub(r'<[a-zA-Z][^<>]*\b' + attr + r'="[^"]+"[^<>]*>', fix, src)
    src = attrs(src, 'data-i18n-placeholder', 'placeholder')
    src = attrs(src, 'data-i18n-aria', 'aria-label')
    return src


# ---------- head ----------
HREFLANG = re.compile(r'(?:[ \t]*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />\n){4}')
CANON_SCRIPT = re.compile(r"[ \t]*<script>\(function \(\) \{ var m = /\[\?&\]lang=\(en\|it\)\(&\|\$\)/\.exec\(location\.search\).*?</script>\n")


def hreflang_block(page):
    return (f'  <link rel="alternate" hreflang="el" href="{url_of(page)}" />\n'
            f'  <link rel="alternate" hreflang="en" href="{url_of(page, "en")}" />\n'
            f'  <link rel="alternate" hreflang="it" href="{url_of(page, "it")}" />\n'
            f'  <link rel="alternate" hreflang="x-default" href="{url_of(page)}" />\n')


def canon_script(page):
    base = url_of(page)
    stem = SITE + page[:-5]
    return ("  <script>(function () { var m = /[?&]lang=(en|it)(&|$)/.exec(location.search), l = document.createElement('link'); "
            f"l.rel = 'canonical'; l.href = m ? '{stem}.' + m[1] + '.html' : '{base}'; document.head.appendChild(l); }})();</script>\n")


def fix_original_head(page, src):
    """Same four hreflang links everywhere; ?lang=en|it canonicalises to the static copy."""
    if not HREFLANG.search(src) or not CANON_SCRIPT.search(src):
        raise SystemExit(f'{page}: hreflang block or canonical script not found')
    src = HREFLANG.sub(lambda m: hreflang_block(page), src, count=1)
    src = CANON_SCRIPT.sub(lambda m: canon_script(page), src, count=1)
    return src


def meta(src, attr, name, value):
    pat = re.compile(r'(<meta ' + attr + r'="' + re.escape(name) + r'" content=")[^"]*(")')
    return pat.sub(lambda m: m.group(1) + H.escape(value, quote=True) + m.group(2), src, count=1)


LANG_SCRIPT = '''  <script>
    // Static language copy (_src/i18n-static/build.py): the language buttons go to the sibling files.
    document.addEventListener('click', function (e) {
      var b = e.target.closest && e.target.closest('.lang-btn');
      if (!b) return;
      var l = b.getAttribute('data-lang'), to = { el: '__EL__', en: '__EN__', it: '__IT__' }[l];
      if (!to || l === '__LANG__') return;
      e.preventDefault(); e.stopImmediatePropagation();
      try { localStorage.setItem('aidedcam-lang', l); } catch (x) {}
      location.href = to + location.hash;
    }, true);
  </script>
'''


OG_ALT = {  # the home share card's alt text (og/home.png), used by the pages that share it
    'el': 'AidedCAM: Λογισμικό στα μέτρα σας. Φτιαγμένο για μία εταιρεία: τη δική σας. Autodesk Authorized Developer.',
    'en': 'AidedCAM: Software made to fit you. Built for one company: yours. Autodesk Authorized Developer.',
    'it': 'AidedCAM: Software su misura. Fatto per un’azienda: la vostra. Autodesk Authorized Developer.',
}


def make_copy(page, src, t, t_el, lang, copied, missing):
    out = apply_texts(src, t, page, lang, missing)
    # numbers the page's script writes at run time (the #lyseis timers): their unit words
    units = sorted(((t_el[k], t[k]) for k in t_el if k.startswith('unit.') and k in t), key=lambda p: -len(p[0]))
    def unit(m):
        v = m.group(2)
        for el_w, w in units:
            v = re.sub(r'(?<=\d )' + re.escape(el_w) + r'\b', w, v)
        return m.group(1) + v + m.group(3)
    out = re.sub(r'(<span class="bt-val[^"]*">)([^<]*)(</span>)', unit, out)
    # share-card alt text: the page's title, or the home card's line
    def alt(m):
        v = H.unescape(m.group(2))
        if v == t_el.get('_title'):
            v = t.get('_title', v)
        elif v == OG_ALT['el']:
            v = OG_ALT[lang]
        return m.group(1) + H.escape(v, quote=True) + m.group(3)
    out = re.sub(r'(<meta (?:property="og:image:alt"|name="twitter:image:alt") content=")([^"]*)(")', alt, out)
    out = re.sub(r'[ \t]*<meta name="keywords" content="[^"]*" />\n', '', out)   # Greek keywords; engines ignore them
    out = re.sub(r'<html lang="[^"]*"', f'<html lang="{lang}"', out, count=1)
    if '_title' in t:
        out = re.sub(r'<title>.*?</title>', lambda m: '<title>' + H.escape(t['_title'], quote=False) + '</title>', out, count=1, flags=re.S)
        out = meta(out, 'property', 'og:title', t['_title'])
        out = meta(out, 'name', 'twitter:title', t['_title'])
    if '_description' in t:
        out = meta(out, 'name', 'description', t['_description'])
        out = meta(out, 'property', 'og:description', t['_description'])
        out = meta(out, 'name', 'twitter:description', t['_description'])
    out = meta(out, 'property', 'og:url', url_of(page, lang))
    out = meta(out, 'property', 'og:locale', LOCALE[lang])
    own = url_of(page, lang)
    out = CANON_SCRIPT.sub(lambda m: f'  <link rel="canonical" href="{own}" />\n', out, count=1)
    # the language is fixed: the page's "?lang=" read becomes the literal
    reads = out.count("new URLSearchParams(window.location.search).get('lang')")
    if reads != 1:
        raise SystemExit(f'{page}: expected one ?lang= read, found {reads}')
    out = out.replace("new URLSearchParams(window.location.search).get('lang')", f"'{lang}'")
    # links to copied pages stay in this language
    def link(m):
        target, rest = m.group(2), m.group(3)
        return m.group(1) + (target[:-5] + f'.{lang}.html' if target in copied else target) + rest
    out = re.sub(r'(href=")([a-z0-9-]+\.html)([#"])', link, out)
    stem = page[:-5]
    out = out.replace('</body>', LANG_SCRIPT.replace('__EL__', page).replace('__EN__', f'{stem}.en.html')
                      .replace('__IT__', f'{stem}.it.html').replace('__LANG__', lang) + '</body>', 1)
    return out


def main():
    check = '--check' in sys.argv
    pages = pages_from_sitemap()
    stale, report = [], []
    for page in pages:
        src = open(page, encoding='utf-8').read()
        fixed = fix_original_head(page, src)
        if fixed != src:
            stale.append(page)
            if not check:
                open(page, 'w', encoding='utf-8', newline='').write(fixed)
        tr = translations(page, fixed)
        for lang in LANGS:
            missing = set()
            out = make_copy(page, fixed, tr[lang], tr['el'], lang, pages, missing)
            name = page[:-5] + f'.{lang}.html'
            old = open(name, encoding='utf-8').read() if os.path.exists(name) else None
            if old != out:
                stale.append(name)
                if not check:
                    open(name, 'w', encoding='utf-8', newline='').write(out)
            if missing:
                report.append(f'{name}: no {lang} text for {", ".join(sorted(missing))}')
    for r in report:
        print('  warning:', r)
    if check:
        if stale:
            print('out of date:', ', '.join(stale)); sys.exit(1)
        print(f'{len(pages)} pages, copies up to date')
    else:
        print(f'{len(pages)} pages -> {2 * len(pages)} copies; written: {len(stale)}')


if __name__ == '__main__':
    main()
