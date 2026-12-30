import sys, json
sys.path.insert(0, '/home/user/urban-rehab/.claude/skills/urban-minimal-type/kit/scripts')
from minimal import scene, captions, make_index
P = '/home/user/urban-rehab/warm-up'; OUT = P + '/compositions'
A = '#ff6b5b'   # coral accent (sakit-bahu was yellow)
E = 55.94

# line icons, 140x140 viewBox, every path pathLength=1
ICON = {
 'bolt':  '<path pathLength="1" d="M82 8 L34 78 L68 78 L56 132 L106 56 L72 56 Z" />',
 'cycle': '<path pathLength="1" d="M112 74 A44 44 0 1 1 74 28" /><path pathLength="1" d="M62 12 L78 28 L62 44" />',
 'check': '<path pathLength="1" d="M20 70 A50 50 0 1 0 120 70 A50 50 0 1 0 20 70" /><path pathLength="1" d="M45 72 L63 90 L97 52" />',
 'chart': '<path pathLength="1" d="M14 118 L52 80 L78 100 L124 44" /><path pathLength="1" d="M94 44 L124 44 L124 74" />',
 'shoe':  '<path pathLength="1" d="M12 100 L12 56 L42 56 C52 72 74 76 96 78 C116 80 130 88 130 104 L12 104 Z" /><path pathLength="1" d="M36 64 L48 56 M48 74 L60 66 M60 80 L72 72" />',
 'chat':  '<path pathLength="1" d="M16 26 L124 26 L124 96 L62 96 L36 122 L38 96 L16 96 Z" /><path pathLength="1" d="M42 54 L98 54 M42 72 L80 72" />',
}
def icon(id, name, top, size=120):
    return f'    <svg id="{id}" class="ic" style="top: {top}px; width: {size}px; height: {size}px;" viewBox="0 0 140 140" data-layout-ignore>{ICON[name]}</svg>'
def t(id, text, top, size, cls='t', extra=''):
    return f'    <div id="{id}" class="{cls}" style="top: {top}px; font-size: {size}px;{extra}">{text}</div>'
def k(id, text, top):
    return f'    <div id="{id}" class="k" style="top: {top}px;">{text}</div>'
def bar(id, top, w):
    return f'    <div id="{id}" class="bar" style="top: {top}px; width: {w}px;"></div>'

BEATS = [('hook', 0), ('why', 2.32), ('risk', 11.63), ('shoe', 17.2), ('cost', 29.33), ('wajib', 40.02), ('cta', 47.96)]
def L(beat, at): return round(at - dict(BEATS)[beat], 2)

# 1) hook 0-2.32 — the question, stacked left of the face
scene(OUT, 'hook', '', '\n'.join([
    k('h0', 'kenapa', 430), t('h1', 'warm up', 474, 104, 't y'), t('h2', 'penting?', 590, 76)]),
  f'''    tl.set("#h0", {{ opacity: 1 }}, 0);
    up("#h1", 0.05); up("#h2", {L('hook', 0.42)});
    out(["#h0", "#h1", "#h2"], 2.08);''', A)

# 2) why 2.32-11.63 — 01/02/03 counter with drawn icons
items = [('w1', 'bolt', 'aktifkan', 'muscle', 5.44), ('w2', 'cycle', 'mobility', 'bagus', 7.86), ('w3', 'check', 'muscle', 'dah ready', 10.30)]
body = [k('wk', 'warm up bantu', 330)]
js = [f'    up("#wk", {L("why", 4.5)});']
for n, (i, ic, a, b, at) in enumerate(items):
    body += [icon(i + 'i', ic, 390, 110), f'    <div id="{i}n" class="k" style="top: 430px; left: 260px;">0{n+1} / 03</div>', t(i + 'a', a, 528, 66), t(i + 'b', b, 602, 66, 't y')]
    s = L('why', at)
    js.append(f'    draw("#{i}i path", {s - 0.1}, 0.5); up("#{i}n", {s - 0.1}); up("#{i}a", {s}); up("#{i}b", {s + 0.35});')
    if n < 2: js.append(f'    out(["#{i}i", "#{i}n", "#{i}a", "#{i}b"], {L("why", items[n+1][4]) - 0.36});')
