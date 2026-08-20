#!/usr/bin/env python3
"""
100 Soal Besaran dan Satuan — Berdasarkan TP & KKTP
SMAN 1 SINGKEP SELATAN — Sofian Charistia, S.Pd
Distribusi: TP1 (30 soal), TP2 (40 soal), TP3 (30 soal)
Tiap TP terdiri dari 4 level SOLO
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import cm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
    TableStyle, PageBreak)
from pathlib import Path

DARK = HexColor('#12324A'); MID = HexColor('#2D5B7A'); TEAL = HexColor('#4C86B8')
LIGHT = HexColor('#EAF3F8'); GRAY = HexColor('#666666')
GREEN = HexColor('#E4F5E9'); YELLOW = HexColor('#FFF4CC'); PURPLE = HexColor('#EDE7F6')
OUT = Path('/home/ubuntu/materi_fisika/kelas_x/100_Soal_Besaran_Satuan.pdf')

def get_st():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t', ss['Title'], fontName='Helvetica-Bold', fontSize=16, textColor=DARK, alignment=1, spaceAfter=0.3*cm),
        'subtitle': ParagraphStyle('st', ss['Normal'], fontName='Helvetica-Bold', fontSize=11, textColor=MID, alignment=1, spaceAfter=0.6*cm),
        'h1': ParagraphStyle('h1', ss['Heading1'], fontName='Helvetica-Bold', fontSize=13, textColor=DARK, spaceBefore=0.6*cm, spaceAfter=0.3*cm),
        'h2': ParagraphStyle('h2', ss['Heading2'], fontName='Helvetica-Bold', fontSize=11, textColor=TEAL, spaceBefore=0.4*cm, spaceAfter=0.2*cm),
        'body': ParagraphStyle('b', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=HexColor('#243238'), spaceAfter=0.15*cm),
        'soal': ParagraphStyle('soal', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=HexColor('#243238'), spaceAfter=0.3*cm, leftIndent=0.5*cm),
        'level': ParagraphStyle('lev', ss['Normal'], fontName='Helvetica-Bold', fontSize=9, leading=12, textColor=white, alignment=0),
        'kktp_tag': ParagraphStyle('kt', ss['Normal'], fontName='Helvetica-Oblique', fontSize=8, leading=10, textColor=GRAY, spaceAfter=0.1*cm),
    }
ST = get_st()

def p(text, style_name='body', **kwargs):
    style = ParagraphStyle(name=style_name, parent=ST[style_name])
    for k, v in kwargs.items(): setattr(style, k, v)
    return Paragraph(text, style)

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(MID); canvas.setLineWidth(0.4)
    canvas.line(doc.leftMargin, doc.bottomMargin+0.6*cm, doc.width+doc.leftMargin, doc.bottomMargin+0.6*cm)
    canvas.setFont('Helvetica', 7.5); canvas.setFillColor(GRAY)
    canvas.drawString(doc.leftMargin, doc.bottomMargin+0.15*cm, 'SMAN 1 SINGKEP SELATAN — 100 Soal Besaran & Satuan')
    canvas.drawRightString(doc.width+doc.leftMargin, doc.bottomMargin+0.15*cm, f'Halaman {doc.page}')
    canvas.restoreState()

def level_label(text, bg_color):
    t = Table([[p(text, 'level')]], colWidths=[180])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg_color),('PADDING',(0,0),(-1,-1),3),('ROUNDEDCORNERS',(0,0),(-1,-1),[3,3,3,3])]))
    return t

def build():
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=1.5*cm, rightMargin=1.5*cm, topMargin=2*cm, bottomMargin=2*cm)
    story = []

    # Cover
    story.append(p('<b>100 SOAL LATIHAN</b>', 'title'))
    story.append(p('<b>BESARAN DAN SATUAN</b>', 'title', fontSize=22))
    story.append(p('Fisika Kelas X — SMAN 1 SINGKEP SELATAN', 'subtitle'))
    story.append(Spacer(1, 3*cm))
    story.append(p('Disusun Oleh:', 'body', alignment=1))
    story.append(p('<b>SOFIAN CHARISTIA, S.Pd</b>', 'body', alignment=1, fontSize=12))
    story.append(Spacer(1, 2*cm))
    story.append(p('Kepala Sekolah: <b>Sugeng Pujiarto, S.Sos</b>', 'body', alignment=1))
    story.append(Spacer(1, 1*cm))

    # Distribusi
    dist = [
        [p('<b>TP</b>','level'), p('<b>KKTP</b>','level'), p('<b>Jumlah</b>','level'), p('<b>No. Soal</b>','level')],
        [p('TP1','body'), p('1.1, 1.2','body'), p('30','body'), p('1 – 30','body')],
        [p('TP2','body'), p('2.1, 2.2, 2.3, 2.4','body'), p('40','body'), p('31 – 70','body')],
        [p('TP3','body'), p('3.1, 3.2, 3.3','body'), p('30','body'), p('71 – 100','body')],
    ]
    td = Table(dist, colWidths=[80, 130, 60, 80])
    td.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),DARK),('GRID',(0,0),(-1,-1),0.5,MID),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('PADDING',(0,0),(-1,-1),4)]))
    story.append(td)
    story.append(PageBreak())

    n = [0]  # mutable counter
    def soal(text, kktp_tag=''):
        n[0] += 1
        story.append(p(f'<b>{n[0]}.</b>  {text}', 'soal'))
        if kktp_tag:
            story.append(p(f'[{kktp_tag}]', 'kktp_tag'))

    # ═══════════════ TP1: 30 SOAL ═══════════════
    story.append(p('<b>TP1 (Mengidentifikasi): BESARAN POKOK & TURUNAN</b>', 'h1'))

    # Unistruktural (1-8) → KKTP 1.1
    story.append(level_label('Unistruktural (Mulai Berkembang)', TEAL))
    story.append(Spacer(1, 0.15*cm))
    soal('Sebutkan 7 besaran pokok dalam Sistem Internasional (SI)!', 'KKTP 1.1')
    soal('Apa satuan SI untuk besaran panjang?', 'KKTP 1.1')
    soal('Tuliskan simbol dimensi untuk massa!', 'KKTP 1.1')
    soal('Apa satuan SI untuk suhu termodinamika?', 'KKTP 1.1')
    soal('Tuliskan simbol besaran untuk kuat arus listrik!', 'KKTP 1.1')
    soal('Apa satuan SI untuk jumlah zat?', 'KKTP 1.1')
    soal('Sebutkan nama besaran pokok yang satuannya "kandela"!', 'KKTP 1.1')
    soal('Apa simbol dimensi untuk waktu?', 'KKTP 1.1')

    # Multistruktural (9-16) → KKTP 1.2
    story.append(Spacer(1, 0.3*cm))
    story.append(level_label('Multistruktural (Layak)', MID))
    story.append(Spacer(1, 0.15*cm))
    soal('Sebutkan 5 contoh besaran turunan beserta satuan SI-nya!', 'KKTP 1.2')
    soal('Apa satuan SI dan dimensi dari kecepatan?', 'KKTP 1.2')
    soal('Apa satuan SI dan dimensi dari percepatan?', 'KKTP 1.2')
    soal('Apakah volume termasuk besaran pokok atau turunan? Jelaskan alasanmu!', 'KKTP 1.2')
    soal('Sebutkan perbedaan antara besaran pokok dan besaran turunan!', 'KKTP 1.2')
    soal('Apa satuan SI untuk gaya? Dari besaran pokok apa saja gaya diturunkan?', 'KKTP 1.2')
    soal('Tuliskan dimensi dari besaran energi!', 'KKTP 1.2')
    soal('Tuliskan dimensi dan satuan SI untuk besaran tekanan!', 'KKTP 1.2')

    # Relasional (17-24) → KKTP 1.1 & 1.2
    story.append(Spacer(1, 0.3*cm))
    story.append(level_label('Relasional (Cakap)', HexColor('#C49B00')))
    story.append(Spacer(1, 0.15*cm))
    soal('Gaya didefinisikan sebagai massa × percepatan. Turunkan satuan SI dan dimensi gaya dari definisi tersebut!', 'KKTP 1.2')
    soal('Jika luas memiliki satuan m² dan panjang satuan m, tentukan dimensi luas!', 'KKTP 1.2')
    soal('Usaha didefinisikan sebagai gaya × perpindahan. Tentukan dimensi usaha!', 'KKTP 1.2')
    soal('Daya didefinisikan sebagai usaha dibagi waktu. Tentukan dimensi dan satuan SI daya!', 'KKTP 1.2')
    soal('Massa jenis didefinisikan sebagai massa per volume. Tentukan dimensi dan satuan SI massa jenis!', 'KKTP 1.2')
    soal('Momentum didefinisikan sebagai massa × kecepatan. Tentukan dimensi dan satuan SI momentum!', 'KKTP 1.2')
    soal('Impuls didefinisikan sebagai gaya × waktu. Tentukan dimensi impuls dan bandingkan dengan dimensi momentum. Apa kesimpulanmu?', 'KKTP 1.2')
    soal('Jelaskan mengapa "berat" bukan besaran pokok, sedangkan "massa" adalah besaran pokok!', 'KKTP 1.1')

    # Extended Abstract (25-30) → KKTP 1.1 & 1.2
    story.append(Spacer(1, 0.3*cm))
    story.append(level_label('Extended Abstract (Mahir)', HexColor('#7B1FA2')))
    story.append(Spacer(1, 0.15*cm))
    soal('Seorang ilmuwan menemukan besaran baru X yang memiliki dimensi [M][L]²[T]⁻³. Tentukan satuan SI besaran X dan berikan satu contoh besaran fisika yang memiliki dimensi tersebut!', 'KKTP 1.2')
    soal('Suatu besaran Y memiliki satuan kg·m²·s⁻². Tentukan dimensi besaran Y dan sebutkan nama besaran fisika yang mungkin memiliki satuan tersebut!', 'KKTP 1.2')
    soal('Apakah mungkin dua besaran yang berbeda memiliki dimensi yang sama? Jika ya, berikan contoh dua besaran tersebut!', 'KKTP 1.2')
    soal('Mengapa standar internasional (SI) sangat penting dalam sains dan teknologi? Berikan contoh kasus nyata akibat kesalahan penggunaan satuan!', 'KKTP 1.1')
    soal('Jika di masa depan ditemukan besaran pokok baru (ke-8), apa dampaknya terhadap sistem besaran turunan yang sudah ada? Analisis secara logis!', 'KKTP 1.1')
    soal('Sebuah besaran memiliki dimensi yang sama dengan dimensi frekuensi (Hz). Tentukan dimensinya dan sebutkan besaran lain yang memiliki dimensi sama!', 'KKTP 1.2')
    story.append(PageBreak())

    # ═══════════════ TP2: 40 SOAL ═══════════════
    story.append(p('<b>TP2 (Menjelaskan): ANGKA PENTING, NOTASI ILMIAH, PREFIKS, DIMENSI</b>', 'h1'))

    # Unistruktural (31-40) → KKTP 2.1, 2.2
    story.append(level_label('Unistruktural (Mulai Berkembang)', TEAL))
    story.append(Spacer(1, 0.15*cm))
    soal('Berapa angka penting pada bilangan 0,0050?', 'KKTP 2.1')
    soal('Berapa angka penting pada bilangan 12,30?', 'KKTP 2.1')
    soal('Berapa angka penting pada bilangan 1001?', 'KKTP 2.1')
    soal('Berapa angka penting pada bilangan 0,0025?', 'KKTP 2.1')
    soal('Berapa angka penting pada bilangan 2,500?', 'KKTP 2.1')
    soal('Tuliskan 150.000.000 km dalam notasi ilmiah!', 'KKTP 2.2')
    soal('Tuliskan 0,00000034 m dalam notasi ilmiah!', 'KKTP 2.2')
    soal('Ubah 5 km menjadi meter!', 'KKTP 2.3')
    soal('Apa arti prefiks "mili" (m)?', 'KKTP 2.3')
    soal('Apa arti prefiks "mega" (M)?', 'KKTP 2.3')

    # Multistruktural (41-50) → KKTP 2.1, 2.2, 2.3
    story.append(Spacer(1, 0.3*cm))
    story.append(level_label('Multistruktural (Layak)', MID))
    story.append(Spacer(1, 0.15*cm))
    soal('Jelaskan mengapa 2,500 memiliki 4 AP, tetapi 0,0025 hanya memiliki 2 AP!', 'KKTP 2.1')
    soal('Hitung dengan aturan AP: 12,3 cm + 5,25 cm = ... ?', 'KKTP 2.1')
    soal('Hitung dengan aturan AP: 4,56 m × 1,4 m = ... ?', 'KKTP 2.1')
    soal('Ubah 3,4 × 10⁻⁷ m menjadi notasi biasa!', 'KKTP 2.2')
    soal('Ubah 6,02 × 10²³ menjadi notasi biasa!', 'KKTP 2.2')
    soal('Konversikan 250 GW ke dalam MW!', 'KKTP 2.3')
    soal('Konversikan 500 MW ke dalam GW!', 'KKTP 2.3')
    soal('Ubah 2,5 mm menjadi meter!', 'KKTP 2.3')
    soal('Ubah 3,6 km/jam menjadi m/s!', 'KKTP 2.3')
    soal('Sebutkan 5 prefiks SI beserta simbol dan faktor kelipatannya!', 'KKTP 2.3')

    # Relasional (51-60) → KKTP 2.1, 2.4
    story.append(Spacer(1, 0.3*cm))
    story.append(level_label('Relasional (Cakap)', HexColor('#C49B00')))
    story.append(Spacer(1, 0.15*cm))
    soal('Sebuah benda memiliki panjang (12,5 ± 0,1) cm dan lebar (4,0 ± 0,1) cm. Hitung luasnya dengan aturan angka penting!', 'KKTP 2.1')
    soal('Hitung dengan aturan AP: 25,00 g ÷ 10,0 cm³ = ... g/cm³?', 'KKTP 2.1')
    soal('Buktikan bahwa rumus F = ma konsisten secara dimensi!', 'KKTP 2.4')
    soal('Buktikan bahwa rumus Ek = ½mv² konsisten secara dimensi!', 'KKTP 2.4')
    soal('Periksa konsistensi dimensi rumus s = v₀t + ½at². Apakah rumus ini benar secara dimensi?', 'KKTP 2.4')
    soal('Suatu besaran memiliki dimensi [M][L][T]⁻². Tentukan satuan SI-nya dan berikan contoh besaran tersebut!', 'KKTP 2.4')
    soal('Suatu besaran memiliki dimensi [M][L]⁻¹[T]⁻². Tentukan satuan SI-nya dan berikan contoh!', 'KKTP 2.4')
    soal('Periksa apakah rumus v² = v₀² + 2as konsisten secara dimensi!', 'KKTP 2.4')
    soal('Jika konstanta gravitasi G memiliki satuan N·m²/kg², tentukan dimensi G!', 'KKTP 2.4')
    soal('Jelaskan mengapa penjumlahan 2 kg + 5 m tidak dapat dilakukan dalam fisika! Gunakan konsep dimensi!', 'KKTP 2.4')

    # Extended Abstract (61-70) → KKTP 2.1–2.4
    story.append(Spacer(1, 0.3*cm))
    story.append(level_label('Extended Abstract (Mahir)', HexColor('#7B1FA2')))
    story.append(Spacer(1, 0.15*cm))
    soal('Massa elektron = 9,11 × 10⁻³¹ kg, massa proton = 1,6726 × 10⁻²⁷ kg. Tentukan selisih massa keduanya dalam kg dengan aturan AP yang benar dan notasi ilmiah!', 'KKTP 2.1, 2.2')
    soal('Diameter bakteri A = 5,2 µm, bakteri B = 0,000000007 km. Tentukan selisih diameter keduanya dalam notasi ilmiah (meter) dengan AP yang benar!', 'KKTP 2.2, 2.3')
    soal('Rancang sebuah permasalahan kontekstual yang memerlukan penerapan sekaligus: notasi ilmiah, aturan AP, dan konversi satuan. Jelaskan mengapa ketiga konsep itu penting!', 'KKTP 2.1–2.3')
    soal('Rumus periode bandul T = 2π√(L/g). Dengan T = waktu (s), L = panjang (m), g = percepatan gravitasi (m/s²). Buktikan konsistensi dimensi rumus ini!', 'KKTP 2.4')
    soal('Seorang insinyur merancang jembatan. Ia menggunakan satuan "kilopound per square inch" (kpsi). Analisis mengapa satuan ini kurang tepat dibandingkan SI dan bagaimana efeknya jika terjadi kesalahan konversi!', 'KKTP 2.3, 2.4')
    soal('Mengapa para ilmuwan di seluruh dunia sepakat menggunakan satu sistem satuan (SI)? Apa akibat jika tidak ada kesepakatan itu? Berikan contoh kasus nyata!', 'KKTP 2.3')
    soal('Hukum Gravitasi Newton: F = G(m₁m₂/r²). Tentukan dimensi konstanta gravitasi G secara lengkap!', 'KKTP 2.4')
    soal('Rumus tekanan hidrostatis: P = ρgh. Dengan P = tekanan (Pa), ρ = massa jenis (kg/m³), g = percepatan gravitasi (m/s²), h = kedalaman (m). Buktikan konsistensi dimensi rumus ini!', 'KKTP 2.4')
    soal('Suatu rumus dinyatakan sebagai X = a·v² / (b·t), dengan v = kecepatan dan t = waktu. Jika X memiliki dimensi [L], tentukan dimensi konstanta a/b!', 'KKTP 2.4')
    soal('Dalam fisika partikel, energi sering dinyatakan dalam eV (elektron-volt). 1 eV = 1,6 × 10⁻¹⁹ J. Massa proton = 938,3 MeV/c². Hitung massa proton dalam kg menggunakan rumus E = mc² dengan c = 3 × 10⁸ m/s. Gunakan AP dan notasi ilmiah yang benar!', 'KKTP 2.1–2.4')
    story.append(PageBreak())

    # ═══════════════ TP3: 30 SOAL ═══════════════
    story.append(p('<b>TP3 (Menganalisis): PENGUKURAN, PENGOLAHAN DATA, ANALISIS DIMENSI</b>', 'h1'))

    # Unistruktural (71-78) → KKTP 3.1
    story.append(level_label('Unistruktural (Mulai Berkembang)', TEAL))
    story.append(Spacer(1, 0.15*cm))
    soal('Sebutkan 3 alat ukur panjang beserta skala terkecilnya!', 'KKTP 3.1')
    soal('Berapakah ketidakpastian mutlak pengukuran jika menggunakan penggaris dengan skala terkecil 1 mm?', 'KKTP 3.1')
    soal('Berapakah ketidakpastian mutlak jangka sorong dengan skala terkecil 0,1 mm?', 'KKTP 3.1')
    soal('Berapakah ketidakpastian mutlak mikrometer sekrup dengan skala terkecil 0,01 mm?', 'KKTP 3.1')
    soal('Apa fungsi nonius pada jangka sorong?', 'KKTP 3.1')
    soal('Sebutkan alat yang digunakan untuk mengukur waktu dalam fisika!', 'KKTP 3.1')
    soal('Mengapa hasil pengukuran tidak pernah tepat 100%?', 'KKTP 3.1')
    soal('Apa yang dimaksud dengan "skala terkecil" suatu alat ukur?', 'KKTP 3.1')

    # Multistruktural (79-86) → KKTP 3.1, 3.2
    story.append(Spacer(1, 0.3*cm))
    story.append(level_label('Multistruktural (Layak)', MID))
    story.append(Spacer(1, 0.15*cm))
    soal('Sebuah benda diukur 3 kali panjangnya: 12,3 cm; 12,5 cm; 12,4 cm. Hitung rata-rata panjang benda tersebut!', 'KKTP 3.2')
    soal('Dari data soal sebelumnya, tentukan ketidakpastian mutlak pengukurannya!', 'KKTP 3.2')
    soal('Jelaskan langkah-langkah menggunakan jangka sorong untuk mengukur diameter koin!', 'KKTP 3.1')
    soal('Sebuah stopwatch menunjukkan 15,24 s untuk 10 kali ayunan. Hitung periode satu kali ayunan!', 'KKTP 3.2')
    soal('Mengapa penting untuk selalu mencantumkan satuan pada setiap hasil pengukuran?', 'KKTP 3.1')
    soal('Mengapa kita perlu mengulang pengukuran beberapa kali?', 'KKTP 3.2')
    soal('Jelaskan perbedaan antara ketidakpastian mutlak dan ketidakpastian relatif!', 'KKTP 3.2')
    soal('Jika alat ukur memiliki skala terkecil 0,01 s, berapa ketidakpastian mutlak pengukurannya?', 'KKTP 3.1')

    # Relasional (87-94) → KKTP 3.2, 3.3
    story.append(Spacer(1, 0.3*cm))
    story.append(level_label('Relasional (Cakap)', HexColor('#C49B00')))
    story.append(Spacer(1, 0.15*cm))
    soal('Data pengukuran massa: 20,4 g; 20,2 g; 20,5 g. Hitung rata-rata, ketidakpastian mutlak, ketidakpastian relatif, dan tuliskan hasil pengukuran yang benar!', 'KKTP 3.2')
    soal('Lima kali pengukuran diameter kelereng: 1,52 cm; 1,54 cm; 1,51 cm; 1,53 cm; 1,55 cm. Tentukan rata-rata, Δx, dan hasil pengukuran akhir!', 'KKTP 3.2')
    soal('Rumus F = k·x, dengan F = gaya (N) dan x = panjang (m). Tentukan dimensi dan satuan SI dari konstanta k!', 'KKTP 3.3')
    soal('Rumus E = ½kx², dengan E = energi (J) dan x = panjang (m). Tentukan dimensi dan satuan SI dari k!', 'KKTP 3.3')
    soal('Dua siswa mengukur panjang meja. Siswa A mendapat (1,50 ± 0,05) m, siswa B mendapat (1,500 ± 0,005) m. Siapa yang lebih presisi? Jelaskan!', 'KKTP 3.2')
    soal('Data massa benda: (20,4 ± 0,2) g. Hitung ketidakpastian relatifnya!', 'KKTP 3.2')
    soal('Rancang percobaan sederhana untuk membuktikan bahwa percepatan gravitasi memiliki dimensi [L][T]⁻²!', 'KKTP 3.3')
    soal('Rumus periode bandul: T = 2π√(L/g). Buktikan konsistensi dimensi rumus ini!', 'KKTP 3.3')

    # Extended Abstract (95-100) → KKTP 3.2, 3.3
    story.append(Spacer(1, 0.3*cm))
    story.append(level_label('Extended Abstract (Mahir)', HexColor('#7B1FA2')))
    story.append(Spacer(1, 0.15*cm))
    soal('Seorang siswa melakukan percobaan menentukan konstanta pegas k. Rumus T = 2π√(m/k). Diketahui T = (1,25 ± 0,05) s dan m = (0,500 ± 0,001) kg. Tentukan nilai k beserta ketidakpastiannya dan tuliskan dengan AP yang benar!', 'KKTP 3.2, 3.3')
    soal('Rancang protokol eksperimen untuk mengukur kecepatan cahaya secara tidak langsung. Identifikasi sumber ketidakpastian dan bagaimana meminimalkannya!', 'KKTP 3.1, 3.3')
    soal('Analisis jenis-jenis kesalahan (sistematis dan acak) yang mungkin terjadi saat mengukur panjang, massa, dan waktu. Bagaimana cara meminimalkan masing-masing kesalahan tersebut?', 'KKTP 3.1, 3.2')
    soal('Ilmuwan di CERN mengukur waktu hidup partikel (10⁻²³ s) dan massa partikel (10⁻²⁷ kg). Jelaskan mengapa notasi ilmiah, AP, dan ketidakpastian menjadi krusial dalam eksperimen ini!', 'KKTP 3.2, 3.3')
    soal('Evaluasi pernyataan: "Pengukuran yang presisi selalu menghasilkan hasil yang akurat." Berikan contoh fisika untuk mendukung argumenmu!', 'KKTP 3.1, 3.2')
    soal('Percobaan mengukur percepatan gravitasi bumi (g) menggunakan bandul sederhana. L = (1,000 ± 0,001) m, T = (2,01 ± 0,02) s. Dari rumus T = 2π√(L/g), tentukan g beserta ketidakpastiannya dengan AP yang benar!', 'KKTP 3.2, 3.3')

    doc.build(story, onFirstPage=footer, onLaterPages=footer)

build()
