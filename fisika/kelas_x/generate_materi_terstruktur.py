#!/usr/bin/env python3
"""
Materi Ajar Terstruktur: Besaran dan Satuan
Dirancang agar setiap TP dan KKTP tercapai.
Mengintegrasikan soal dan pemantik dari file yang telah disusun.
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle, ListStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, ListFlowable, ListItem, HRFlowable
from pathlib import Path

DARK = HexColor('#12324A'); MID = HexColor('#2D5B7A'); TEAL = HexColor('#4C86B8'); LIGHT = HexColor('#EAF3F8')
YELLOW = HexColor('#FFF4CC'); GREEN = HexColor('#E4F5E9'); PURPLE = HexColor('#EDE7F6'); GRAY = HexColor('#666666')
OUT = Path('/home/ubuntu/materi_fisika/kelas_x/Materi_Ajar_Terstruktur_Besaran_Satuan.pdf')

def get_st():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t', ss['Title'], fontName='Helvetica-Bold', fontSize=18, textColor=DARK, alignment=1, spaceAfter=0.5*cm),
        'subtitle': ParagraphStyle('st', ss['Normal'], fontName='Helvetica-Bold', fontSize=12, textColor=MID, alignment=1, spaceAfter=0.8*cm),
        'h1': ParagraphStyle('h1', ss['Heading1'], fontName='Helvetica-Bold', fontSize=14, textColor=DARK, spaceBefore=0.8*cm, spaceAfter=0.4*cm),
        'h2': ParagraphStyle('h2', ss['Heading2'], fontName='Helvetica-Bold', fontSize=12, textColor=TEAL, spaceBefore=0.6*cm, spaceAfter=0.3*cm),
        'h3': ParagraphStyle('h3', ss['Heading3'], fontName='Helvetica-Bold', fontSize=10.5, textColor=HexColor('#1A5276'), spaceBefore=0.4*cm, spaceAfter=0.2*cm),
        'body': ParagraphStyle('b', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), spaceAfter=0.2*cm),
        'concept': ParagraphStyle('concept', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), spaceAfter=0.15*cm, leftIndent=0.3*cm),
        'example': ParagraphStyle('exam', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=HexColor('#2C3E50'), leftIndent=0.5*cm, spaceAfter=0.1*cm, backColor=LIGHT, borderPadding=(3,5,3,5)),
        'activity': ParagraphStyle('act', ss['Normal'], fontSize=10, leading=13, textColor=HexColor('#1A5276'), leftIndent=0.5*cm, spaceAfter=0.1*cm, fontName='Helvetica-Bold'),
        'kktp_item': ParagraphStyle('ki', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), leftIndent=0.7*cm, firstLineIndent=-0.7*cm, spaceAfter=0.1*cm),
        'table_h': ParagraphStyle('th', ss['Normal'], fontName='Helvetica-Bold', fontSize=9, leading=11, textColor=white, alignment=1),
        'table_b': ParagraphStyle('tb', ss['Normal'], fontName='Helvetica', fontSize=9, leading=11, textColor=HexColor('#243238'), alignment=0),
        'table_b_center': ParagraphStyle('tbc', ss['Normal'], fontName='Helvetica', fontSize=9, leading=11, textColor=HexColor('#243238'), alignment=1),
        'highlight': ParagraphStyle('hi', ss['Normal'], fontName='Helvetica-Bold', fontSize=10, leading=14, textColor=HexColor('#1A5276'), backColor=GREEN, borderPadding=(2,4,2,4), spaceBefore=0.3*cm, spaceAfter=0.3*cm),
        'kktp_marker': ParagraphStyle('km', ss['Normal'], fontName='Helvetica-Bold', fontSize=9, leading=12, textColor=MID, spaceBefore=0.2*cm, spaceAfter=0.1*cm),
        'catatan': ParagraphStyle('ctt', ss['Normal'], fontName='Helvetica-Oblique', fontSize=9, leading=12, textColor=GRAY, leftIndent=0.5*cm, spaceAfter=0.1*cm),
    }
ST = get_st()

MY_LIST_STYLE = ListStyle('my_list_style',
    bulletType='bullet', bulletColor=HexColor('#243238'),
    bulletFontName='Helvetica', bulletFontSize=10, bulletIndent=0.5*cm,
    leftIndent=1.0*cm, spaceBefore=0.1*cm, spaceAfter=0.1*cm, leading=14)

def p(text, style_name='body', **kwargs):
    style = ParagraphStyle(name=style_name, parent=ST[style_name])
    for key, value in kwargs.items(): setattr(style, key, value)
    return Paragraph(text, style)

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(MID); canvas.setLineWidth(0.4)
    canvas.line(doc.leftMargin, doc.bottomMargin + 0.6*cm, doc.width+doc.leftMargin, doc.bottomMargin + 0.6*cm)
    canvas.setFont('Helvetica', 7.5); canvas.setFillColor(GRAY)
    canvas.drawString(doc.leftMargin, doc.bottomMargin + 0.15*cm, 'SMAN 1 SINGKEP SELATAN — Materi Ajar Terstruktur: Besaran & Satuan')
    canvas.drawRightString(doc.width+doc.leftMargin, doc.bottomMargin + 0.15*cm, f'Halaman {doc.page}')
    canvas.restoreState()

def build_pdf():
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=1.5*cm, rightMargin=1.5*cm, topMargin=2*cm, bottomMargin=2*cm)
    W = 460
    story = []

    # ── COVER ──
    story.append(p('<b>MATERI AJAR TERSTRUKTUR</b>', 'title'))
    story.append(p('<b>BESARAN DAN SATUAN</b>', 'title', fontSize=24))
    story.append(p('Terintegrasi dengan TP, KKTP, dan Asesmen Formatif', 'subtitle'))
    story.append(Spacer(1, 3*cm))
    story.append(p('Disusun Oleh:', 'body', alignment=1))
    story.append(p('<b>SOFIAN CHARISTIA, S.Pd</b>', 'body', alignment=1, fontSize=12))
    story.append(Spacer(1, 2*cm))
    story.append(p('SMAN 1 SINGKEP SELATAN', 'body', alignment=1))
    story.append(p('Kepala Sekolah: Sugeng Pujiarto, S.Sos', 'body', alignment=1))
    story.append(PageBreak())

    # ── PETUNJUK MATERI ──
    story.append(p('<b>Cara Menggunakan Materi Ajar Ini</b>', 'h1'))
    story.append(p('Setiap bagian materi dirancang langsung untuk mencapai satu atau lebih KKTP dari setiap TP. Simbol berikut digunakan:', 'body'))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('<b>Tanda KKTP</b>  →  Menunjukkan KKTP mana yang dicakup oleh sub-bab ini.', 'kktp_marker'))
    story.append(p('<b>✔ Aktivitas</b>  →  Latihan singkat yang langsung menguji penguasaan KKTP.', 'activity'))
    story.append(p('<b>▶ Contoh</b>  →  Ilustrasi penerapan konsep.', 'kktp_marker'))
    story.append(PageBreak())

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BAGIAN 1: BESARAN POKOK & TURUNAN (TP1)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    story.append(p('<b>BAGIAN 1: BESARAN POKOK & TURUNAN</b>', 'h1'))
    story.append(p('TP1: Peserta didik dapat mengidentifikasi besaran pokok dan turunan, simbol, dimensi, serta satuan SI.', 'body', fontName='Helvetica-Bold', textColor=MID))
    story.append(Spacer(1, 0.3*cm))

    # Sub-bab 1.1: Besaran Pokok → KKTP 1.1
    story.append(p('<b>1.1. Tujuh Besaran Pokok (KKTP 1.1)</b>', 'h2'))
    story.append(p('Besaran pokok adalah besaran yang satuannya didefinisikan sendiri dan tidak diturunkan dari besaran lain. Ada tujuh besaran pokok dalam Sistem Internasional (SI):', 'concept'))
    
    data_pokok = [
        [p('<b>Besaran Pokok</b>','table_h'), p('<b>Simbol</b>','table_h'), p('<b>Satuan SI</b>','table_h'), p('<b>Simbol Satuan</b>','table_h'), p('<b>Dimensi</b>','table_h')],
        [p('Panjang','table_b'), p('l, x, r','table_b_center'), p('meter','table_b'), p('m','table_b_center'), p('[L]','table_b_center')],
        [p('Massa','table_b'), p('m','table_b_center'), p('kilogram','table_b'), p('kg','table_b_center'), p('[M]','table_b_center')],
        [p('Waktu','table_b'), p('t','table_b_center'), p('sekon','table_b'), p('s','table_b_center'), p('[T]','table_b_center')],
        [p('Suhu','table_b'), p('T','table_b_center'), p('kelvin','table_b'), p('K','table_b_center'), p('[Θ]','table_b_center')],
        [p('Kuat Arus','table_b'), p('I','table_b_center'), p('ampere','table_b'), p('A','table_b_center'), p('[I]','table_b_center')],
        [p('Jumlah Zat','table_b'), p('n','table_b_center'), p('mol','table_b'), p('mol','table_b_center'), p('[N]','table_b_center')],
        [p('Intensitas Cahaya','table_b'), p('I<sub>v</sub>','table_b_center'), p('kandela','table_b'), p('cd','table_b_center'), p('[J]','table_b_center')],
    ]
    t1 = Table(data_pokok, colWidths=[W*0.22, W*0.12, W*0.22, W*0.18, W*0.12])
    t1.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('ALIGN',(0,0),(-1,0),'CENTER'),
        ('ALIGN',(0,1),(0,-1),'LEFT'), ('LEFTPADDING',(0,1),(0,-1),5),
        ('BOTTOMPADDING',(0,0),(-1,-1),3), ('TOPPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t1)
    story.append(Spacer(1,0.2*cm))

    # Contoh: besaran pokok
    story.append(p('<b>▶ Contoh (KKTP 1.1 - Unistruktural):</b>', 'kktp_marker'))
    story.append(p('"Sebutkan 3 besaran pokok dan satuannya!"', 'example'))
    story.append(p('→ <b>Jawab:</b> Panjang (meter), Massa (kilogram), Waktu (sekon).', 'example'))
    story.append(Spacer(1,0.2*cm))

    # Aktivitas 1.1
    story.append(p('<b>✔ Aktivitas 1.1 (KKTP 1.1):</b>', 'activity'))
    story.append(ListFlowable([
        ListItem(p('Tuliskan 7 besaran pokok, simbol, satuan SI, dan dimensinya pada tabel berikut!', 'concept')),
        ListItem(p('Mengapa "berat" bukan besaran pokok? Diskusikan!', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.2*cm))

    # Simbol dimensi
    story.append(p('<b>▶ Contoh (KKTP 1.1):</b>', 'kktp_marker'))
    story.append(p('"Tuliskan simbol dimensi untuk panjang, massa, dan waktu!"', 'example'))
    story.append(p('→ Panjang = [L], Massa = [M], Waktu = [T]', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>✔ Aktivitas 1.2 (KKTP 1.1):</b>', 'activity'))
    story.append(p('Isilah: Suhu → dimensi [___]; Kuat arus listrik → dimensi [___]; Jumlah zat → dimensi [___]', 'concept'))
    story.append(Spacer(1,0.3*cm))

    # Sub-bab 1.2: Besaran Turunan dan Dimensi → KKTP 1.2
    story.append(p('<b>1.2. Besaran Turunan dan Dimensi (KKTP 1.2)</b>', 'h2'))
    story.append(p('Besaran turunan adalah besaran yang diturunkan dari besaran pokok. Dimensi besaran turunan diperoleh dengan mengalikan dimensi besaran-besaran pokok penyusunnya.', 'concept'))

    data_turun = [
        [p('<b>Besaran Turunan</b>','table_h'), p('<b>Rumus</b>','table_h'), p('<b>Satuan SI</b>','table_h'), p('<b>Dimensi</b>','table_h')],
        [p('Luas','table_b'), p('p × l','table_b'), p('m²','table_b_center'), p('[L][L] = [L]²','table_b_center')],
        [p('Volume','table_b'), p('p × l × t','table_b'), p('m³','table_b_center'), p('[L]³','table_b_center')],
        [p('Kecepatan','table_b'), p('s / t','table_b'), p('m/s','table_b_center'), p('[L][T]⁻¹','table_b_center')],
        [p('Percepatan','table_b'), p('v / t','table_b'), p('m/s²','table_b_center'), p('[L][T]⁻²','table_b_center')],
        [p('Gaya','table_b'), p('m × a','table_b'), p('kg·m/s² = N','table_b_center'), p('[M][L][T]⁻²','table_b_center')],
        [p('Energi/Usaha','table_b'), p('F × s','table_b'), p('N·m = J','table_b_center'), p('[M][L]²[T]⁻²','table_b_center')],
        [p('Tekanan','table_b'), p('F / A','table_b'), p('N/m² = Pa','table_b_center'), p('[M][L]⁻¹[T]⁻²','table_b_center')],
    ]
    t2 = Table(data_turun, colWidths=[W*0.2, W*0.15, W*0.3, W*0.3])
    t2.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('ALIGN',(0,0),(-1,0),'CENTER'),
        ('LEFTPADDING',(0,1),(0,-1),5), ('BOTTOMPADDING',(0,0),(-1,-1),3), ('TOPPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t2)
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 1.2 - Multistruktural):</b>', 'kktp_marker'))
    story.append(p('"Apakah volume termasuk besaran pokok atau turunan? Jelaskan!"', 'example'))
    story.append(p('→ Volume adalah besaran turunan, karena satuannya (m³) diturunkan dari satuan panjang (m).', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>✔ Aktivitas 1.3 (KKTP 1.2):</b>', 'activity'))
    story.append(p('Lengkapi tabel berikut!', 'concept'))
    story.append(ListFlowable([
        ListItem(p('Kecepatan → satuan SI = ____, dimensi = ____', 'concept')),
        ListItem(p('Percepatan → satuan SI = ____, dimensi = ____', 'concept')),
        ListItem(p('Gaya → satuan SI = ____, dimensi = ____', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 1.2 - Relasional):</b>', 'kktp_marker'))
    story.append(p('"Gaya = massa × percepatan. Tentukan satuan SI dan dimensi gaya!"', 'example'))
    story.append(p('→ Gaya = kg × m/s² = kg·m/s² = Newton (N). Dimensi: [M][L][T]⁻².', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>✔ Aktivitas 1.4 (KKTP 1.2 - Relasional):</b>', 'activity'))
    story.append(p('Jika energi = gaya × perpindahan, tentukan satuan SI dan dimensi energi!', 'concept'))
    story.append(PageBreak())

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BAGIAN 2: ANGKA PENTING, NOTASI, PREFIKS, DIMENSI (TP2)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    story.append(p('<b>BAGIAN 2: ANGKA PENTING, NOTASI ILMIAH, PREFIKS, DAN DIMENSI</b>', 'h1'))
    story.append(p('TP2: Peserta didik dapat menjelaskan hubungan dimensi, aturan angka penting, notasi ilmiah, dan prefiks SI.', 'body', fontName='Helvetica-Bold', textColor=MID))
    story.append(Spacer(1,0.3*cm))

    # 2.1 Angka Penting → KKTP 2.1
    story.append(p('<b>2.1. Angka Penting (KKTP 2.1)</b>', 'h2'))
    story.append(p('Angka penting (AP) adalah semua angka hasil pengukuran yang terdiri dari angka pasti dan satu angka taksiran. Aturan:', 'concept'))
    story.append(ListFlowable([
        ListItem(p('Semua angka bukan nol adalah AP. (123,45 → 5 AP)', 'concept')),
        ListItem(p('Angka nol di antara angka bukan nol adalah AP. (2005 → 4 AP)', 'concept')),
        ListItem(p('Angka nol di belakang koma desimal dan setelah angka bukan nol adalah AP. (2,500 → 4 AP)', 'concept')),
        ListItem(p('Angka nol di depan angka bukan nol BUKAN AP. (0,0025 → 2 AP)', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.2*cm))
    story.append(p('Aturan operasi angka penting:', 'concept', fontName='Helvetica-Bold'))
    story.append(ListFlowable([
        ListItem(p('Penjumlahan/pengurangan: dibulatkan mengikuti jumlah desimal tersedikit.', 'concept')),
        ListItem(p('Perkalian/pembagian: dibulatkan mengikuti jumlah AP tersedikit.', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 2.1 - Unistruktural):</b>', 'kktp_marker'))
    story.append(p('"Berapa AP pada bilangan 0,0050?" → Jawab: 2 AP (angka 5 dan 0 di belakang)', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 2.1 - Multistruktural):</b>', 'kktp_marker'))
    story.append(p('"Jelaskan mengapa 2,500 punya 4 AP, tetapi 0,0025 punya 2 AP!"', 'example'))
    story.append(p('→ Karena angka nol di belakang koma setelah angka bukan nol adalah AP. Nol di depan bukan nol bukan AP.', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>✔ Aktivitas 2.1 (KKTP 2.1):</b>', 'activity'))
    story.append(p('Tentukan jumlah AP pada bilangan berikut:', 'concept'))
    story.append(ListFlowable([
        ListItem(p('12,30 → ___ AP', 'concept')),
        ListItem(p('0,0050 → ___ AP', 'concept')),
        ListItem(p('1001 → ___ AP', 'concept')),
        ListItem(p('Hitung: 12,3 + 5,25 = ___ (gunakan aturan AP)', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.3*cm))

    # 2.2 Notasi Ilmiah → KKTP 2.2
    story.append(p('<b>2.2. Notasi Ilmiah (KKTP 2.2)</b>', 'h2'))
    story.append(p('Notasi ilmiah adalah cara penulisan bilangan dalam bentuk $a \\times 10^n$, dengan $1 \\le a < 10$ dan $n$ bilangan bulat.', 'concept'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 2.2 - Unistruktural):</b>', 'kktp_marker'))
    story.append(p('"Tulis 150.000.000 km dalam notasi ilmiah!" → $1,5 \\times 10^8$ km', 'example'))
    story.append(p('"Tulis $3,4 \\times 10^{-7}$ m dalam notasi biasa!" → 0,00000034 m', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>✔ Aktivitas 2.2 (KKTP 2.2):</b>', 'activity'))
    story.append(p('Ubahlah ke notasi ilmiah:', 'concept'))
    story.append(ListFlowable([
        ListItem(p('Massa bumi: 5.970.000.000.000.000.000.000.000 kg', 'concept')),
        ListItem(p('Diameter atom: 0,0000000001 m', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.3*cm))

    # 2.3 Prefiks SI dan Konversi → KKTP 2.3
    story.append(p('<b>2.3. Prefiks SI dan Konversi Satuan (KKTP 2.3)</b>', 'h2'))
    story.append(p('Prefiks adalah awalan yang diletakkan di depan satuan untuk menunjukkan kelipatan dari satuan tersebut.', 'concept'))
    
    data_pref = [
        [p('<b>Prefiks</b>','table_h'), p('<b>Simbol</b>','table_h'), p('<b>Faktor</b>','table_h')],
        [p('Mega','table_b'), p('M','table_b_center'), p('10⁶','table_b_center')],
        [p('Kilo','table_b'), p('k','table_b_center'), p('10³','table_b_center')],
        [p('Centi','table_b'), p('c','table_b_center'), p('10⁻²','table_b_center')],
        [p('Mili','table_b'), p('m','table_b_center'), p('10⁻³','table_b_center')],
        [p('Mikro','table_b'), p('µ','table_b_center'), p('10⁻⁶','table_b_center')],
        [p('Nano','table_b'), p('n','table_b_center'), p('10⁻⁹','table_b_center')],
    ]
    t3 = Table(data_pref, colWidths=[W*0.2, W*0.2, W*0.2])
    t3.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('ALIGN',(0,0),(-1,0),'CENTER'),
        ('BOTTOMPADDING',(0,0),(-1,-1),3), ('TOPPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t3)
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 2.3):</b>', 'kktp_marker'))
    story.append(p('Konversikan 250 GW ke MW! → 1 GW = 10³ MW, jadi 250 GW = 250.000 MW', 'example'))
    story.append(p('Konversikan 5 km ke m! → 5 × 1000 = 5.000 m', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>✔ Aktivitas 2.3 (KKTP 2.3):</b>', 'activity'))
    story.append(p('Lakukan konversi berikut:', 'concept'))
    story.append(ListFlowable([
        ListItem(p('2,5 mm = ___ m', 'concept')),
        ListItem(p('3,6 km/jam = ___ m/s', 'concept')),
        ListItem(p('500 MW = ___ GW', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(PageBreak())

    # 2.4 Homogenitas Dimensi → KKTP 2.4
    story.append(p('<b>2.4. Prinsip Homogenitas Dimensi (KKTP 2.4)</b>', 'h2'))
    story.append(p('Prinsip homogenitas dimensi menyatakan bahwa setiap suku dalam persamaan fisika harus memiliki dimensi yang sama. Ini adalah alat untuk memeriksa kebenaran rumus.', 'concept'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 2.4 - Relasional):</b>', 'kktp_marker'))
    story.append(p('"Buktikan bahwa rumus Ek = ½ mv² konsisten secara dimensi!"', 'example'))
    story.append(p('→ Ruas kiri: Ek (energi) = [M][L]²[T]⁻². Ruas kanan: m ([M]) × v² ([L]²[T]⁻²) = [M][L]²[T]⁻². Kedua ruas sama dimensinya → RUMUS KONSISTEN!', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>✔ Aktivitas 2.4 (KKTP 2.4):</b>', 'activity'))
    story.append(p('Periksa konsistensi dimensi rumus berikut:', 'concept'))
    story.append(ListFlowable([
        ListItem(p('$F = m \\cdot a$ (gaya = massa × percepatan)', 'concept')),
        ListItem(p('$s = v_0 t + \\frac{1}{2} a t^2$ (jarak tempuh GLBB)', 'concept')),
        ListItem(p('$T = 2\\pi \\sqrt{\\frac{L}{g}}$ (periode bandul). Gunakan [L] untuk panjang, [L][T]⁻² untuk g.', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 2.4 - Extended Abstract):</b>', 'kktp_marker'))
    story.append(p('"Suatu besaran memiliki dimensi [M][L][T]⁻². Tentukan satuan SI-nya dan berikan contoh!"', 'example'))
    story.append(p('→ Satuan SI: kg·m·s⁻² = Newton (N). Contoh: Gaya, Berat.', 'example'))
    story.append(PageBreak())

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BAGIAN 3: PENGUKURAN DAN ANALISIS DATA (TP3)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    story.append(p('<b>BAGIAN 3: PENGUKURAN DAN ANALISIS DATA</b>', 'h1'))
    story.append(p('TP3: Peserta didik dapat merancang & melakukan pengukuran sederhana, mengolah data, dan menganalisis konsistensi dimensi.', 'body', fontName='Helvetica-Bold', textColor=MID))
    story.append(Spacer(1,0.3*cm))

    # 3.1 Alat Ukur dan Ketidakpastian → KKTP 3.1
    story.append(p('<b>3.1. Alat Ukur dan Ketidakpastian (KKTP 3.1)</b>', 'h2'))
    story.append(p('Setiap alat ukur memiliki skala terkecil (ST). Ketidakpastian mutlak pengukuran tunggal adalah ½ × ST.', 'concept'))
    
    data_alat = [
        [p('<b>Alat Ukur</b>','table_h'), p('<b>Skala Terkecil</b>','table_h'), p('<b>Ketidakpastian Mutlak</b>','table_h')],
        [p('Penggaris','table_b'), p('1 mm','table_b_center'), p('0,5 mm','table_b_center')],
        [p('Jangka Sorong','table_b'), p('0,1 mm','table_b_center'), p('0,05 mm','table_b_center')],
        [p('Mikrometer Sekrup','table_b'), p('0,01 mm','table_b_center'), p('0,005 mm','table_b_center')],
        [p('Stopwatch','table_b'), p('0,1 s','table_b_center'), p('0,05 s','table_b_center')],
    ]
    t4 = Table(data_alat, colWidths=[W*0.3, W*0.3, W*0.3])
    t4.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('ALIGN',(0,0),(-1,0),'CENTER'),
        ('BOTTOMPADDING',(0,0),(-1,-1),3), ('TOPPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t4)
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 3.1 - Unistruktural):</b>', 'kktp_marker'))
    story.append(p('"Berapa ketidakpastian mutlak jangka sorong?" → ST = 0,1 mm, ketidakpastian = ½ × 0,1 mm = 0,05 mm', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>✔ Aktivitas 3.1 (KKTP 3.1):</b>', 'activity'))
    story.append(p('Tentukan ketidakpastian mutlak dari alat ukur berikut:', 'concept'))
    story.append(ListFlowable([
        ListItem(p('Penggaris dengan skala terkecil 1 mm', 'concept')),
        ListItem(p('Mikrometer sekrup', 'concept')),
        ListItem(p('Stopwatch digital dengan skala 0,01 s', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.3*cm))

    # 3.2 Pengolahan Data → KKTP 3.2
    story.append(p('<b>3.2. Pengolahan Data Pengukuran (KKTP 3.2)</b>', 'h2'))
    story.append(p('Untuk $N$ kali pengukuran:', 'concept'))
    story.append(ListFlowable([
        ListItem(p('Rata-rata: $\\bar{x} = \\frac{\\sum x_i}{N}$', 'concept')),
        ListItem(p('Ketidakpastian mutlak: $\\Delta x = \\frac{|x_{max} - x_{min}|}{2}$', 'concept')),
        ListItem(p('Ketidakpastian relatif: $\\frac{\\Delta x}{\\bar{x}} \\times 100\\%$', 'concept')),
        ListItem(p('Hasil pengukuran: $x = (\\bar{x} \\pm \\Delta x)$ satuan', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 3.2 - Multistruktural):</b>', 'kktp_marker'))
    story.append(p('"Benda diukur 3 kali: 12,3 cm; 12,5 cm; 12,4 cm. Hitung rata-rata!"', 'example'))
    story.append(p('→ Rata-rata = (12,3 + 12,5 + 12,4)/3 = 37,2/3 = 12,4 cm', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 3.2 - Relasional):</b>', 'kktp_marker'))
    story.append(p('"Data massa: 20,4 g; 20,2 g; 20,5 g. Hitung rata-rata, Δx, dan Δx relatif!"', 'example'))
    story.append(p('→ Rata-rata = 20,37 g; Δx = (20,5 - 20,2)/2 = 0,15 g; Hasil = (20,4 ± 0,2) g', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>✔ Aktivitas 3.2 (KKTP 3.2):</b>', 'activity'))
    story.append(p('Lima kali pengukuran diameter kelereng: 1,52 cm; 1,54 cm; 1,51 cm; 1,53 cm; 1,55 cm.', 'concept'))
    story.append(ListFlowable([
        ListItem(p('Hitung rata-rata diameter!', 'concept')),
        ListItem(p('Tentukan ketidakpastian mutlak!', 'concept')),
        ListItem(p('Nyatakan hasil pengukuran dengan benar!', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(PageBreak())

    # 3.3 Analisis Dimensi dalam Pemecahan Masalah → KKTP 3.3
    story.append(p('<b>3.3. Analisis Dimensi dalam Pemecahan Masalah (KKTP 3.3)</b>', 'h2'))
    story.append(p('Analisis dimensi digunakan untuk:', 'concept'))
    story.append(ListFlowable([
        ListItem(p('Memeriksa kebenaran rumus (prinsip homogenitas).', 'concept')),
        ListItem(p('Menentukan satuan/dimensi suatu konstanta dalam rumus.', 'concept')),
        ListItem(p('Menurunkan hubungan antar besaran jika belum diketahui rumusnya.', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 3.3 - Relasional):</b>', 'kktp_marker'))
    story.append(p('"Rumus F = k·x, dengan F = gaya (N) dan x = panjang (m). Tentukan dimensi dan satuan SI dari k!"', 'example'))
    story.append(p('→ [F] = [M][L][T]⁻², [x] = [L]. Maka [k] = [F]/[x] = [M][L][T]⁻²/[L] = [M][T]⁻²', 'example'))
    story.append(p('Satuan k = kg·s⁻² (atau N/m)', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>▶ Contoh (KKTP 3.3 - Extended Abstract):</b>', 'kktp_marker'))
    story.append(p('"Tentukan k dari rumus T = 2π √(m/k). T = (1,25 ± 0,05) s, m = (0,500 ± 0,001) kg."', 'example'))
    story.append(p('→ k = 4π²·m/T² = 4π² × 0,500/1,25² = ... kg·s⁻². (Kerjakan secara lengkap di latihan!)', 'example'))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>✔ Aktivitas 3.3 (KKTP 3.3):</b>', 'activity'))
    story.append(ListFlowable([
        ListItem(p('Rumus periode bandul T = 2π √(L/g). L = panjang (m), g = percepatan gravitasi. Buktikan rumus ini konsisten secara dimensi!', 'concept')),
        ListItem(p('Jika diketahui E = ½ kx² dengan E = energi (J) dan x = panjang (m), tentukan dimensi dan satuan k!', 'concept')),
        ListItem(p('Rancang percobaan sederhana untuk mengukur g (percepatan gravitasi) menggunakan bandul sederhana. Identifikasi sumber ketidakpastian!', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.3*cm))

    story.append(p('<b>📝 Ringkasan Akhir Materi</b>', 'h1'))
    story.append(p('Setelah mempelajari materi ini, pastikan kamu dapat:', 'body'))
    story.append(Spacer(1,0.2*cm))
    story.append(ListFlowable([
        ListItem(p('<b>TP1:</b> Menyebutkan 7 besaran pokok & mengenali besaran turunan. (KKTP 1.1-1.2)', 'concept')),
        ListItem(p('<b>TP2:</b> Menerapkan AP, notasi ilmiah, konversi prefiks, dan homogenitas dimensi. (KKTP 2.1-2.4)', 'concept')),
        ListItem(p('<b>TP3:</b> Mengukur, mengolah data, menganalisis dimensi, dan melaporkan hasil. (KKTP 3.1-3.3)', 'concept')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1,0.5*cm))
    story.append(p('"Fisika bukanlah kumpulan rumus — fisika adalah cara kita membaca dan memahami bahasa alam semesta melalui pengukuran."', 'body', alignment=1, fontName='Helvetica-Oblique', textColor=GRAY))

    doc.build(story, onFirstPage=footer, onLaterPages=footer)

build_pdf()
