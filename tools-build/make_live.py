#!/usr/bin/env python3
"""Rakit folder deploy website-live/ dari Konsep B+ (Precision Glass).

- index.html  : konsep-b-glass.html + Cara kerja, FAQ, form konsultasi WhatsApp,
                meta & Cloudflare Web Analytics seperti situs live.
- halaman dalam: versi website-v3 + glass.css (penyelarasan gaya B+).
"""
import re, shutil, pathlib

ROOT = pathlib.Path('/home/claude/gamahadewa')
SRC = ROOT / 'website-futur'
V3 = ROOT / 'website-v3'
OUT = ROOT / 'website-live'
BEACON = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
          "data-cf-beacon='{\"token\": \"35ea8fe46e4a43d6926891c60a0d856b\"}'></script><!-- End Cloudflare Web Analytics -->")
WA = 'https://wa.me/6285117806969'

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()

# ---------- aset ----------
for d in ['assets', 'foto', 'icons']:
    shutil.copytree(SRC / d, OUT / d)
for f in ['voss-logo-navy.png', 'voss-logo-silver.png', 'voss-logo.png', 'contoh-dashboard.jpg']:
    shutil.copy2(SRC / f, OUT / f)
for f in ['voss-mark.png', 'robots.txt', 'site.css', 'v3.css']:
    shutil.copy2(V3 / f, OUT / f)
shutil.copy2(pathlib.Path(__file__).with_name('glass.css'), OUT / 'glass.css')
# halaman dalam memakai foto dari website-v3/foto
for p in (V3 / 'foto').iterdir():
    if not (OUT / 'foto' / p.name).exists():
        shutil.copy2(p, OUT / 'foto' / p.name)
# gambar lama yang dirujuk halaman live
if (ROOT / 'website' / 'contoh-dashboard.jpg').exists() and not (OUT / 'contoh-dashboard-ringkas.jpg').exists():
    shutil.copy2(SRC / 'contoh-dashboard.jpg', OUT / 'contoh-dashboard-ringkas.jpg')

# ---------- beranda ----------
h = (SRC / 'konsep-b-glass.html').read_text(encoding='utf8')

def sub1(pat, rep, s, flags=0):
    n = re.subn(pat, rep, s, count=1, flags=flags)
    assert n[1] == 1, f'pola tidak ketemu: {pat[:60]}'
    return n[0]

h = sub1(r'<!-- KONSEP B\+.*?-->', '<!-- VOSS Global Propertindo · beranda (desain B+ Precision Glass) -->', h, re.S)
h = sub1(r'<title>.*?</title>', '<title>VOSS Global Propertindo · Pengelolaan Penginapan</title>', h)
h = sub1(r'<meta name="description" content="[^"]*">',
         '<meta name="description" content="VOSS mendampingi pemilik penginapan, dari pencatatan tamu dan SOP hingga pengelolaan operasional penuh. 19 properti di lima wilayah.">', h)
h = sub1(r'<meta property="og:title"[^>]*>',
         '<meta property="og:title" content="VOSS Global Propertindo · Pengelolaan Penginapan"><meta property="og:description" content="Penginapan Anda, dikelola dengan presisi."><meta property="og:type" content="website"><meta property="og:url" content="https://vossglobal.id/">', h)
h = h.replace('<link rel="icon" href="voss-logo.png">', '<link rel="icon" href="/voss-logo.png"><link rel="canonical" href="https://vossglobal.id/">')
h = h.replace('href="https://vossglobal.id/', 'href="/')

# menu HP: tambah Cara kerja & FAQ
h = sub1(r'(<nav class="sheet gl" id="sheet"[^>]*>\s*<a href="#solusi">Solusi</a>\s*<a href="#voss-stay">VOSS Stay</a>)',
         r'\1\n    <a href="#cara-kerja">Cara kerja</a>', h)
h = sub1(r'(<a href="#portofolio">Portofolio</a>\s*<a href="https://stay.vossglobal.id">Masuk ke VOSS Stay</a>)',
         '<a href="#portofolio">Portofolio</a>\n    <a href="#faq">FAQ</a>\n    <a href="https://stay.vossglobal.id">Masuk ke VOSS Stay</a>', h)

