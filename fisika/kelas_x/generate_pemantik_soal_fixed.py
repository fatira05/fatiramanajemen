#!/usr/bin/env python3
"""
Pertanyaan Pemantik dan Soal Latihan Besaran dan Satuan
Berdasarkan Modul Ajar Besaran dan Satuan CP2025 Final
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle, ListStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, ListFlowable, ListItem
from pathlib import Path

DARK = HexColor('#12324A'); MID = HexColor('#2D5B7A'); TEAL = HexColor('#4C86B8'); LIGHT = HexColor('#EAF3F8')
YELLOW = HexColor('#FFF4CC'); GREEN = HexColor('#E4F5E9'); PURPLE = HexColor('#EDE7F6'); GRAY = HexColor('#666666')
OUT = Path('/home/ubuntu/materi_fisika/kelas_x/Pertanyaan_Pemantik_Soal_Besaran_Satuan.pdf')

LEV_COLORS = {
    'Unistruktural': GREEN, 'Unistruktural (Mulai Berkembang)': GREEN,
    'Multistruktural': LIGHT, 'Multistruktural (Layak)': LIGHT,
    'Relasional': YELLOW, 'Relasional (Cakap)': YELLOW,
    'Extended Abstract': PURPLE, 'Extended Abstract (Mahir)': PURPLE,
}

def get_st():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t', ss['Title'], fontName='Helvetica-Bold', fontSize=18, textColor=DARK, alignment=1, spaceAfter=0.5*cm),
        'subtitle': ParagraphStyle('st', ss['Normal'], fontName='Helvetica-Bold', fontSize=12, textColor=MID, alignment=1, spaceAfter=0.8*cm),
        'h1': ParagraphStyle('h1', ss['Heading1'], fontName='Helvetica-Bold', fontSize=14, textColor=DARK, spaceBefore=0.8*cm, spaceAfter=0.4*cm),
        'h2': ParagraphStyle('h2', ss['Heading2'], fontName='Helvetica-Bold', fontSize=12, textColor=TEAL, spaceBefore=0.6*cm, spaceAfter=0.3*cm),
        'body': ParagraphStyle('b', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), spaceAfter=0.2*cm),
        'solo_level': ParagraphStyle('sl', ss['Normal'], fontName='Helvetica-Bold', fontSize=10, leading=13, textColor=DARK),
        'q_text': ParagraphStyle('q_tx', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=HexColor('#243238'), spaceAfter=3),
        'kktp_item': ParagraphStyle('ki', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), leftIndent=0.7*cm, firstLineIndent=-0.7*cm, spaceAfter=0.1*cm),
        'table_h': ParagraphStyle('th', ss['Normal'], fontName='Helvetica-Bold', fontSize=9, leading=11, textColor=white, alignment=1),
        'table_b': ParagraphStyle('tb', ss['Normal'], fontName='Helvetica', fontSize=9, leading=11, textColor=HexColor('#243238'), alignment=0),
        'table_b_center': ParagraphStyle('tbc', ss['Normal'], fontName='Helvetica', fontSize=9, leading=11, textColor=HexColor('#243238'), alignment=1),
    }
ST = get_st()

def p(text, style_name='body', **kwargs):
    style = ParagraphStyle(name=style_name, parent=ST[style_name])
    for key, value in kwargs.items(): setattr(style, key, value)
    return Paragraph(text, style)

MY_LIST_STYLE = ListStyle('my_list_style',
    bulletType='bullet', bulletColor=HexColor('#243238'),
    bulletFontName='Helvetica', bulletFontSize=10, bulletIndent=0.5*cm,
    leftIndent=1.0*cm, spaceBefore=0.1*cm, spaceAfter=0.1*cm, leading=14)

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(MID); canvas.setLineWidth(0.4)
    canvas.line(doc.leftMargin, doc.bottomMargin + 0.6*cm, doc.width+doc.leftMargin, doc.bottomMargin + 0.6*cm)
    canvas.setFont('Helvetica', 7.5); canvas.setFillColor(GRAY)
    canvas.drawString(doc.leftMargin, doc.bottomMargin + 0.15*cm, 'SMAN 1 SINGKEP SELATAN — Pemantik & Soal Besaran Satuan')
    canvas.drawRightString(doc.width+doc.leftMargin, doc.bottomMargin + 0.15*cm, f'Halaman {doc.page}')
    canvas.restoreState()

def solo_box(level_label, questions, bg_color, title_text):
    """Return a table representing a SOLO level box with questions."""
    rows = []
    rows.append([p(f'<b>Level SOLO: {level_label}</b>', 'solo_level')])
    rows.append([p(f'<b>{title_text}</b>', 'solo_level', textColor=TEAL)])
    for i, q_text in enumerate(questions, 1):
        rows.append([p(f'{i}. {q_text}', 'q_text')])
    t = Table(rows, colWidths=[460])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,1), bg_color),
        ('BOX', (0,0), (-1,-1), 0.5, MID),
        ('GRID', (0,0), (-1,-1), 0.25, GRAY),
        ('PADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    return t

def build_pdf():
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=1.5*cm, rightMargin=1.5*cm, topMargin=2*cm, bottomMargin=2*cm)
    W = 460  # usable width in points
    story = []

    # Cover
    story.append(p('<b>KUMPULAN PERTANYAAN PEMANTIK & SOAL LATIHAN</b>', 'title'))
    story.append(p('<b>BESARAN DAN SATUAN</b>', 'title', fontSize=24, spaceAfter=0.2*cm))
    story.append(p('Fisika Kelas X — SMAN 1 SINGKEP SELATAN', 'subtitle'))
    story.append(Spacer(1, 4*cm))
    story.append(p('Disusun Oleh:', 'body', alignment=1))
    story.append(p('<b>SOFIAN CHARISTIA, S.Pd</b>', 'body', alignment=1, fontSize=12))
    story.append(Spacer(1, 2*cm))
    story.append(p('Disahkan Oleh:', 'body', alignment=1))
    story.append(p('<b>Sugeng Pujiarto, S.Sos</b>', 'body', alignment=1, fontSize=12))
    story.append(p('Kepala Sekolah', 'body', alignment=1))
    story.append(PageBreak())

    # RINGKASAN LEVEL SOLO
    story.append(p('<b>RINGKASAN LEVEL TAKSONOMI SOLO (Digunakan)</b>', 'h1'))
    sum_data = [
        [p('<b>Level SOLO</b>','table_h'), p('<b>Capaian</b>','table_h'), p('<b>Indikator Kunci</b>','table_h')],
        [p('Unistruktural','table_b'), p('Mulai Berkembang','table_b'), p('Menyebutkan/mengidentifikasi SATU fakta/konsep dasar.','table_b')],
        [p('Multistruktural','table_b'), p('Layak','table_b'), p('Menyebutkan/menjelaskan BEBERAPA fakta/konsep terpisah.','table_b')],
        [p('Relasional','table_b'), p('Cakap','table_b'), p('Menghubungkan beberapa konsep; memahami hubungan sebab-akibat.','table_b')],
        [p('Extended Abstract','table_b'), p('Mahir','table_b'), p('Menerapkan pada SITUASI BARU, mengevaluasi, merancang, menganalisis secara kompleks.','table_b')],
    ]
    st_sum = Table(sum_data, colWidths=[W*0.25, W*0.25, W*0.5])
    st_sum.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'TOP'), ('PADDING',(0,0),(-1,-1),4),
    ]))
    story.append(st_sum)
    story.append(PageBreak())

    # ── TP1 ──
    story.append(p('<b>TP1 (Mengidentifikasi):</b> Besaran Pokok & Turunan, Simbol, Dimensi, Satuan SI', 'h1'))
    story.append(p('KKTP:', 'h2'))
    story.append(ListFlowable([
        ListItem(p('1.1 Menyebutkan 7 besaran pokok beserta satuan SI dan simbolnya.','kktp_item')),
        ListItem(p('1.2 Mengklasifikasikan minimal 5 contoh besaran turunan (kecepatan, percepatan, gaya, energi, tekanan) beserta satuan SI dan dimensinya.','kktp_item')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.3*cm))

    # Pemantik TP1
    story.append(p('<b>Pertanyaan Pemantik (Diskusi Awal)</b>', 'h2'))
    story.append(solo_box('Unistruktural (Mulai Berkembang)', [
        'Apa yang bisa kamu ukur di kelas ini?',
        'Apa perbedaan panjang dan massa?',
        'Sebutkan satu contoh besaran pokok!'
    ], GREEN, 'Pertanyaan Pemantik'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Multistruktural (Layak)', [
        'Apa saja yang termasuk 7 besaran pokok?',
        'Mengapa "berat" bukan besaran pokok?'
    ], LIGHT, 'Pertanyaan Pemantik'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Relasional (Cakap)', [
        'Apa hubungan antara besaran pokok dan besaran turunan? Berikan contoh!'
    ], YELLOW, 'Pertanyaan Pemantik'))
    story.append(PageBreak())

    # Soal TP1
    story.append(p('<b>Soal Latihan TP1 (Asesmen Formatif)</b>', 'h2'))
    story.append(solo_box('Unistruktural (Mulai Berkembang) — KKTP 1.1', [
        'Sebutkan 3 besaran pokok dan satuannya!',
        'Tuliskan simbol dimensi untuk panjang, massa, dan waktu!',
        'Apa satuan SI untuk suhu?'
    ], GREEN, 'Soal Latihan'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Multistruktural (Layak) — KKTP 1.2', [
        'Lengkapi tabel: Kecepatan → satuan SI = ___ , dimensi = ___; Percepatan → satuan SI = ___ , dimensi = ___',
        'Apakah volume termasuk besaran pokok atau turunan? Jelaskan alasanmu!',
        'Sebutkan 3 besaran turunan yang memiliki dimensi [M][L][T]⁻².'
    ], LIGHT, 'Soal Latihan'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Relasional (Cakap)', [
        'Gaya didefinisikan sebagai massa × percepatan. Tentukan satuan SI dan dimensi gaya!',
        'Jika luas memiliki satuan m² dan panjang satuan m, tentukan dimensi luas!'
    ], YELLOW, 'Soal Latihan'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Extended Abstract (Mahir)', [
        'Seorang ilmuwan menemukan besaran baru X yang memiliki dimensi [M][L]²[T]⁻³. Tentukan satuan SI besaran X dan berikan satu contoh besaran fisika yang memiliki dimensi tersebut!'
    ], PURPLE, 'Soal Latihan'))
    story.append(PageBreak())

    # ── TP2 ──
    story.append(p('<b>TP2 (Menjelaskan):</b> Hubungan Dimensi, Angka Penting, Notasi Ilmiah, Prefiks SI', 'h1'))
    story.append(p('KKTP:', 'h2'))
    story.append(ListFlowable([
        ListItem(p('2.1 Menjelaskan aturan angka penting dan menerapkannya pada operasi hitung.','kktp_item')),
        ListItem(p('2.2 Menjelaskan konsep notasi ilmiah dan menggunakannya untuk mengubah bilangan.','kktp_item')),
        ListItem(p('2.3 Menjelaskan fungsi prefiks SI dan melakukan konversi satuan antar prefiks.','kktp_item')),
        ListItem(p('2.4 Menjelaskan prinsip homogenitas dimensi dalam suatu persamaan fisika.','kktp_item')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.3*cm))

    # Pemantik TP2
    story.append(p('<b>Pertanyaan Pemantik (Diskusi Awal)</b>', 'h2'))
    story.append(solo_box('Unistruktural (Mulai Berkembang)', [
        'Angka berapakah yang "penting" dalam pengukuran?',
        'Bagaimana cara menulis bilangan yang sangat besar atau sangat kecil secara ringkas?'
    ], GREEN, 'Pertanyaan Pemantik'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Multistruktural (Layak)', [
        'Apa perbedaan antara 2,5 m dan 2,50 m dalam hal presisi?',
        'Sebutkan 3 contoh prefiks SI yang kamu ketahui beserta artinya!'
    ], LIGHT, 'Pertanyaan Pemantik'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Relasional (Cakap) — KKTP 2.4', [
        'Jika dimensi ruas kiri rumus adalah [L], dan ruas kanan adalah [M][L][T]⁻², apa yang bisa kamu simpulkan?'
    ], YELLOW, 'Pertanyaan Pemantik'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Extended Abstract (Mahir)', [
        'Mengapa para ilmuwan di seluruh dunia sepakat menggunakan satu sistem satuan (SI)? Apa akibat jika tidak ada kesepakatan itu?'
    ], PURPLE, 'Pertanyaan Pemantik'))
    story.append(PageBreak())

    # Soal TP2
    story.append(p('<b>Soal Latihan TP2 (Asesmen Formatif)</b>', 'h2'))
    story.append(solo_box('Unistruktural (Mulai Berkembang) — KKTP 2.1 & 2.2', [
        'Berapa angka penting pada bilangan 0,0050?',
        'Tuliskan 150.000.000 km dalam notasi ilmiah!',
        'Ubah 5 km menjadi meter!'
    ], GREEN, 'Soal Latihan'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Multistruktural (Layak) — KKTP 2.2, 2.3', [
        'Ubahlah 3,4 × 10⁻⁷ m menjadi notasi biasa!',
        'Konversikan 250 GW ke dalam MW!',
        'Jelaskan mengapa 2,500 memiliki 4 AP, tetapi 0,0025 hanya memiliki 2 AP!'
    ], LIGHT, 'Soal Latihan'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Relasional (Cakap) — KKTP 2.1, 2.4', [
        'Sebuah benda memiliki panjang (12,5 ± 0,1) cm dan lebar (4,0 ± 0,1) cm. Hitung luasnya dengan aturan angka penting!',
        'Buktikan bahwa rumus Ek = ½ mv² konsisten secara dimensi!',
        'Suatu besaran memiliki dimensi [M][L][T]⁻². Tentukan satuan SI-nya dan berikan contoh besaran tersebut!'
    ], YELLOW, 'Soal Latihan'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Extended Abstract (Mahir) — KKTP 2.1–2.4', [
        'Sebuah hasil pengukuran menyatakan massa elektron 9,11 × 10⁻³¹ kg dan massa proton 1,6726 × 10⁻²⁷ kg. Tentukan selisih massa keduanya dalam kg dengan aturan angka penting yang benar, dan nyatakan dalam notasi ilmiah!',
        'Rancang sebuah permasalahan kontekstual yang memerlukan penerapan sekaligus: notasi ilmiah, aturan angka penting, dan konversi satuan. Jelaskan mengapa ketiga konsep itu penting dalam permasalahan tersebut!'
    ], PURPLE, 'Soal Latihan'))
    story.append(PageBreak())

    # ── TP3 ──
    story.append(p('<b>TP3 (Menganalisis):</b> Merancang Pengukuran, Mengolah Data, Analisis Konsistensi Dimensi', 'h1'))
    story.append(p('KKTP:', 'h2'))
    story.append(ListFlowable([
        ListItem(p('3.1 Merancang dan melakukan percobaan pengukuran panjang (jangka sorong/mikrometer) atau waktu (stopwatch), termasuk ketidakpastian.','kktp_item')),
        ListItem(p('3.2 Mengolah data hasil pengukuran (rata-rata, ketidakpastian relatif).','kktp_item')),
        ListItem(p('3.3 Menggunakan analisis dimensi untuk memverifikasi rumus dan menyelesaikan soal aplikasi.','kktp_item')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.3*cm))

    # Pemantik TP3
    story.append(p('<b>Pertanyaan Pemantik (Diskusi Awal)</b>', 'h2'))
    story.append(solo_box('Unistruktural (Mulai Berkembang)', [
        'Alat apa yang digunakan untuk mengukur panjang?',
        'Apakah hasil pengukuran selalu tepat?'
    ], GREEN, 'Pertanyaan Pemantik'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Multistruktural (Layak)', [
        'Mengapa kita perlu mengulang pengukuran beberapa kali?',
        'Apa yang dimaksud dengan ketidakpastian pengukuran?'
    ], LIGHT, 'Pertanyaan Pemantik'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Relasional (Cakap)', [
        'Jika dua siswa mengukur meja yang sama dan mendapatkan hasil berbeda, bagaimana cara menentukan hasil mana yang lebih dapat dipercaya?'
    ], YELLOW, 'Pertanyaan Pemantik'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Extended Abstract (Mahir)', [
        'Mengapa presisi dan akurasi adalah dua hal yang berbeda? Berikan contoh dalam konteks pengukuran fisika!'
    ], PURPLE, 'Pertanyaan Pemantik'))
    story.append(PageBreak())

    # Soal TP3
    story.append(p('<b>Soal Latihan TP3 (Asesmen Formatif)</b>', 'h2'))
    story.append(solo_box('Unistruktural (Mulai Berkembang) — KKTP 3.1', [
        'Tentukan hasil pengukuran tebal buku menggunakan penggaris berskala mm! (Ilustrasikan jika perlu)',
        'Berapakah ketidakpastian mutlak pengukuran jika menggunakan jangka sorong dengan skala terkecil 0,1 mm?'
    ], GREEN, 'Soal Latihan'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Multistruktural (Layak) — KKTP 3.1, 3.2', [
        'Sebuah benda diukur 3 kali: 12,3 cm, 12,5 cm, 12,4 cm. Hitung rata-rata panjang benda tersebut!',
        'Jelaskan langkah-langkah menggunakan jangka sorong untuk mengukur diameter koin!',
        'Mengapa penting untuk selalu mencantumkan satuan pada setiap hasil pengukuran?'
    ], LIGHT, 'Soal Latihan'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Relasional (Cakap) — KKTP 3.2, 3.3', [
        'Data pengukuran massa: 20,4 gram, 20,2 gram, 20,5 gram. Hitung rata-rata, ketidakpastian mutlak, dan ketidakpastian relatif. Tuliskan hasil pengukuran yang benar!',
        'Rumus F = k·x, dengan F = gaya (N) dan x = panjang (m). Tentukan dimensi dan satuan SI dari k!'
    ], YELLOW, 'Soal Latihan'))
    story.append(Spacer(1,0.2*cm))
    story.append(solo_box('Extended Abstract (Mahir) — KKTP 3.2, 3.3', [
        'Seorang siswa melakukan percobaan menentukan konstanta pegas k. Rumus T = 2π √(m/k). T = (1,25 ± 0,05) s, m = (0,500 ± 0,001) kg. Tentukan k beserta ketidakpastiannya, tulis dengan AP yang benar!',
        'Rancang protokol eksperimen untuk mengukur kecepatan cahaya secara tidak langsung. Identifikasi sumber ketidakpastian dan cara meminimalkannya!'
    ], PURPLE, 'Soal Latihan'))

    doc.build(story, onFirstPage=footer, onLaterPages=footer)

build_pdf()