js.append(f'    out(["#wk", "#w3i", "#w3n", "#w3a", "#w3b"], {L("why", 11.42)});')
scene(OUT, 'why', '', '\n'.join(body), '\n'.join(js), A)

# 3) risk 11.63-16.52 — the warning, with the one impact on "tinggi"
scene(OUT, 'risk', '', '\n'.join([
    k('r0', 'tak warm up?', 430), t('r1', 'risiko injury', 476, 54), icon('ri', 'chart', 330, 110), t('r2', 'tinggi.', 548, 118, 't y'), bar('rb', 688, 330)]),
  f'''    up("#r0", {L('risk', 12.08)});
    up("#r1", {L('risk', 14.06)});
    draw("#ri path", {L('risk', 15.9)}, 0.4);
    tl.fromTo("#r2", {{ opacity: 0, scale: 1.35, transformOrigin: "0% 60%" }}, {{ opacity: 1, scale: 1, duration: 0.32, ease: "expo.out" }}, {L('risk', 16.18)});
    line("#rb", {L('risk', 16.32)});
    out(["#r0", "#r1", "#ri", "#r2", "#rb"], {L('risk', 17.0)});''', A)

# 4) shoe 16.52-29.33 — what people do, then the fix, then the friends
scene(OUT, 'shoe', '', '\n'.join([
    k('s0', 'ramai orang', 430), icon('si', 'shoe', 330, 120), t('s1', 'pakai kasut,', 476, 60), t('s2', 'terus main.', 548, 60, 't y'),
    t('s3', 'tak nak', 470, 60), t('s4', 'warm up.', 540, 96, 't y'), k('s5', 'ini yang kena cegah', 664),
    t('s6', 'warm up', 470, 96), t('s7', 'dulu.', 576, 96, 't y'), bar('s7b', 690, 240),
    k('s8', 'kawan-kawan main', 430), t('s9', '<span class="dot"></span>badminton', 476, 60), t('s10', '<span class="dot"></span>bola', 550, 60)]),
  f'''    up("#s0", {L('shoe', 17.5)});
    draw("#si path", {L('shoe', 19.5)}, 0.5); up("#s1", {L('shoe', 19.62)}); up("#s2", {L('shoe', 20.32)});
    out(["#s0", "#si", "#s1", "#s2"], {L('shoe', 21.0)});
    up("#s3", {L('shoe', 21.56)}); up("#s4", {L('shoe', 21.8)}); up("#s5", {L('shoe', 22.22)});
    out(["#s3", "#s4", "#s5"], {L('shoe', 23.7)});
    up("#s6", {L('shoe', 24.4)}); up("#s7", {L('shoe', 24.94)}); line("#s7b", {L('shoe', 25.2)});
    out(["#s6", "#s7", "#s7b"], {L('shoe', 26.4)});
    up("#s8", {L('shoe', 26.6)}); up("#s9", {L('shoe', 27.62)}); up("#s10", {L('shoe', 28.86)});
    out(["#s8", "#s9", "#s10"], {L('shoe', 29.12)});''', A)

# 5) cost 29.33-40.02 — what an injury costs you
scene(OUT, 'cost', '', '\n'.join([
    k('c0', 'nasihatkan', 430), t('c1', 'kawan anda', 476, 66), t('c2', 'warm up dulu.', 554, 60, 't y'),
    k('c3', 'kalau dah injury', 430), t('c4', '<span class="dot"></span>tanggung sendiri', 476, 48), t('c5', '<span class="dot"></span>kena rawatan', 540, 48), t('c6', '<span class="dot"></span>rest lama', 604, 48)]),
  f'''    up("#c0", {L('cost', 29.30) + 0.05}); up("#c1", {L('cost', 29.96)}); up("#c2", {L('cost', 30.8)});
    out(["#c0", "#c1", "#c2"], {L('cost', 32.6)});
    up("#c3", {L('cost', 32.9)}); up("#c4", {L('cost', 34.16)}); up("#c5", {L('cost', 35.6)}); up("#c6", {L('cost', 37.62)});
    out(["#c3", "#c4", "#c5", "#c6"], {L('cost', 39.8)});''', A)