# tombol demo mencentang topik VOSS Stay di form
h = h.replace('<a class="btn btn--glass" href="#kontak"><span>Minta demo gratis</span></a>',
              '<a class="btn btn--glass" href="#kontak" data-topik="VOSS Stay"><span>Minta demo gratis</span></a>')

STEPS = [
    ('Perkenalan &amp; survei', 'Kami mempelajari kondisi properti, pasar sekitar, dan harapan Anda sebagai owner.', 'Minggu 1'),
    ('Kesepakatan terbuka', 'Ruang lingkup, skema kerja sama, dan rekening bersama disepakati secara transparan.', 'Minggu 2'),
    ('Persiapan ±30 hari', 'Staf direkrut dan dilatih, SOP diterapkan, VOSS Stay dipasang, listing OTA ditata ulang.', '±30 hari'),
    ('Berjalan &amp; dilaporkan', 'Operasional berjalan, Anda memantau dari HP dan menerima laporan setiap bulan.', 'Tiap bulan'),
]
steps = '\n'.join(
    f'        <li class="step gl"><span class="step__n mono">0{i}</span><span class="step__when mono">{w}</span><h3>{t}</h3><p>{d}</p></li>'
    for i, (t, d, w) in enumerate(STEPS, 1))
CARA = f'''
  <!-- CARA KERJA -->
  <section class="how" id="cara-kerja" aria-labelledby="how-h">
    <div class="wrap">
      <div class="how__head">
        <p class="label"><b>●</b> Cara kerja</p>
        <h2 id="how-h">Melangkah bersama, dari perkenalan hingga <em class="s">laporan bulanan</em></h2>
      </div>
      <ol class="steps">
{steps}
      </ol>
      <div class="how__foot"><a class="btn btn--glass" href="#kontak"><span>Mulai dengan survei</span> <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 8h11M9 4l4 4-4 4"/></svg></a><span class="mono">Survei awal tanpa biaya komitmen</span></div>
    </div>
  </section>
'''
# klaim "tanpa biaya komitmen" tidak ada di situs live: jangan mengarang
CARA = CARA.replace('<span class="mono">Survei awal tanpa biaya komitmen</span>', '<span class="how__note">Skema dan durasi kerja sama dibicarakan bersama setelah survei.</span>')

FAQS = [
    ('Apakah ada minimal jumlah kamar?', 'Tidak ada batasan baku. Kami melayani penginapan kecil hingga besar, dan merekomendasikan layanan yang paling sesuai dengan skala properti Anda.'),
    ('Apa beda Management Agreement, Sewa, dan Channel Manager?', 'Pada Management Agreement, Anda tetap pemilik usaha dan tim VOSS menjalankan operasional harian. Pada Sewa Properti, VOSS menyewa dan menjalankan penginapan, Anda menerima nilai sewa yang pasti. Pada Channel Manager, Anda tetap mengelola sendiri dan VOSS menata penjualan online di OTA.'),
    ('Bisakah memakai VOSS Stay tanpa kemitraan?', 'Bisa. VOSS Stay dapat dipakai oleh owner penginapan mana pun, dengan atau tanpa kemitraan pengelolaan. Hubungi kami untuk demo gratis.'),
    ('Wilayah mana saja yang dilayani?', 'Saat ini Samarinda, Balikpapan, Jakarta &amp; Bogor, Tarakan, dan Tana Tidung. Untuk kota lain, ceritakan properti Anda dan kami bicarakan kemungkinannya.'),
]
faqs = '\n'.join(
    f'        <details class="qa gl"{" open" if i == 0 else ""}><summary>{q}<i aria-hidden="true"></i></summary><p>{a}</p></details>'
    for i, (q, a) in enumerate(FAQS))
FAQ = f'''
  <!-- FAQ -->
  <section class="faq" id="faq" aria-labelledby="faq-h">
    <div class="wrap">
      <div class="faq__head">
        <p class="label"><b>●</b> Pertanyaan umum</p>
        <h2 id="faq-h">Hal yang sering ditanyakan <em class="s">owner</em></h2>
        <p class="sub">Belum menemukan jawabannya? <a class="link" href="#kontak">Hubungi tim kami</a>.</p>
      </div>
      <div class="qas">
{faqs}
      </div>
    </div>
  </section>
'''
h = sub1(r'(\s*<!-- TRACK RECORD -->)', CARA + r'\1', h)
h = sub1(r'(\s*<!-- CLOSE -->)', FAQ + r'\1', h)

