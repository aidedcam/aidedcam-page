#!/usr/bin/env python3
"""Builds one page per supported system (siemens-nx-automation.html, ...): what AidedCAM uses from
that system, a diagram of how a solution plugs into it, and where AidedCAM sits in it. Plain words
for a production manager, not for a programmer.

    python _src/case-pages/systems.py        from the repo root

The shell (head, nav, footer, consent, i18n) comes from build.py, like the case pages. Every line on
"what we use" must be confirmed by the owner (see the memory note of 2026-12-09); "can be automated"
lines for NX are the four abilities the owner confirmed. No prices, no client names.
The diagram drawings are isometric scenes from _src/contact-icons/iso.py's Scene, in the style of the
#lyseis growth drawings; their green lines (.ac) are the parts AidedCAM builds and draw themselves
when the diagram scrolls into view.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build import build
# the Scene class of the contact form's isometric icons; iso.py rewrites index.html when run, so only
# its Scene class and scene functions (everything before its option table) are taken
_iso = open(os.path.join(HERE, '..', 'contact-icons', 'iso.py'), encoding='utf-8').read()
exec(_iso[:_iso.index('out = {')])


def svg(scene, cls='sy-ico'):
    return scene.svg().replace('class="cf-ico"', f'class="{cls}"', 1)


# ---------- drawings ----------
def d_data():
    """Your data: the part model on a stack of sheets (tool library, rules)."""
    s = Scene()
    for i, z in enumerate((0, 0.5, 1.0)):
        s.box(i * 0.4, i * 0.4, z, 9, 6.5, 0.3)
    for k in range(3):
        s.ink([(1.6 + 0.8, 1.6 + k * 1.2 + 0.8, 1.3), (5.4 + 0.8, 1.6 + k * 1.2 + 0.8, 1.3)])
    s.box(5.6, 3.6, 1.3, 3.2, 2.6, 2.2)            # the part
    s.box(6.4, 4.4, 3.5, 1.6, 1.0, 0.9)
    return s

def d_addin():
    """The AidedCAM add-in: a panel with one raised button, outlined green."""
    s = Scene()
    s.box(0, 0, 0, 10, 7, 0.8)                     # the ribbon panel
    s.box(1.2, 1.2, 0.8, 2.2, 2.2, 0.5)            # other buttons
    s.box(1.2, 4.0, 0.8, 2.2, 2.2, 0.5)
    s.box(5.2, 2.0, 0.8, 3.6, 3.6, 1.3)            # our button
    z = 2.1
    s.line([(5.2, 2.0, z), (8.8, 2.0, z), (8.8, 5.6, z), (5.2, 5.6, z), (5.2, 2.0, z)])
    s.line([(6.2, 3.8, z), (7.0, 4.6, z), (7.9, 2.9, z)])   # a tick on it
    return s

def d_host():
    """The host system at work: a machine table with the part and the tool."""
    s = Scene()
    s.box(0, 0, 0, 10, 8, 1.2)
    s.box(2.5, 2, 1.2, 5.5, 4.5, 2.4)
    s.cyl(5.6, 5.4, 0.55, 4.6, 7.6)
    s.cyl(5.6, 5.4, 1.2, 7.6, 9.4)
    return s

def d_result():
    """The result: the part with its toolpath, a program sheet and a drawing sheet. Ink only: green is
    kept for what AidedCAM builds (the legend says so)."""
    s = Scene()
    s.box(0, 6.5, 0, 6, 4.5, 0.25)                 # drawing sheet
    s.ink([(0.8, 7.3, 0.25), (4.2, 7.3, 0.25), (4.2, 9.6, 0.25), (0.8, 9.6, 0.25)], close=True)
    s.box(7, 6.5, 0, 4, 4.5, 0.25)                 # program sheet
    for k in range(4):
        s.ink([(7.7, 7.2 + k * 0.9, 0.25), (9.9 - (k % 2) * 0.8, 7.2 + k * 0.9, 0.25)])
    s.box(2, 0, 0, 6.5, 5, 2.4)                    # the part
    z = 2.4
    s.ink([(2.7, 0.7, z), (7.8, 0.7, z), (7.8, 1.8, z), (2.7, 1.8, z), (2.7, 2.9, z), (7.8, 2.9, z), (7.8, 4.0, z), (2.7, 4.0, z)])
    return s


def d_ai():
    """The AI model (ai-automation.html): a processor on its board, with its pins."""
    s = Scene()
    s.box(0, 0, 0, 11, 11, 0.6)
    for k in range(4):
        a = 3.2 + k * 1.5
        for p, q in (((a, 0.8), (a, 2.5)), ((a, 8.5), (a, 10.2)), ((0.8, a), (2.5, a)), ((8.5, a), (10.2, a))):
            s.ink([(*p, 0.6), (*q, 0.6)])
    s.box(2.5, 2.5, 0.6, 6, 6, 1.3)
    s.box(4, 4, 1.9, 3, 3, 0.5)
    return s


# ---------- texts ----------
COMMON = {
 'el': {
  'case.back': 'Αρχική',
  'sy.how': 'Πώς δουλεύει',
  'sy.legend': 'Με πράσινο ό,τι φτιάχνει η AidedCAM.',
  'sy.use_title': 'Τι χρησιμοποιούμε',
  'sy.can_title': 'Τι μπορεί να γίνει αυτόματα',
  'sy.built_title': 'Λύση που φτιάξαμε',
  'sy.built_more': 'Δείτε πώς δουλεύει',
  'sy.ai_link': 'Δείτε τι μπορεί να προσθέσει η AI',
  'sy.poss_title': 'Δείτε τι μπορεί να γίνει',
  'a11y.video_pause': 'Παύση του βίντεο', 'a11y.video_play': 'Αναπαραγωγή του βίντεο',
  'sy.faq_title': 'Ερωτήσεις',
  'sy.faq_lic_q': 'Χρειάζεται άλλη άδεια λογισμικού;',
  'sy.faq_data_q': 'Ποιανού είναι τα αρχεία;',
  'sy.faq_data_a': 'Δικά σας. Τα αρχεία και τα δεδομένα που βγάζει η λύση μένουν στην εταιρεία σας, και αν σταματήσει η συνδρομή.',
  'sy.faq_time_q': 'Σε πόσο καιρό δουλεύει;',
  'sy.faq_time_a': 'Η πρώτη έκδοση είναι συνήθως σε χρήση μέσα σε έναν μήνα, ανάλογα με το τι χρειάζεστε. Απαντάμε εντός 48 ωρών με το πώς θα τη φτιάχναμε.',
  'sy.faq_way_q': 'Πρέπει να αλλάξουμε τον τρόπο που δουλεύουμε;',
  'sy.faq_way_a': 'Όχι. Η λύση ακολουθεί τη σειρά, τους κανόνες και τα πρότυπα που έχετε ήδη. Αυτό που κάνει ένας έμπειρος άνθρωπός σας με το χέρι γίνεται κανόνας που τρέχει με ένα κουμπί.',
  'case.cta_contact': 'Περιγράψτε τη δουλειά', 'case.cta_call': 'Κλείστε μια κλήση', 'case.cta_all': 'Όλες οι λύσεις',
 },
 'en': {
  'case.back': 'Home',
  'sy.how': 'How it works',
  'sy.legend': 'In green, what AidedCAM builds.',
  'sy.use_title': 'What we use',
  'sy.can_title': 'What can be automated',
  'sy.built_title': 'A solution we built',
  'sy.built_more': 'See how it works',
  'sy.ai_link': 'See what AI can add',
  'sy.poss_title': 'See what is possible',
  'a11y.video_pause': 'Pause the video', 'a11y.video_play': 'Play the video',
  'sy.faq_title': 'Questions',
  'sy.faq_lic_q': 'Do we need another software licence?',
  'sy.faq_data_q': 'Who owns the files?',
  'sy.faq_data_a': 'You do. The files and data the solution produces stay with your company, also if the subscription stops.',
  'sy.faq_time_q': 'How soon does it work?',
  'sy.faq_time_a': 'The first version is usually in use within a month, depending on what you need. We reply within 48 hours with how we would build it.',
  'sy.faq_way_q': 'Do we have to change the way we work?',
  'sy.faq_way_a': 'No. The solution follows the order, rules and standards you already have. What one of your experienced people does by hand becomes a rule that runs with one button.',
  'case.cta_contact': 'Describe the job', 'case.cta_call': 'Book a call', 'case.cta_all': 'All solutions',
 },
 'it': {
  'case.back': 'Home',
  'sy.how': 'Come funziona',
  'sy.legend': 'In verde, ciò che costruisce AidedCAM.',
  'sy.use_title': 'Cosa usiamo',
  'sy.can_title': 'Cosa si può automatizzare',
  'sy.built_title': 'Una soluzione realizzata',
  'sy.built_more': 'Guardate come funziona',
  'sy.ai_link': 'Guardate cosa può aggiungere l’AI',
  'sy.poss_title': 'Guardate cosa si può fare',
  'a11y.video_pause': 'Metti in pausa il video', 'a11y.video_play': 'Riproduci il video',
  'sy.faq_title': 'Domande',
  'sy.faq_lic_q': 'Serve un’altra licenza software?',
  'sy.faq_data_q': 'Di chi sono i file?',
  'sy.faq_data_a': 'Vostri. I file e i dati che la soluzione produce restano alla vostra azienda, anche se l’abbonamento si ferma.',
  'sy.faq_time_q': 'In quanto tempo funziona?',
  'sy.faq_time_a': 'La prima versione è di solito in uso entro un mese, secondo ciò che vi serve. Rispondiamo entro 48 ore con come la costruiremmo.',
  'sy.faq_way_q': 'Dobbiamo cambiare il modo in cui lavoriamo?',
  'sy.faq_way_a': 'No. La soluzione segue l’ordine, le regole e gli standard che avete già. Ciò che una vostra persona esperta fa a mano diventa una regola che parte con un pulsante.',
  'case.cta_contact': 'Descrivete il lavoro', 'case.cta_call': 'Prenota una chiamata', 'case.cta_all': 'Tutte le soluzioni',
 },
}

CSS = '''
    /* ===== SYSTEM PAGE =====
       What AidedCAM uses from one system and where it plugs in. The diagram: four nodes left to
       right (top to bottom below 900px), the middle two inside a dashed frame named after the
       system, the link between them labelled with the system's interface. Green is AidedCAM's part.
       It builds up once on screen (.fade-in -> .visible): nodes in order, then the green lines draw. */
    .cs-eyebrow { font-family: var(--font-mono); font-size: 0.7rem; font-weight: 500; letter-spacing: 0.14em; text-transform: uppercase; color: var(--accent-deep); }
    .cs-hero { padding: clamp(4.5rem, 9vw, 7rem) 0 clamp(2.5rem, 5vw, 3.5rem); border-bottom: 1px solid var(--line); }
    .cs-hero h1 { margin: 1rem 0 0; max-width: 22ch; font-family: var(--font-display); font-weight: 300; font-size: clamp(2.2rem, 4.6vw, 3.7rem); line-height: 1.08; color: var(--ink); }
    .cs-hero h1 strong { display: block; font-weight: 600; color: var(--accent-deep); }
    .cs-lead { max-width: 42rem; margin: 1.4rem 0 0; font-size: 1.15rem; line-height: 1.6; color: var(--ink-soft); }
    .sy-sec { padding: clamp(3rem, 6vw, 4.5rem) 0; border-bottom: 1px solid var(--line); }
    .sy-sec > .container > h2 { margin: 0 0 2rem; font-family: var(--font-display); font-weight: 300; font-size: clamp(1.8rem, 3.2vw, 2.5rem); line-height: 1.15; color: var(--ink); }

    .sy-flow { display: grid; grid-template-columns: 1fr 2.3rem 2.3fr 2.3rem 1fr; align-items: stretch; }
    .sy-frame { grid-column: 3; display: grid; grid-template-columns: 1fr 7rem 1fr; align-items: stretch; position: relative;
      border: 1.5px dashed var(--line-strong); border-radius: 6px; padding: 2.2rem 0.9rem 0.9rem; }
    .sy-frame-label { position: absolute; top: 0.7rem; left: 1rem; display: flex; align-items: center; gap: 0.45rem;
      font-family: var(--font-mono); font-size: 0.66rem; font-weight: 500; letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); }
    .sy-frame-label img { width: 16px; height: 16px; object-fit: contain; }
    .sy-node { display: flex; flex-direction: column; align-items: center; text-align: center; padding: 1.1rem 0.9rem 1.2rem;
      background: var(--panel); border: 1px solid var(--line); border-radius: 4px; }
    .sy-node.is-ours { border-color: var(--accent); box-shadow: 0 0 0 3px color-mix(in srgb, var(--accent) 14%, transparent); }
    .sy-ico { display: block; width: auto; max-width: 100%; height: 92px; margin: 0 auto 0.9rem; overflow: visible; }
    .sy-ico path, .sy-ico ellipse { stroke: var(--ink-soft); stroke-width: 0.9; stroke-linejoin: round; stroke-linecap: round; }
    .sy-ico .ln { stroke: var(--muted); stroke-width: 0.7; }
    .sy-ico .ac { stroke: var(--accent); stroke-width: 1.6; stroke-dasharray: 100; stroke-dashoffset: 100; transition: stroke-dashoffset 1s var(--ease-out) 0.9s; }
    .sy-flow.visible .sy-ico .ac { stroke-dashoffset: 0; }
    .sy-node:not(.is-ours) .sy-ico .ac { stroke: var(--ink-soft); stroke-width: 0.9; stroke-dasharray: none; stroke-dashoffset: 0; }
    .sy-num { font-family: var(--font-mono); font-size: 0.64rem; font-weight: 500; letter-spacing: 0.14em; color: var(--accent-deep); }
    .sy-node h3 { margin: 0.35rem 0 0.45rem; font-family: var(--font-display); font-weight: 600; font-size: 1.08rem; line-height: 1.25; color: var(--ink); }
    .sy-node p { margin: 0; font-size: 0.88rem; line-height: 1.5; color: var(--ink-soft); }
    /* arrows: a line with SVG chevron heads (crisp at any size); the line runs into each chevron's tip */
    .sy-arrow { display: flex; align-items: center; align-self: center; margin: 0 0.45rem; color: var(--line-strong);
      transform-origin: left; transform: scaleX(0); transition: transform 0.5s var(--ease-out); }
    .sy-arrow i { flex: 1; height: 1.5px; border-radius: 1px; background: currentColor; }
    .sy-head { flex: none; width: 8px; height: 10px; overflow: visible; }
    .sy-head path { fill: none; stroke: currentColor; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
    .sy-head-r { margin-left: -6.5px; }
    .sy-head-l { margin-right: -6.5px; transform: rotate(180deg); }
    .sy-arrow.is-api { margin: 0 0.6rem; color: var(--accent); }
    .sy-arrow.is-api i { height: 2px; }
    .sy-arrow.is-api .sy-head path { stroke-width: 1.9; }
    /* centred by left/right, not by transform: the fade-in below animates the transform */
    .sy-api { position: absolute; left: 0; right: 0; bottom: calc(50% + 0.6rem); margin: 0 auto; width: 6.6rem; text-align: center; line-height: 1.3;
      font-family: var(--font-mono); font-size: 0.68rem; font-weight: 600; letter-spacing: 0.06em; color: var(--accent-deep); }
    .sy-link { position: relative; display: flex; align-items: center; }
    .sy-link .sy-arrow { flex: 1; }
    .sy-flow .sy-node, .sy-flow .sy-api { opacity: 0; transform: translateY(8px); transition: opacity 0.5s var(--ease-out), transform 0.5s var(--ease-out); }
    .sy-flow.visible .sy-node, .sy-flow.visible .sy-api { opacity: 1; transform: none; }
    .sy-flow.visible .sy-arrow { transform: scaleX(1); }
    .sy-flow.visible .sy-n2 { transition-delay: 0.25s; } .sy-flow.visible .sy-a1 { transition-delay: 0.15s; }
    .sy-flow.visible .sy-n3, .sy-flow.visible .sy-api { transition-delay: 0.5s; } .sy-flow.visible .sy-a2 { transition-delay: 0.4s; }
    .sy-flow.visible .sy-n4 { transition-delay: 0.75s; } .sy-flow.visible .sy-a3 { transition-delay: 0.65s; }
    .sy-legend { display: flex; align-items: center; gap: 0.5rem; margin: 1.2rem 0 0; font-size: 0.85rem; color: var(--muted); }
    .sy-legend::before { content: ""; width: 18px; height: 3px; background: var(--accent); border-radius: 2px; }

    .sy-use { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); border-top: 1px solid var(--line); }
    .sy-use li { padding: 1.2rem 1.4rem 1.3rem 0; border-bottom: 1px solid var(--line); }
    .sy-use b { display: block; font-family: var(--font-mono); font-size: 0.8rem; font-weight: 600; letter-spacing: 0.04em; color: var(--accent-deep); }
    .sy-use span { display: block; margin-top: 0.4rem; max-width: 30rem; font-size: 0.98rem; line-height: 1.55; color: var(--ink-soft); }
    .sy-can { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 0.8rem 2rem; }
    .sy-can li { position: relative; padding-left: 1.6rem; font-size: 1.02rem; line-height: 1.5; color: var(--ink); }
    .sy-can li::before { content: ""; position: absolute; left: 0; top: 0.45em; width: 0.7rem; height: 0.38rem; border-left: 2px solid var(--accent); border-bottom: 2px solid var(--accent); transform: rotate(-45deg); }
    .sy-built { background: var(--panel); border: 1px solid var(--line-strong); border-radius: 4px; overflow: hidden; }
    .sy-built-body { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 1rem 3rem; align-items: center; padding: 1.6rem 1.8rem; }
    /* with the solution's own clip: the clip on the left, the text and the measured result beside it */
    .sy-built.has-media { display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr); align-items: stretch; }
    .sy-built.has-media .sy-media { height: 100%; min-height: 100%; }
    .sy-built.has-media .sy-built-body { grid-template-columns: 1fr; align-content: center; gap: 1.4rem; }
    .sy-builts { display: grid; gap: 1.6rem; }
    .sy-result s, .sy-result b { white-space: nowrap; }
    .sy-built h3 { margin: 0.4rem 0 0.5rem; font-family: var(--font-display); font-weight: 500; font-size: 1.3rem; color: var(--ink); }
    .sy-built p { margin: 0; max-width: 34rem; color: var(--ink-soft); line-height: 1.55; }
    .sy-built a { display: inline-block; margin-top: 0.9rem; font-size: 0.9rem; font-weight: 600; color: var(--accent-deep); text-decoration: underline; text-underline-offset: 3px; }
    .sy-result { display: flex; align-items: baseline; flex-wrap: wrap; gap: 0.3rem 1rem; }
    .sy-result s { font-family: var(--font-display); font-weight: 300; font-size: 1.9rem; color: var(--faint); text-decoration-color: var(--accent); text-decoration-thickness: 3px; }
    .sy-result b { font-family: var(--font-display); font-weight: 300; font-size: 2.6rem; color: var(--accent-deep); }
    .sy-result span { flex-basis: 100%; font-size: 0.85rem; color: var(--muted); }
    .sy-poss { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)); gap: 1.6rem 2rem; }
    .sy-card { margin: 0; background: var(--panel); border: 1px solid var(--line-strong); border-radius: 4px; overflow: hidden; }
    .sy-media { position: relative; aspect-ratio: 16 / 10; background: var(--paper-2); }
    .sy-media video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
    .sy-toggle { position: absolute; z-index: 2; left: 0.6rem; bottom: 0.6rem; width: 30px; height: 30px; padding: 0;
      display: flex; align-items: center; justify-content: center; color: var(--ink); background: rgba(244, 243, 238, 0.85);
      border: 1px solid var(--line-strong); border-radius: 2px; cursor: pointer; transition: border-color 0.2s ease, background 0.2s ease; }
    .sy-toggle[hidden] { display: none; }
    .sy-toggle:hover { border-color: var(--ink); background: var(--panel); }
    .sy-toggle:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
    /* play and pause sit on top of each other and turn into one another; a press shrinks the button */
    .sy-toggle svg { position: absolute; width: 11px; height: 11px; transition: opacity 0.15s ease, transform 0.2s var(--ease-out); }
    .sy-toggle .hv-play, .sy-toggle.is-paused .hv-pause { opacity: 0; transform: rotate(-90deg) scale(0.6); }
    .sy-toggle.is-paused .hv-pause { transform: rotate(90deg) scale(0.6); }
    .sy-toggle.is-paused .hv-play { opacity: 1; transform: none; }
    .sy-toggle { transition: border-color 0.2s ease, background 0.2s ease, transform 0.2s var(--ease-out); }
    .sy-toggle:active { transform: scale(0.96); transition-duration: 0.08s; }
    .sy-card figcaption { padding: 1.1rem 1.3rem 1.3rem; }
    /* the AI page: an intro under the section title, the sectors as a hairline grid */
    .sy-sec > .container > h2.has-lead { margin-bottom: 0.9rem; }
    .sy-lead { max-width: 44rem; margin: 0 0 2rem; font-size: 1.08rem; line-height: 1.6; color: var(--ink-soft); }
    .sy-poss.is-design .sy-toggle { left: auto; right: 0.6rem; }   /* the build videos carry their captions bottom left */
    .sy-poss.is-single { max-width: 800px; }
    .sy-note { margin: 1.1rem 0 0; font-size: 0.85rem; color: var(--muted); }
    .sy-sectors { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 320px), 1fr)); gap: 0 2.4rem; border-top: 1px solid var(--line); }
    .sy-sectors > li { padding: 1.4rem 0 1.6rem; border-bottom: 1px solid var(--line); }
    .sy-sectors h3 { margin: 0 0 0.8rem; font-family: var(--font-display); font-weight: 500; font-size: 1.25rem; color: var(--ink); }
    .sy-sectors .sy-can { grid-template-columns: 1fr; gap: 0.6rem; }
    .sy-sectors .sy-can li { font-size: 0.97rem; color: var(--ink-soft); }
    .sy-card h3 { margin: 0 0 0.45rem; font-family: var(--font-display); font-weight: 500; font-size: 1.2rem; color: var(--ink); }
    .sy-card p { margin: 0; line-height: 1.55; color: var(--ink-soft); }
    /* FAQ: "+" turns into "x" like the homepage FAQ, and the answer opens to its height (browsers
       without ::details-content open it at once) */
    .sy-faq { interpolate-size: allow-keywords; }
    .sy-faq details { border-top: 1px solid var(--line); padding: 1rem 0; }
    .sy-faq details:last-child { border-bottom: 1px solid var(--line); }
    .sy-faq summary { cursor: pointer; font-weight: 600; color: var(--ink); list-style: none; display: flex; justify-content: space-between; align-items: center; gap: 1rem; }
    .sy-faq summary::-webkit-details-marker { display: none; }
    .sy-faq summary::after { content: "+"; flex: none; font-weight: 300; font-size: 1.5rem; line-height: 1; color: var(--accent); transition: transform 0.2s ease; }
    .sy-faq details[open] summary::after { transform: rotate(45deg); }
    .sy-faq summary:hover { color: var(--accent-deep); }
    .sy-faq details::details-content { block-size: 0; overflow: hidden; transition: block-size 0.25s var(--ease-out), content-visibility 0.25s allow-discrete; }
    .sy-faq details[open]::details-content { block-size: auto; }
    .cs-cta a:active { transform: scale(0.96); transition-duration: 0.08s; }
    .sy-faq details p { margin: 0.7rem 0 0; max-width: 44rem; line-height: 1.6; color: var(--ink-soft); }
    .sy-out { padding: clamp(3rem, 6vw, 5rem) 0; background: var(--paper-2); text-align: center; }
    .sy-out h2 { margin: 0 auto; max-width: 24ch; font-family: var(--font-display); font-weight: 300; font-size: clamp(1.8rem, 3.4vw, 2.6rem); line-height: 1.15; color: var(--ink); }
    .sy-out h2 strong { font-weight: 600; color: var(--accent-deep); }
    .sy-out p { max-width: 36rem; margin: 1rem auto 0; font-size: 1.05rem; line-height: 1.6; color: var(--ink-soft); }
    .cs-cta { display: flex; justify-content: center; align-items: center; flex-wrap: wrap; gap: 0.8rem 1.2rem; margin-top: 1.8rem; }
    .cs-all { display: inline-block; margin-top: 1.4rem; font-size: 0.85rem; font-weight: 600; color: var(--accent-deep); text-decoration: underline; text-underline-offset: 3px; }
    @media (max-width: 900px) {
      .nav-back { display: none; }
      .sy-flow, .sy-frame { grid-template-columns: 1fr; }
      .sy-frame { grid-column: 1; padding-top: 2.4rem; }
      .sy-arrow, .sy-link { height: 2.4rem; }
      .sy-arrow { justify-self: center; flex-direction: column; width: 10px; height: 2rem; margin: 0.2rem 0; transform-origin: top; transform: scaleY(0); }
      .sy-arrow i { width: 1.5px; height: auto; }
      .sy-head-r { margin: -6.5px 0 0; transform: rotate(90deg); }
      .sy-head-l { margin: 0 0 -6.5px; transform: rotate(-90deg); }
      .sy-arrow.is-api i { width: 2px; }
      .sy-link { justify-content: center; height: 3.2rem; }
      .sy-link .sy-arrow { flex: none; height: 2.6rem; margin: 0; }
      .sy-api { left: calc(50% + 1rem); right: auto; margin: 0; bottom: auto; top: 50%; width: auto; white-space: nowrap; text-align: left; transform: translateY(-50%); }
      .sy-flow.visible .sy-api { transform: translateY(-50%); }
      .sy-flow.visible .sy-arrow { transform: scaleY(1); }
      .sy-built-body, .sy-built.has-media { grid-template-columns: 1fr; }
      .cs-cta { flex-direction: column; align-items: stretch; }
    }
'''


def page(w, S):
    """S: one entry of systems_data.SYSTEMS."""
    PAGE, SLUG, ICON, USE, BUILT, SCHEMA = S['page'], S['slug'], S['icon'], S['use'], S.get('built'), S['schema']
    CAN_N, POSS = S['can'], S.get('poss', [])
    T = {l: {**COMMON[l], **S['T'][l]} for l in ('el', 'en', 'it')}
    EL = T['el']
    def tx(k, tag='span', html=False):
        a = 'data-i18n-html' if html else 'data-i18n'
        return f'<{tag} {a}="{k}">{EL[k]}</{tag}>'
    nodes = [d_data(), d_addin(), globals()[S['host']](), globals()[S['result']]()]
    def node(i):
        ours = ' is-ours' if i == 2 else ''
        return (f'<div class="sy-node sy-n{i}{ours}">{svg(nodes[i-1])}<div class="sy-num">0{i}</div>'
                f'{tx(f"sy.n{i}_t", "h3")}{tx(f"sy.n{i}_d", "p")}</div>')
    icon_img = f'<img src="icons/{ICON}" alt="" width="16" height="16" loading="lazy">' if ICON else ''
    flow = f'''<div class="sy-flow fade-in">
              {node(1)}
              <div class="sy-arrow sy-a1" aria-hidden="true"><i></i><svg class="sy-head sy-head-r" viewBox="0 0 8 10"><path d="M1.5 1.5 6.5 5 1.5 8.5"/></svg></div>
              <div class="sy-frame">
                <div class="sy-frame-label">{icon_img}{tx("sy.frame")}</div>
                {node(2)}
                <div class="sy-link"><div class="sy-arrow is-api sy-a2" aria-hidden="true"><svg class="sy-head sy-head-l" viewBox="0 0 8 10"><path d="M1.5 1.5 6.5 5 1.5 8.5"/></svg><i></i><svg class="sy-head sy-head-r" viewBox="0 0 8 10"><path d="M1.5 1.5 6.5 5 1.5 8.5"/></svg></div><span class="sy-api" data-i18n="sy.link">{EL["sy.link"]}</span></div>
                {node(3)}
              </div>
              <div class="sy-arrow sy-a3" aria-hidden="true"><i></i><svg class="sy-head sy-head-r" viewBox="0 0 8 10"><path d="M1.5 1.5 6.5 5 1.5 8.5"/></svg></div>
              {node(4)}
            </div>
            <p class="sy-legend">{EL["sy.legend"]}</p>'''.replace(f'<p class="sy-legend">{EL["sy.legend"]}</p>', f'<p class="sy-legend" data-i18n="sy.legend">{EL["sy.legend"]}</p>')
    # a name of None: the heading is a translated text (the AI page), not a product name
    use = ''.join(f'<li>{f"<b>{name}</b>" if name else tx(f"sy.{k}_t", "b")}{tx(f"sy.{k}_d")}</li>' for name, k in USE)
    can = ''.join(f'<li data-i18n="sy.c{i}">{EL[f"sy.c{i}"]}</li>' for i in range(1, CAN_N + 1))
    can_sec = f'''        <section class="sy-sec">
          <div class="container">
            <h2 data-i18n="sy.can_title">{EL["sy.can_title"]}</h2>
            <ul class="sy-can fade-in">{can}</ul>
            <a href="ai-automation.html" class="cs-all" data-i18n="sy.ai_link">{EL["sy.ai_link"]}</a>
          </div>
        </section>
''' if CAN_N else ''
    def clip(video, poster):
        return (f'<div class="sy-media"><video muted loop playsinline preload="none" disablepictureinpicture disableremoteplayback '
                f'width="960" height="600" poster="{poster}" data-src="{video}"></video>'
                f'<button type="button" class="sy-toggle" aria-label="{EL["a11y.video_play"]}" data-i18n-aria="a11y.video_play" hidden>'
                '<svg class="hv-pause" viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2 1h3v10H2zM7 1h3v10H7z" fill="currentColor"/></svg>'
                '<svg class="hv-play" viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M3 1l8 5-8 5z" fill="currentColor"/></svg>'
                '</button></div>')
    BUILT_MEDIA = S.get('built_media')
    built = ''
    if BUILT:
        built = f'''
        <section class="sy-sec">
          <div class="container">
            <h2 data-i18n="sy.built_title">{EL["sy.built_title"]}</h2>
            <div class="sy-built fade-in{' has-media' if BUILT_MEDIA else ''}">
              {clip(*BUILT_MEDIA) if BUILT_MEDIA else ''}
              <div class="sy-built-body">
                <div>
                  <div class="cs-eyebrow" data-i18n="sy.built_title">{EL["sy.built_title"]}</div>
                  {tx("sy.built_t", "h3")}
                  {tx("sy.built_d", "p")}
                  <a href="{BUILT}" data-i18n="sy.built_more">{EL["sy.built_more"]}</a>
                </div>
                <p class="sy-result"><s data-i18n="sy.built_v_before">{EL["sy.built_v_before"]}</s><b data-i18n="sy.built_v_after">{EL["sy.built_v_after"]}</b><span data-i18n="sy.built_what">{EL["sy.built_what"]}</span></p>
              </div>
            </div>
          </div>
        </section>'''
    BUILTS = S.get('builts', [])           # [(key, href, video, poster)]: solutions with their own clip
    if BUILTS:
        cards = ''.join(f'''
            <div class="sy-built fade-in has-media">
              {clip(video, poster)}
              <div class="sy-built-body">
                <div>
                  <div class="cs-eyebrow" data-i18n="sy.{k}_label">{EL[f"sy.{k}_label"]}</div>
                  {tx(f"sy.{k}_t", "h3")}
                  {tx(f"sy.{k}_d", "p")}
                  <a href="{href}" data-i18n="sy.built_more">{EL["sy.built_more"]}</a>
                </div>
                <p class="sy-result"><s data-i18n="sy.{k}_v_before">{EL[f"sy.{k}_v_before"]}</s><b data-i18n="sy.{k}_v_after">{EL[f"sy.{k}_v_after"]}</b><span data-i18n="sy.{k}_what">{EL[f"sy.{k}_what"]}</span></p>
              </div>
            </div>''' for k, href, video, poster in BUILTS)
        built = f'''
        <section class="sy-sec">
          <div class="container">
            <h2 data-i18n="sy.builts_title">{EL["sy.builts_title"]}</h2>
            <div class="sy-builts">{cards}
            </div>
          </div>
        </section>'''
    poss = ''
    if POSS:
        cards = ''.join(
            f'<figure class="sy-card fade-in">{clip(video, poster)}'
            f'<figcaption>{tx(f"sy.{k}_t", "h3")}{tx(f"sy.{k}_d", "p")}</figcaption></figure>'
            for k, video, poster in POSS)
        poss = f'''
        <section class="sy-sec">
          <div class="container">
            <h2 data-i18n="sy.poss_title">{EL["sy.poss_title"]}</h2>
            <div class="sy-poss{" is-single" if S.get("design") else ""}">{cards}</div>
          </div>
        </section>'''
    # the AI page (ai_data.py) opens with its 3D design clips and the sectors, before the diagram
    first = ''
    if S.get('design'):
        cards = ''.join(
            f'<figure class="sy-card fade-in">{clip(video, poster)}'
            f'<figcaption>{tx(f"sy.{k}_t", "h3")}{tx(f"sy.{k}_d", "p")}</figcaption></figure>'
            for k, video, poster in S['design'])
        sect = ''.join(
            f'<li>{tx(f"sy.k{i}_t", "h3")}<ul class="sy-can">{tx(f"sy.k{i}_a", "li")}{tx(f"sy.k{i}_b", "li")}</ul></li>'
            for i in range(1, S['sectors'] + 1))
        first = f'''
        <section class="sy-sec">
          <div class="container">
            <h2 class="has-lead" data-i18n="sy.design_title">{EL["sy.design_title"]}</h2>
            {tx("sy.design_d", "p").replace("<p ", '<p class="sy-lead" ', 1)}
            <div class="sy-poss is-design">{cards}</div>
            {tx("sy.design_note", "p").replace("<p ", '<p class="sy-note" ', 1)}
          </div>
        </section>

        <section class="sy-sec">
          <div class="container">
            <h2 data-i18n="sy.sect_title">{EL["sy.sect_title"]}</h2>
            <ul class="sy-sectors fade-in">{sect}</ul>
            <a href="index.html#contact" class="cs-all" data-i18n="sy.sect_ask">{EL["sy.sect_ask"]}</a>
          </div>
        </section>
'''
    # after both clip sections, so it finds every clip (it runs as the page is parsed)
    BUILT_MEDIA = BUILT_MEDIA or BUILTS
    clip_script = '''
        <script>
          // The clips play only while on screen, after the page has loaded, like the #lyseis loops (no src in
          // the markup, data-src). Under reduced motion or Save-Data they stay on their poster; the button
          // can still start them. A pause from the button holds until the button plays it again.
          (function () {
            var cards = document.querySelectorAll('.sy-media');
            if (!cards.length) return;
            var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches || (navigator.connection && navigator.connection.saveData);
            function label(key) { var t = window.translations && translations[document.documentElement.lang]; return (t && t[key]) || ''; }
            function play(v) { if (!v.getAttribute('src')) v.src = v.getAttribute('data-src'); var p = v.play(); if (p && p.catch) p.catch(function () {}); }
            function show(b, paused) {
              b.classList.toggle('is-paused', paused);
              b.setAttribute('data-i18n-aria', paused ? 'a11y.video_play' : 'a11y.video_pause');
              var l = label(paused ? 'a11y.video_play' : 'a11y.video_pause');
              if (l) b.setAttribute('aria-label', l);   // before the page's translations load, keep the markup's label
            }
            cards.forEach(function (c) {
              var v = c.querySelector('video'), b = c.querySelector('.sy-toggle');
              b.hidden = false; show(b, true);
              b.addEventListener('click', function () {
                if (v.paused) { c.dataset.held = ''; play(v); } else { c.dataset.held = '1'; v.pause(); }
              });
              v.addEventListener('play', function () { show(b, false); });
              v.addEventListener('pause', function () { show(b, true); });
            });
            if (still || !('IntersectionObserver' in window)) return;
            window.addEventListener('load', function () {
              var io = new IntersectionObserver(function (entries) {
                entries.forEach(function (e) {
                  var c = e.target, v = c.querySelector('video');
                  if (e.isIntersecting) { if (!c.dataset.held) play(v); }
                  else if (!v.paused) v.pause();
                });
              }, { threshold: 0.35 });
              cards.forEach(function (c) { io.observe(c); });
            });
          })();
        </script>''' if (POSS or BUILT_MEDIA) else ''
    faq_keys = S.get('faq', ['lic', 'data', 'time', 'way'])
    faq = ''.join(f'<details>{tx(f"sy.faq_{k}_q", "summary")}{tx(f"sy.faq_{k}_a", "p")}</details>' for k in faq_keys)

    main = f'''  <main id="main" class="roi-content">
        <section class="cs-hero">
          <div class="container">
            <div class="cs-eyebrow" data-i18n="case.label">{EL['case.label']}</div>
            <h1 data-i18n-html="case.title">{EL['case.title']}</h1>
            <p class="cs-lead" data-i18n="case.lead">{EL['case.lead']}</p>
          </div>
        </section>

{first}        <section class="sy-sec">
          <div class="container">
            <h2 data-i18n="sy.how">{EL["sy.how"]}</h2>
            {flow}
          </div>
        </section>

        <section class="sy-sec">
          <div class="container">
            <h2 data-i18n="sy.use_title">{EL["sy.use_title"]}</h2>
            <ul class="sy-use fade-in">{use}</ul>
          </div>
        </section>

{can_sec}{poss}{built}{clip_script}
        <section class="sy-sec sy-faq">
          <div class="container">
            <h2 data-i18n="sy.faq_title">{EL["sy.faq_title"]}</h2>
            {faq}
          </div>
        </section>

        <script>
          // the asks on this page count as click_call_to_action, location system_<slug> (the stats page reads location)
          document.addEventListener('click', function (ev) {{
            var a = ev.target.closest && ev.target.closest('.cs-cta a, .cs-all, .sy-built a');
            if (a && typeof gaEvent === 'function') gaEvent('click_call_to_action', {{ text: a.textContent.trim(), href: a.href || '', location: 'system___SLUG__' }});
          }});
        </script>
        <section class="sy-out">
          <div class="container">
            <h2 data-i18n-html="sy.out_title">{EL['sy.out_title']}</h2>
            <p data-i18n="sy.out_text">{EL['sy.out_text']}</p>
            <div class="cs-cta">
              <a href="index.html#contact" class="btn-primary" data-i18n="case.cta_contact">{EL['case.cta_contact']}</a>
              <a href="call.html" class="btn-secondary" data-i18n="case.cta_call">{EL['case.cta_call']}</a>
            </div>
            <a href="index.html#lyseis" class="cs-all" data-i18n="case.cta_all">{EL['case.cta_all']}</a>
          </div>
        </section>

    __FOOTER__  </main>

    '''
    en = T['en']
    ld = [{
        '@context': 'https://schema.org', '@type': 'Service',
        **SCHEMA,
        'url': f'https://www.aidedcam.com/{PAGE}',
        'provider': {'@type': 'Organization', 'name': 'AidedCAM', 'url': 'https://www.aidedcam.com/'},
        'areaServed': ['Greece', 'Italy', 'Belgium', 'Switzerland', 'Austria', 'Germany'],
        'availableLanguage': ['el', 'en', 'it'],
    }, {
        '@context': 'https://schema.org', '@type': 'FAQPage',
        'mainEntity': [{'@type': 'Question', 'name': en[f'sy.faq_{k}_q'],
                        'acceptedAnswer': {'@type': 'Answer', 'text': en[f'sy.faq_{k}_a']}} for k in faq_keys],
    }]
    # without JS the diagram must still show (it only builds up once .fade-in turns .visible)
    head_extra = ('  <noscript><style>.sy-flow .sy-node, .sy-flow .sy-api { opacity: 1 !important; } .sy-flow .sy-node { transform: none !important; }'
                  ' .sy-arrow { transform: none !important; } .sy-ico .ac { stroke-dashoffset: 0 !important; }</style></noscript>\n')
    head_extra += ''.join('  <script type="application/ld+json">\n' + json.dumps(x, ensure_ascii=False, indent=2) + '\n  </script>\n' for x in ld)
    build(w, PAGE, T, [], '', SLUG, main_html=main, css_extra=CSS, head_extra=head_extra)


if __name__ == '__main__':
    from systems_data import SYSTEMS
    w = open('what-you-gain.html', encoding='utf-8').read()
    for entry in SYSTEMS:      # not S: iso.py's scale is a module-level S
        page(w, entry)
    from ai_data import AI     # ai-automation.html: the same shell, with its own opening sections
    page(w, AI)