# 6) wajib 40.02-47.96
scene(OUT, 'wajib', '', '\n'.join([
    k('j0', 'jangan abaikan', 430), t('j1', 'warm up', 476, 80), t('j2', 'wajib.', 560, 120, 't y'), bar('j2b', 702, 300),
    k('j3', 'kalau dah ada injury', 430), t('j4', 'dapatkan', 476, 66), t('j5', 'rawatan.', 550, 66, 't y')]),
  f'''    up("#j0", {L('wajib', 41.94)}); up("#j1", {L('wajib', 43.22)});
    tl.fromTo("#j2", {{ opacity: 0, scale: 1.3, transformOrigin: "0% 60%" }}, {{ opacity: 1, scale: 1, duration: 0.32, ease: "expo.out" }}, {L('wajib', 44.7)});
    line("#j2b", {L('wajib', 45.0)});
    out(["#j0", "#j1", "#j2", "#j2b"], {L('wajib', 45.3)});
    up("#j3", {L('wajib', 45.46)}); up("#j4", {L('wajib', 47.16)}); up("#j5", {L('wajib', 47.42)});
    out(["#j3", "#j4", "#j5"], {L('wajib', 47.86) - 0.02});''', A)

# 7) cta 47.96-55.94
scene(OUT, 'cta', '', '\n'.join([
    k('u0', 'kami di', 430), t('u1', 'Urban Sports', 476, 60), t('u2', '&amp; Rehab Centre', 544, 50),
    k('u3', 'tekan link di bio', 430), t('u4', 'book', 476, 66), t('u5', 'appointment', 548, 66, 't y'),
    t('u6', 'follow', 476, 96, 't y'),
    icon('ui', 'chat', 330, 110), k('u8', 'ada sakit?', 430), t('u9', 'komen', 476, 66), t('u10', 'di bawah.', 548, 66, 't y')]),
  f'''    up("#u0", 0.0); up("#u1", {L('cta', 48.28)}); up("#u2", {L('cta', 48.78)});
    out(["#u0", "#u1", "#u2"], {L('cta', 50.2)});
    up("#u3", {L('cta', 50.54)}); up("#u4", {L('cta', 51.34)}); up("#u5", {L('cta', 51.6)});
    out(["#u3", "#u4", "#u5"], {L('cta', 52.24)});
    up("#u6", {L('cta', 52.42)});
    out(["#u6"], {L('cta', 53.3)});
    draw("#ui path", {L('cta', 53.4)}, 0.45); up("#u8", {L('cta', 53.46)}); up("#u9", {L('cta', 54.52)}); up("#u10", {L('cta', 54.7)});
    out(["#ui", "#u8", "#u9", "#u10"], {L('cta', 55.7)});''', A)

# captions: whisper words with the misheard / unclear bits fixed; unclear place words are left uncaptioned
D = json.load(open('/home/user/urban-rehab/.work/v10/raw16.json'))
W = [{'text': w['word'].strip(), 'start': w['start'], 'end': w['end']} for s in D['segments'] for w in s['words']]
def fix(seq_from, seq_to, at=None):
    global W
    for i in range(len(W)):
        if [x['text'] for x in W[i:i+len(seq_from)]] == seq_from and (at is None or abs(W[i]['start'] - at) < 1):
            span = W[i:i+len(seq_from)]; s0, e0 = span[0]['start'], span[-1]['end']
            new = [{'text': tt, 'start': (span[j]['start'] if j < len(span) else span[-1]['start']), 'end': 0} for j, tt in enumerate(seq_to)]
            for j, n in enumerate(new): n['end'] = new[j+1]['start'] if j + 1 < len(new) else e0
            W = W[:i] + new + W[i+len(seq_from):]; return
    raise SystemExit(f'not found {seq_from}')
fix(['sangat', '-sangat', 'penting'], ['sangat', 'penting'])
fix(['bagi', 'punya', 'muscle'], ['bagi', 'kita', 'muscle'])
fix(['kalau', 'tu', 'tak'], ['kalau', 'kita', 'tak'])
fix(['bersukan', '-bersukan,', 'masalah', 'kita', 'tak', 'ready.'], ['bersukan,', 'masa', 'tu', 'kita', 'tak', 'ready.'])
fix(['Dia', 'orang'], ['Diorang'])
fix(['kawan', '-kawan'], ['kawan-kawan'])
fix(['mereka'], ['diorang'])
fix(['tengah', '-tengah', 'benda'], ['tengah', 'tengok', 'benda'])
fix(['Kalau', 'ada', 'hadiah', 'injury,'], ['Kalau', 'dah', 'ada', 'injury,'])
fix(['bukti', 'payment'], ['book', 'appointment'])
fix(['sebuah', 'sakit,'], ['sebarang', 'sakit,'])
for drop in (['gerai', '-gerai', 'tempat'], ['Tarih', 'Taman', 'Manuastin.']):
    i = next(i for i in range(len(W)) if [x['text'] for x in W[i:i+len(drop)]] == drop); W = W[:i] + W[i+len(drop):]