TOPIK = ['Management Agreement (MA / SOB)', 'Sewa properti (leasing)', 'Channel Manager', 'VOSS Stay',
         'Rekrutmen &amp; pelatihan staf', 'Template &amp; SOP', 'Belum yakin, ingin diskusi dulu']
chips = ''.join(f'<label class="chip"><input type="checkbox" name="topik" value="{t}"><span>{t}</span></label>' for t in TOPIK)
CARD = f'''<div class="card-contact gl">
        <form class="kform" id="f_konsul" novalidate>
          <div class="row">
            <label class="f">Nama<input type="text" name="nama" placeholder="Nama lengkap" autocomplete="name" required></label>
            <label class="f">Nomor WhatsApp<input type="tel" name="wa" placeholder="08xx" autocomplete="tel" inputmode="tel" required></label>
          </div>
          <div class="row">
            <label class="f">Kota properti<input type="text" name="kota" placeholder="Contoh: Samarinda" autocomplete="address-level2"></label>
            <label class="f">Jumlah kamar<input type="number" name="kamar" min="1" inputmode="numeric" placeholder="Contoh: 18"></label>
          </div>
          <fieldset>
            <legend>Yang ingin dibicarakan <span>(boleh pilih lebih dari satu)</span></legend>
            <div class="chips">{chips}</div>
          </fieldset>
          <p class="err" id="k_err" role="alert"></p>
          <button type="submit" class="btn btn--glass"><img class="wa-ic" src="icons/whatsapp.svg" alt="" width="20" height="20"><span>Kirim &amp; jadwalkan konsultasi</span></button>
          <p class="small">Pesan Anda dibuka di WhatsApp resmi VOSS. Atau <a class="link" href="{WA}?text=Halo%20VOSS%2C%20saya%20ingin%20konsultasi%20tentang%20penginapan%20saya.">chat langsung</a> · <a class="link" href="mailto:info@vossglobal.id">kirim email</a>.</p>
        </form>
        <dl><dt>WhatsApp</dt><dd>0851-1780-6969</dd><dt>Email</dt><dd>info@vossglobal.id</dd><dt>Kantor</dt><dd>Panin Tower Lt. 8, Grand Sudirman, Jl. Jenderal Sudirman No. 7, Balikpapan 76113</dd></dl>
        <p class="pay">Pembayaran resmi hanya ke rekening atas nama PT VOSS Global Propertindo.</p>
      </div>'''
h = sub1(r'<div class="card-contact gl">.*?</p>\s*</div>', CARD, h, re.S)
h = sub1(r'Ceritakan kota dan jumlah kamar Anda\. Tim VOSS membalas',
         'Ceritakan kota dan jumlah kamar Anda. Tim VOSS menghubungi Anda', h)

h = h.replace('<span>Konsep B+ · Precision Glass</span>', '<span>Pembayaran resmi hanya ke rekening atas nama PT VOSS Global Propertindo.</span>')

CSS = '''
/* ===== cara kerja ===== */
.how__head h2 { max-width: 18ch; }
.steps { list-style: none; display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-top: 48px; counter-reset: s; position: relative; }
.steps::before { content: ""; position: absolute; left: 24px; right: 24px; top: 44px; height: 1px; background: linear-gradient(90deg, transparent, rgba(184,145,47,.7) 12%, rgba(184,145,47,.7) 88%, transparent); z-index: -1; }
.step { border-radius: 22px; padding: 22px 22px 26px; display: grid; align-content: start; gap: 10px; min-height: 250px; transition: transform .25s; }
.step:hover { transform: translateY(-2px); }
.step__n { display: inline-grid; place-items: center; width: 44px; height: 44px; border-radius: 13px; background: linear-gradient(180deg, rgba(16,34,66,.93), rgba(2,10,25,.96)); color: #EFE3C4; font-weight: 600; font-size: 15px; box-shadow: inset 0 1px 0 rgba(255,255,255,.25), 0 10px 20px -10px rgba(2,13,31,.6); }
.step__when { font-size: 12px; letter-spacing: .08em; text-transform: uppercase; color: var(--accent); margin-top: 8px; }
.step h3 { font-size: 23px; letter-spacing: -.025em; line-height: 1.15; }
.step p { color: var(--muted); font-size: 15.5px; line-height: 1.55; }
.how__foot { margin-top: 36px; display: flex; flex-wrap: wrap; align-items: center; gap: 14px 22px; }
.how__note { color: var(--muted); font-size: 15px; }

/* ===== faq ===== */
.faq .wrap { display: grid; grid-template-columns: .8fr 1.2fr; gap: 56px; align-items: start; }
.faq__head { position: sticky; top: calc(var(--nav) + 32px); }
.faq__head h2 { max-width: 12ch; }
.qas { display: grid; gap: 12px; }
.qa { border-radius: 20px; }
.qa summary { list-style: none; cursor: pointer; display: flex; align-items: center; justify-content: space-between; gap: 18px; padding: 22px 24px; font: 500 19px/1.3 var(--font-display); letter-spacing: -.015em; min-height: 64px; }
.qa summary::-webkit-details-marker { display: none; }
.qa summary i { flex: none; position: relative; width: 30px; height: 30px; border-radius: 10px; background: rgba(11,26,51,.06); transition: background .2s, transform .3s; }
.qa summary i::before, .qa summary i::after { content: ""; position: absolute; left: 50%; top: 50%; width: 12px; height: 1.6px; background: var(--ink); border-radius: 2px; transform: translate(-50%, -50%); transition: transform .3s; }
.qa summary i::after { transform: translate(-50%, -50%) rotate(90deg); }
.qa[open] summary i { background: var(--navy); }
.qa[open] summary i::before, .qa[open] summary i::after { background: #EFE3C4; }
.qa[open] summary i::after { transform: translate(-50%, -50%) rotate(0deg); }
.qa summary:hover i { background: rgba(11,26,51,.12); }
.qa p { padding: 0 24px 22px; color: var(--muted); font-size: 16px; max-width: 60ch; }

/* ===== form konsultasi ===== */
.kform { display: grid; gap: 14px; }
.kform .row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.kform .f { display: grid; gap: 6px; font: 600 12px/1.2 var(--mono); letter-spacing: .06em; text-transform: uppercase; color: var(--muted); }
.kform input[type=text], .kform input[type=tel], .kform input[type=number] { font: 400 16px/1.2 var(--font-text); color: var(--ink); text-transform: none; letter-spacing: 0; min-height: 48px; padding: 0 14px; border-radius: 12px; border: 1px solid rgba(11,26,51,.14); background: rgba(255,255,255,.62); transition: border-color .2s, box-shadow .2s, background .2s; width: 100%; }
.kform input:focus { outline: none; border-color: var(--blue); background: #fff; box-shadow: 0 0 0 4px rgba(43,76,130,.14); }
.kform input::placeholder { color: #8C96A6; }
.kform fieldset { border: 0; display: grid; gap: 10px; }
.kform legend { font: 600 12px/1.2 var(--mono); letter-spacing: .06em; text-transform: uppercase; color: var(--muted); margin-bottom: 10px; }
.kform legend span { text-transform: none; letter-spacing: 0; font-weight: 400; }
.chips { display: flex; flex-wrap: wrap; gap: 8px; }
.chip { position: relative; cursor: pointer; }
.chip input { position: absolute; opacity: 0; inset: 0; cursor: pointer; }
.chip span { display: inline-flex; align-items: center; min-height: 38px; padding: 0 14px; border-radius: 999px; border: 1px solid rgba(11,26,51,.14); background: rgba(255,255,255,.55); font-size: 14px; transition: background .2s, color .2s, border-color .2s, transform .15s; }
.chip:hover span { border-color: rgba(11,26,51,.35); }
.chip input:checked + span { background: var(--navy); color: #fff; border-color: var(--navy); }
.chip input:focus-visible + span { outline: 2px solid var(--gold); outline-offset: 2px; }
.chip:active span { transform: scale(.97); }
.kform .btn { width: 100%; }
.kform .err { display: none; color: #A3341F; font-size: 14px; font-weight: 500; }
.kform .err.show { display: block; }
.kform .small { font-size: 13.5px; color: var(--muted); }
.close .wrap { align-items: start; }
.close .wrap > div:first-child { position: sticky; top: calc(var(--nav) + 32px); }

@media (max-width: 1080px) {
  .steps { grid-template-columns: 1fr 1fr; } .steps::before { display: none; }
  .faq .wrap { grid-template-columns: 1fr; gap: 32px; } .faq__head, .close .wrap > div:first-child { position: static; }
}
@media (max-width: 600px) {
  .steps { grid-template-columns: 1fr; } .step { min-height: 0; }
  .kform .row { grid-template-columns: 1fr; }
  .qa summary { font-size: 17px; padding: 18px; } .qa p { padding: 0 18px 18px; }
}
'''
h = sub1(r'(</style>\s*<link rel="modulepreload")', CSS + r'\1', h)