for w in W:
    if w['text'] == 'dekat' and 46 < w['start'] < 46.7: w['text'] = 'datang'; 
W = [w for w in W if not (w['text'] == 'dekat' and 49.0 < w['start'] < 49.5)]
W = [w for w in W if not (w['text'] == 'datang' and 46.5 < w['start'] < 46.7)]
for w in W:
    if w['text'] == 'Centre,' and w['start'] > 48: w['text'] = 'Centre.'
emph = {'warm', 'up', 'penting', 'muscle', 'mobility', 'ready', 'injury', 'tinggi', 'kasut', 'badminton', 'bola', 'nasihatkan', 'tanggung',
        'rawatan', 'rest', 'wajib', 'abaikan', 'Urban', 'Sports', 'bio', 'book', 'appointment', 'follow', 'komen'}
print('caption groups', captions(OUT, W, E, emph, A))
print(' '.join(w['text'] for w in W))

# sound: pops on titles, ticks on icons/kickers/underlines, one impact on "tinggi", swells into sections, chime on the CTA
sfx = [('h1', 'pop', 0.0, 0.7, 0.34)]
for n, at in enumerate([5.34, 7.76, 10.2]): sfx += [(f'w{n}i', 'tick', at, 0.2, 0.4), (f'w{n}t', 'pop', at - 0.02, 0.7, 0.24)]
sfx += [('wk', 'tick', 4.5, 0.2, 0.32), ('r0', 'tick', 12.08, 0.2, 0.34), ('r1', 'pop', 13.96, 0.7, 0.26), ('imp', 'impact', 16.18 - 1.48, 2.59, 0.36), ('rb', 'tick', 16.32, 0.2, 0.36),
        ('sw1', 'swell', 2.32 - 0.6, 1.3, 0.2), ('sw2', 'swell', 16.9, 1.3, 0.2), ('sw3', 'swell', 40.02 - 0.6, 1.3, 0.2), ('sw4', 'swell', 47.96 - 0.6, 1.3, 0.2),
        ('s0', 'tick', 17.5, 0.2, 0.3), ('si', 'pop', 19.5, 0.7, 0.28), ('s4', 'pop', 21.7, 0.7, 0.28), ('s7', 'pop', 24.84, 0.7, 0.3), ('s7b', 'tick', 25.2, 0.2, 0.38),
        ('s9', 'pop', 27.52, 0.7, 0.28), ('s10', 'pop', 28.76, 0.7, 0.28),
        ('c1', 'pop', 29.86, 0.7, 0.26), ('c3', 'tick', 32.9, 0.2, 0.32), ('c4', 'tick', 34.16, 0.2, 0.34), ('c5', 'tick', 35.6, 0.2, 0.34), ('c6', 'tick', 37.62, 0.2, 0.34),
        ('j0', 'tick', 41.94, 0.2, 0.32), ('j2', 'pop', 44.6, 0.7, 0.36), ('j2b', 'tick', 45.0, 0.2, 0.38), ('j5', 'pop', 47.3, 0.7, 0.26),
        ('u1', 'pop', 48.18, 0.7, 0.28), ('u3', 'chime', 50.44, 2.46, 0.3), ('u6', 'pop', 52.32, 0.7, 0.3), ('ui', 'tick', 53.4, 0.2, 0.34), ('u9', 'pop', 54.42, 0.7, 0.26),
        ('end', 'whoosh-short', E + 0.05, 0.57, 0.4), ('wa', 'pop', E + 1.36, 0.7, 0.42)]
cuts = json.load(open('/home/user/urban-rehab/.work/v10/cut.json'))['cuts']
takes = [(c, 0, 0) for c in cuts]
print('END', make_index(P, E, BEATS, takes, sfx, wide=1.12, close=1.2, push=0.03, origin=(0, 0)))