JS = f'''
<script>
  // tombol "Minta demo" mencentang topik VOSS Stay
  document.querySelectorAll('[data-topik]').forEach((a) => a.addEventListener('click', () => {{
    const box = document.querySelector('#f_konsul input[name=topik][value="' + a.dataset.topik + '"]');
    if (box) box.checked = true;
  }}));
  // form konsultasi dibuka di WhatsApp resmi VOSS
  (() => {{
    const f = document.getElementById('f_konsul'), er = document.getElementById('k_err');
    if (!f) return;
    const v = (n) => String(f.elements[n].value || '').trim();
    const fail = (msg, field) => {{ er.textContent = msg; er.classList.add('show'); if (field) f.elements[field].focus(); }};
    f.addEventListener('submit', (e) => {{
      e.preventDefault(); er.classList.remove('show');
      if (!v('nama')) return fail('Isi nama Anda.', 'nama');
      if (v('wa').replace(/\\D/g, '').length < 9) return fail('Nomor WhatsApp belum benar.', 'wa');
      const topik = [...f.querySelectorAll('input[name=topik]:checked')].map((c) => c.value);
      const t = 'Halo VOSS, saya ' + v('nama') + ' (' + v('wa') + ') ingin konsultasi tentang ' + (topik.length ? topik.join(', ') : 'penginapan saya') + '.'
        + (v('kota') ? ' Lokasi properti: ' + v('kota') + '.' : '') + (v('kamar') ? ' Jumlah kamar: ' + v('kamar') + '.' : '')
        + ' Mohon dijadwalkan waktu diskusinya.';
      window.open('{WA}?text=' + encodeURIComponent(t), '_blank', 'noopener');
    }});
  }})();
</script>
{BEACON}
</body>'''
assert h.count('</body>') == 1
h = h.replace('\n</body>', JS, 1)
(OUT / 'index.html').write_text(h, encoding='utf8')

# ---------- halaman dalam ----------
INNER = ['layanan', 'voss-stay', 'management-agreement', 'sewa-properti', 'channel-manager', 'pesan',
         'kebijakan-privasi', 'syarat-ketentuan']
FONT_OLD = re.compile(r'<link rel="stylesheet" href="https://fonts.googleapis.com/css2\?family=Cormorant[^"]*">')
FONT_NEW = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300..700&amp;'
            'family=Plus+Jakarta+Sans:wght@400;500;600;700&amp;family=Cormorant+Garamond:ital,wght@0,500;1,500&amp;display=swap">')
for name in INNER:
    p = (V3 / f'{name}.html').read_text(encoding='utf8')
    p = FONT_OLD.sub(FONT_NEW, p, count=1)
    p = p.replace('<link rel="stylesheet" href="/v3.css?v=1">', '<link rel="stylesheet" href="/v3.css?v=1">\n<link rel="stylesheet" href="/glass.css?v=1">')
    p = re.sub(r'<meta name="theme-color" content="[^"]*">', '<meta name="theme-color" content="#EAEFF6">', p)
    p = p.replace('<body>', '<body>\n<div class="aura" aria-hidden="true"><i class="a1"></i><i class="a2"></i><i class="a3"></i></div>', 1)
    assert 'glass.css' in p, name
    (OUT / f'{name}.html').write_text(p, encoding='utf8')
print('ok', sorted(x.name for x in OUT.iterdir()))
