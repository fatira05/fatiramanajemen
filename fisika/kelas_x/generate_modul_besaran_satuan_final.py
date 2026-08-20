#!/usr/bin/env python3
"""
Modul Ajar Fisika Kelas X: Besaran dan Satuan
Terintegrasi dengan CP 2025 dan Pendekatan Pembelajaran Mendalam
Disusun sesuai permintaan lengkap dari Pak Bos.
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle, ListStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, ListFlowable, ListItem
from pathlib import Path

# Styles & Constants
DARK = HexColor('#12324A'); MID = HexColor('#2D5B7A'); TEAL = HexColor('#4C86B8'); LIGHT = HexColor('#EAF3F8')
OUT = Path('/home/ubuntu/materi_fisika/kelas_x/Modul_Ajar_Besaran_Satuan_CP2025_Final.pdf')

def get_st():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t', ss['Title'], fontName='Helvetica-Bold', fontSize=18, textColor=DARK, alignment=1, spaceAfter=0.5*cm),
        'subtitle': ParagraphStyle('st', ss['Normal'], fontName='Helvetica-Bold', fontSize=12, textColor=MID, alignment=1, spaceAfter=0.8*cm),
        'h1': ParagraphStyle('h1', ss['Heading1'], fontName='Helvetica-Bold', fontSize=14, textColor=DARK, spaceBefore=0.8*cm, spaceAfter=0.4*cm),
        'h2': ParagraphStyle('h2', ss['Heading2'], fontName='Helvetica-Bold', fontSize=12, textColor=TEAL, spaceBefore=0.6*cm, spaceAfter=0.3*cm),
        'h3': ParagraphStyle('h3', ss['Heading3'], fontName='Helvetica-Bold', fontSize=10, textColor=DARK, spaceBefore=0.4*cm, spaceAfter=0.2*cm),
        'body': ParagraphStyle('b', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), spaceAfter=0.2*cm),
        'list_item': ParagraphStyle('li', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), leftIndent=0.5*cm, spaceAfter=0.1*cm),
        'table_h': ParagraphStyle('th', ss['Normal'], fontName='Helvetica-Bold', fontSize=9, leading=11, textColor=white, alignment=1),
        'table_b': ParagraphStyle('tb', ss['Normal'], fontName='Helvetica', fontSize=9, leading=11, textColor=HexColor('#243238'), alignment=0),
        'table_b_center': ParagraphStyle('tbc', ss['Normal'], fontName='Helvetica', fontSize=9, leading=11, textColor=HexColor('#243238'), alignment=1),
        'footnote': ParagraphStyle('fn', ss['Normal'], fontName='Helvetica-Oblique', fontSize=8, leading=10, textColor=HexColor('#666666'), spaceBefore=0.5*cm),
        'cp_text': ParagraphStyle('cp_tx', ss['Normal'], fontName='Helvetica-Oblique', fontSize=9, leading=12, textColor=HexColor('#555555'), backColor=LIGHT, spaceBefore=0.2*cm, spaceAfter=0.2*cm, borderPadding=5),
        'kktp_item': ParagraphStyle('ki', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), leftIndent=0.7*cm, firstLineIndent=-0.7*cm, spaceAfter=0.1*cm),
        'solo_level': ParagraphStyle('sl', ss['Normal'], fontName='Helvetica-Bold', fontSize=10, leading=13, textColor=DARK, spaceBefore=0.3*cm, spaceAfter=0.1*cm),
        'solo_desc': ParagraphStyle('sd', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=12, textColor=HexColor('#333333'), leftIndent=0.5*cm, spaceAfter=0.1*cm),
        'activity_label': ParagraphStyle('al', ss['Normal'], fontName='Helvetica-Bold', fontSize=10, leading=14, textColor=TEAL, spaceBefore=0.4*cm, spaceAfter=0.1*cm),
        'activity_desc': ParagraphStyle('ad', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), leftIndent=0.5*cm, spaceAfter=0.1*cm),
    }
ST = get_st()

# Define ListStyle
MY_LIST_STYLE = ListStyle('my_list_style',
                          bulletType='bullet',
                          bulletColor=HexColor('#243238'),
                          bulletFontName='Helvetica',
                          bulletFontSize=10,
                          bulletIndent=0.5*cm,
                          leftIndent=1.0*cm,
                          rightIndent=0,
                          spaceBefore=0.1*cm,
                          spaceAfter=0.1*cm,
                          leading=14)

def p(text, style_name='body', **kwargs):
    style = ParagraphStyle(name=style_name, parent=ST[style_name])
    for key, value in kwargs.items():
        setattr(style, key, value)
    return Paragraph(text, style)

def build_pdf():
    LM = 1.5*cm; RM = 1.5*cm; TM = 2*cm; BM = 2*cm
    PW, PH = A4; UW = PW - LM - RM
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM)
    story = []
    
    # --- Cover Page ---
    story.append(p('<b>MODUL AJAR</b>', 'title'))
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

    # --- 1. Informasi Umum ---
    story.append(p('<b>1. Informasi Umum</b>', 'h1'))
    story.append(Spacer(1, 0.2*cm))
    info_data = [
        ['Nama Sekolah', 'SMAN 1 SINGKEP SELATAN'],
        ['Mata Pelajaran', 'Fisika'],
        ['Fase / Kelas', 'E / X'],
        ['Elemen', 'Pengukuran dan Karakteristik Benda'],
        ['Topik', 'Besaran, Satuan, Dimensi, Angka Penting, Notasi Ilmiah, Konversi Satuan'],
        ['Alokasi Waktu', '3 Pertemuan (6 JP @45 menit)'],
        ['Model Pembelajaran', 'Discovery Learning, Project-Based Learning (sederhana)'],
        ['Pendekatan Pembelajaran', 'Mindfulness, Joyful, Meaningful (Deep Learning)'],
    ]
    info_table_rows = []
    for row in info_data:
        info_table_rows.append([p(row[0], 'body', fontName='Helvetica-Bold'), p(': '+row[1], 'body')])
    
    info_table = Table(info_table_rows, colWidths=[UW*0.35, UW*0.65])
    info_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.25, LIGHT),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 0.5*cm))

    # Profil Lulusan
    story.append(p('<b>Profil Lulusan</b>', 'h2'))
    story.append(p('Melalui pembelajaran ini, peserta didik diharapkan memiliki profil lulusan yang mencerminkan: kritis dalam bernalar ilmiah, kreatif dalam memecahkan masalah, kolaboratif dalam kerja kelompok, serta mandiri dalam mengelola pembelajaran.', 'body'))
    story.append(PageBreak())

    # --- 2. Capaian Pembelajaran (CP 2025) & Integrasi ---
    story.append(p('<b>2. Capaian Pembelajaran (CP 2025) & Integrasi</b>', 'h1'))
    story.append(p('Berdasarkan Keputusan Kepala BSKAP Nomor 046/H/KR/2025 tentang Capaian Pembelajaran, materi Besaran dan Satuan ini diintegrasikan dengan Fase E (Kelas X) Ilmu Pengetahuan Alam (IPA).', 'body'))
    story.append(Spacer(1, 0.2*cm))

    story.append(p('<b>Kutipan CP IPA Fase E:</b>', 'h2'))
    cp_ipa_fase_e = """
    Pada akhir Fase E, murid mampu menggunakan sistem pengukuran dalam kerja ilmiah; mengembangkan pengetahuan dan pemahaman konsep di dalam IPA sehingga dapat berkontribusi dalam menyelesaikan permasalahan yang berkaitan dengan dirinya dan lingkungan di sekitarnya dalam perspektif global. Keterampilan proses dilatihkan meliputi mengamati, mempertanyakan dan memprediksi, merencanakan dan melakukan penyelidikan, memproses, menganalisis data dan informasi, mengevaluasi dan refleksi, serta mengomunikasikan hasil.
    """
    story.append(p(cp_ipa_fase_e.strip(), 'cp_text', spaceAfter=0.5*cm))

    story.append(p('<b>Integrasi CP & Pembelajaran Mendalam:</b>', 'h2'))
    story.append(p('Pembelajaran Besaran dan Satuan ini dirancang untuk mencapai CP di atas dengan pendekatan pembelajaran mendalam, yaitu:', 'body'))
    list_integrasi = [
        '<b>Rigoritas Konseptual:</b> Pengenalan besaran dan satuan tidak hanya hafal rumus, tapi memahami filosofi di baliknya.',
        '<b>Transfer Pengetahuan:</b> Mampu mengaplikasikan konsep pengukuran, dimensi, dan angka penting pada berbagai fenomena atau masalah baru.',
        '<b>Keterampilan Proses:</b> Melalui praktikum sederhana dan analisis data, peserta didik melatih kemampuan mengamati, mengukur, menganalisis, dan mengomunikasikan.',
        '<b>Refleksi & Metakognisi:</b> Membiasakan peserta didik merefleksikan proses belajarnya dan mengaitkan konsep dengan kehidupan sehari-hari.',
        '<b>Mindful, Joyful, Meaningful:</b> Menjadikan pembelajaran relevan, menyenangkan, dan membangkitkan rasa ingin tahu ilmiah.'
    ]
    story.append(ListFlowable([ListItem(p(r, 'list_item')) for r in list_integrasi], style=MY_LIST_STYLE))
    story.append(PageBreak())

    # --- 3. Tujuan Pembelajaran (TP) & KKTP ---
    story.append(p('<b>3. Tujuan Pembelajaran (TP) & KKTP</b>', 'h1'))
    story.append(p('Berikut adalah Tujuan Pembelajaran (TP) yang ingin dicapai dan Kriteria Ketercapaian Tujuan Pembelajaran (KKTP) yang dirumuskan berbasis Taksonomi SOLO.', 'body'))
    story.append(Spacer(1, 0.3*cm))

    tp_data = [
        {'tp': 'TP1 (Mengidentifikasi): Peserta didik dapat mengidentifikasi besaran pokok dan turunan, simbol, dimensi, serta satuan SI.',
         'kktp': [
             '1.1 Menyebutkan 7 besaran pokok beserta satuan SI dan simbolnya.',
             '1.2 Mengklasifikasikan minimal 5 contoh besaran turunan (misalnya: kecepatan, percepatan, gaya, energi, tekanan) beserta satuan SI dan dimensinya.'
         ]},
        {'tp': 'TP2 (Menjelaskan): Peserta didik dapat menjelaskan hubungan dimensi, aturan angka penting, notasi ilmiah, dan prefiks SI.',
         'kktp': [
             '2.1 Menjelaskan aturan angka penting dan menerapkannya pada operasi hitung (penjumlahan/pengurangan dan perkalian/pembagian) dengan benar.',
             '2.2 Menjelaskan konsep notasi ilmiah dan menggunakannya untuk mengubah bilangan besar/kecil.',
             '2.3 Menjelaskan fungsi prefiks SI dan melakukan konversi satuan antar prefiks.',
             '2.4 Menjelaskan prinsip homogenitas dimensi dalam suatu persamaan fisika.'
         ]},
        {'tp': 'TP3 (Menganalisis): Peserta didik dapat merancang & melakukan pengukuran sederhana, mengolah data, dan menganalisis konsistensi dimensi.',
         'kktp': [
             '3.1 Merancang dan melakukan percobaan pengukuran panjang (misal: dengan jangka sorong atau mikrometer sekrup) atau waktu (misal: dengan stopwatch), termasuk menentukan ketidakpastian pengukuran.',
             '3.2 Mengolah data hasil pengukuran (menghitung rata-rata dan ketidakpastian relatif).',
             '3.3 Menggunakan analisis dimensi untuk memverifikasi konsistensi rumus fisika dan menyelesaikan soal aplikasi (misal: menentukan dimensi konstanta pada rumus tertentu).'
         ]},
    ]
    
    for item in tp_data:
        story.append(p(f'<b>{item["tp"]}</b>', 'h3'))
        story.append(p('<b>KKTP:</b>', 'body', fontName='Helvetica-Bold'))
        for kktp_item in item['kktp']:
            story.append(p(f'• {kktp_item}', 'kktp_item'))
        story.append(Spacer(1, 0.4*cm))
    story.append(PageBreak())

    # --- 4. Materi Inti: Besaran dan Satuan ---
    story.append(p('<b>4. Materi Inti: Besaran dan Satuan (Pembelajaran Mendalam)</b>', 'h1'))
    story.append(p('Konsep ini adalah fondasi utama fisika. Memahaminya secara mendalam akan memudahkan kita menjelajahi bab-bab fisika lainnya.', 'body'))
    
    # 4.1 Besaran Pokok
    story.append(p('<b>4.1. Besaran Pokok dalam Sistem Internasional (SI)</b>', 'h2'))
    story.append(p('Besaran pokok adalah "abjad" fisika, yang satuannya didefinisikan secara independen dan menjadi dasar untuk semua besaran lain. Ada 7 besaran pokok:', 'body'))
    
    data_pokok = [
        [p('<b>Besaran</b>', 'table_h'), p('<b>Simbol</b>', 'table_h'), p('<b>Dimensi</b>', 'table_h'), p('<b>Satuan SI</b>', 'table_h'), p('<b>Simbol Satuan</b>', 'table_h')],
        [p('Panjang', 'table_b'), p('l, x, r', 'table_b_center'), p('[L]', 'table_b_center'), p('meter', 'table_b'), p('m', 'table_b_center')],
        [p('Massa', 'table_b'), p('m', 'table_b_center'), p('[M]', 'table_b_center'), p('kilogram', 'table_b'), p('kg', 'table_b_center')],
        [p('Waktu', 'table_b'), p('t', 'table_b_center'), p('[T]', 'table_b_center'), p('sekon', 'table_b'), p('s', 'table_b_center')],
        [p('Suhu Termodinamika', 'table_b'), p('T', 'table_b_center'), p('[Θ]', 'table_b_center'), p('kelvin', 'table_b'), p('K', 'table_b_center')],
        [p('Kuat Arus Listrik', 'table_b'), p('I', 'table_b_center'), p('[I]', 'table_b_center'), p('ampere', 'table_b'), p('A', 'table_b_center')],
        [p('Jumlah Zat', 'table_b'), p('n', 'table_b_center'), p('[N]', 'table_b_center'), p('mol', 'table_b'), p('mol', 'table_b_center')],
        [p('Intensitas Cahaya', 'table_b'), p('I<sub>v</sub>', 'table_b_center'), p('[J]', 'table_b_center'), p('kandela', 'table_b'), p('cd', 'table_b_center')],
    ]
    table_pokok = Table(data_pokok, colWidths=[UW*0.18, UW*0.12, UW*0.12, UW*0.28, UW*0.12])
    table_pokok.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DARK),
        ('GRID', (0,0), (-1,-1), 0.5, MID),
        ('BOX', (0,0), (-1,-1), 0.5, MID),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('ALIGN', (0,1), (0,-1), 'LEFT'), # Align 'Besaran' to left
        ('LEFTPADDING', (0,1), (0,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4), ('TOPPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(table_pokok)
    story.append(Spacer(1, 0.5*cm))

    # 4.2 Besaran Turunan
    story.append(p('<b>4.2. Besaran Turunan</b>', 'h2'))
    story.append(p('Besaran turunan adalah "kata-kata" dalam bahasa fisika, yang dibentuk dari kombinasi besaran-besaran pokok.', 'body'))
    
    data_turunan = [
        [p('<b>Besaran Turunan</b>', 'table_h'), p('<b>Rumus</b>', 'table_h'), p('<b>Satuan SI</b>', 'table_h'), p('<b>Dimensi</b>', 'table_h')],
        [p('Luas', 'table_b'), p('Panjang × Lebar', 'table_b'), p('meter persegi', 'table_b'), p('[L]<sup>2</sup>', 'table_b_center')],
        [p('Volume', 'table_b'), p('Panjang × Lebar × Tinggi', 'table_b'), p('meter kubik', 'table_b'), p('[L]<sup>3</sup>', 'table_b_center')],
        [p('Kecepatan', 'table_b'), p('Perpindahan / Waktu', 'table_b'), p('meter/sekon', 'table_b'), p('[L][T]<sup>-1</sup>', 'table_b_center')],
        [p('Percepatan', 'table_b'), p('Kecepatan / Waktu', 'table_b'), p('meter/sekon persegi', 'table_b'), p('[L][T]<sup>-2</sup>', 'table_b_center')],
        [p('Gaya', 'table_b'), p('Massa × Percepatan', 'table_b'), p('newton', 'table_b'), p('[M][L][T]<sup>-2</sup>', 'table_b_center')],
        [p('Energi / Usaha', 'table_b'), p('Gaya × Perpindahan', 'table_b'), p('joule', 'table_b'), p('[M][L]<sup>2</sup>[T]<sup>-2</sup>', 'table_b_center')],
        [p('Daya', 'table_b'), p('Energi / Waktu', 'table_b'), p('watt', 'table_b'), p('[M][L]<sup>2</sup>[T]<sup>-3</sup>', 'table_b_center')],
    ]
    table_turunan = Table(data_turunan, colWidths=[UW*0.2, UW*0.25, UW*0.25, UW*0.2])
    table_turunan.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DARK),
        ('GRID', (0,0), (-1,-1), 0.5, MID),
        ('BOX', (0,0), (-1,-1), 0.5, MID),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('ALIGN', (0,1), (0,-1), 'LEFT'),
        ('LEFTPADDING', (0,1), (0,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4), ('TOPPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(table_turunan)
    story.append(PageBreak())

    # 4.3 Logika Dimensi
    story.append(p('<b>4.3. Logika Dimensi (Analisis Konseptual)</b>', 'h2'))
    story.append(p('Analisis dimensi adalah alat "deteksi kebenaran" rumus. Setiap suku dalam persamaan fisika harus memiliki dimensi yang sama. Ini adalah prinsip homogenitas dimensi.', 'body'))
    story.append(p('<b>Contoh:</b> Apakah rumus $X = v \\cdot t^2$ benar untuk jarak?', 'body'))
    story.append(ListFlowable([
        ListItem(p('Dimensi $X$ = [L]', 'list_item')),
        ListItem(p('Dimensi $v \\cdot t^2$ = ([L][T]<sup>-1</sup>) × [T]<sup>2</sup> = [L][T]', 'list_item')),
        ListItem(p('Karena [L] ≠ [L][T], maka rumus tersebut <b>tidak konsisten</b> secara dimensi. Artinya, rumus itu pasti salah!', 'list_item', textColor=HexColor('#FF0000'))),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1, 0.5*cm))

    # 4.4 Notasi Ilmiah dan Angka Penting
    story.append(p('<b>4.4. Notasi Ilmiah dan Angka Penting (Representasi Akurat)</b>', 'h2'))
    story.append(p('Untuk merepresentasikan angka yang sangat besar atau sangat kecil secara akurat dan menunjukkan tingkat kepercayaan pengukuran.', 'body'))
    
    story.append(p('<b>Notasi Ilmiah:</b> $a \\times 10^n$, di mana $1 \\le a < 10$.', 'body'))
    story.append(ListFlowable([
        ListItem(p('Jarak Bumi-Matahari: 150.000.000.000 m = $1.5 \\times 10^{11}$ m', 'list_item')),
        ListItem(p('Massa elektron: $9.11 \\times 10^{-31}$ kg', 'list_item')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1, 0.2*cm))
    
    story.append(p('<b>Angka Penting:</b> Angka hasil pengukuran yang pasti + satu taksiran. Menunjukkan presisi.', 'body'))
    story.append(ListFlowable([
        ListItem(p('Semua angka bukan nol adalah AP. (e.g., 123.45 memiliki 5 AP)', 'list_item')),
        ListItem(p('Angka nol di antara angka bukan nol adalah AP. (e.g., 2005 memiliki 4 AP)', 'list_item')),
        ListItem(p('Angka nol di belakang koma desimal dan didahului angka bukan nol adalah AP. (e.g., 2.500 memiliki 4 AP)', 'list_item')),
        ListItem(p('Angka nol di depan angka bukan nol (sebelum koma) BUKAN AP. (e.g., 0.0025 memiliki 2 AP)', 'list_item')),
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1, 0.2*cm))

    # 4.5 Konversi Satuan
    story.append(p('<b>4.5. Konversi Satuan (Alat Komunikasi Fisika)</b>', 'h2'))
    story.append(p('Mengubah satuan agar semua "berbicara bahasa yang sama" dalam perhitungan. Gunakan prefiks SI atau faktor konversi.', 'body'))
    
    data_prefiks = [
        [p('<b>Prefiks</b>', 'table_h'), p('<b>Simbol</b>', 'table_h'), p('<b>Faktor</b>', 'table_h')],
        [p('Mega', 'table_b'), p('M', 'table_b_center'), p('10<sup>6</sup>', 'table_b_center')],
        [p('Kilo', 'table_b'), p('k', 'table_b_center'), p('10<sup>3</sup>', 'table_b_center')],
        [p('Centi', 'table_b'), p('c', 'table_b_center'), p('10<sup>-2</sup>', 'table_b_center')],
        [p('Mili', 'table_b'), p('m', 'table_b_center'), p('10<sup>-3</sup>', 'table_b_center')],
        [p('Mikro', 'table_b'), p('µ', 'table_b_center'), p('10<sup>-6</sup>', 'table_b_center')],
    ]
    table_prefiks = Table(data_prefiks, colWidths=[UW*0.15, UW*0.1, UW*0.15])
    table_prefiks.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,0), DARK), ('GRID', (0,0), (-1,-1), 0.5, MID), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'), ('ALIGN', (0,0), (-1,0), 'CENTER'), ('BOTTOMPADDING', (0,0), (-1,-1), 2), ('TOPPADDING', (0,0), (-1,-1), 2)]))
    story.append(table_prefiks)
    story.append(Spacer(1, 0.2*cm))

    story.append(p('<b>Contoh Konversi:</b> Ubah 72 km/jam menjadi m/s.', 'body'))
    story.append(p('$72 \\frac{\\text{km}}{\\text{jam}} \\times \\frac{1000\\text{ m}}{1\\text{ km}} \\times \\frac{1\\text{ jam}}{3600\\text{ s}} = 20 \\frac{\\text{m}}{\\text{s}}$', 'body'))
    story.append(PageBreak())

    # --- 5. Kegiatan Pembelajaran (Mindful, Joyful, Meaningful) ---
    story.append(p('<b>5. Kegiatan Pembelajaran (Deep Learning Approach)</b>', 'h1'))
    story.append(p('Pembelajaran dibagi menjadi 3 pertemuan, masing-masing dengan fokus dan aktivitas yang berbeda, dirancang untuk membangun pemahaman bertahap dan mendalam.', 'body'))
    
    # Pertemuan 1
    story.append(p('<b>Pertemuan 1 (2 JP): Pengenalan Besaran & Satuan Pokok</b>', 'h2'))
    story.append(p('<b>Tujuan:</b> Peserta didik dapat mengidentifikasi besaran pokok dan turunan, simbol, dimensi, dan satuan SI.', 'body'))
    story.append(p('<b>Kegiatan Guru:</b>', 'activity_label'))
    list_guru_1 = [
        'Memulai dengan "mindful moment": meminta peserta didik mengamati lingkungan sekitar dan memikirkan apa saja yang bisa diukur.',
        'Memantik diskusi: "Mengapa kita perlu satuan baku? Apa jadinya kalau setiap orang punya satuan sendiri?"',
        'Menjelaskan konsep besaran pokok dan turunan dengan analogi sederhana (abjad & kata).',
        'Memfasilitasi diskusi kelompok tentang tabel besaran pokok & turunan.',
        'Memberi umpan balik formatif atas identifikasi peserta didik.'
    ]
    story.append(ListFlowable([ListItem(p(r, 'activity_desc')) for r in list_guru_1], style=MY_LIST_STYLE))
    story.append(p('<b>Kegiatan Siswa:</b>', 'activity_label'))
    list_siswa_1 = [
        'Melakukan pengamatan awal dan berpartisipasi dalam diskusi pemantik.',
        'Mencatat dan memahami tabel besaran pokok dan turunan.',
        'Secara berkelompok mengidentifikasi 5 benda di sekitar, dan menentukan besaran pokok/turunan yang terkait serta satuannya.',
        'Melengkapi LKPD tentang identifikasi besaran dan satuan.'
    ]
    story.append(ListFlowable([ListItem(p(r, 'activity_desc')) for r in list_siswa_1], style=MY_LIST_STYLE))
    story.append(Spacer(1, 0.5*cm))

    # Pertemuan 2
    story.append(p('<b>Pertemuan 2 (2 JP): Analisis Dimensi, Notasi Ilmiah, Angka Penting</b>', 'h2'))
    story.append(p('<b>Tujuan:</b> Peserta didik dapat menjelaskan hubungan dimensi, aturan angka penting, notasi ilmiah, dan prefiks SI.', 'body'))
    story.append(p('<b>Kegiatan Guru:</b>', 'activity_label'))
    list_guru_2 = [
        'Memantik pertanyaan: "Apakah semua rumus itu pasti benar? Bagaimana kita mengeceknya tanpa menghitung?" (Memperkenalkan Logika Dimensi).',
        'Menjelaskan konsep notasi ilmiah (pentingnya angka besar/kecil di alam semesta) dan aturan angka penting.',
        'Melakukan demonstrasi singkat pembulatan angka penting.',
        'Memandu latihan konversi satuan menggunakan prefiks SI.',
        'Memberi umpan balik (Joyful: "Yuk, kita jadi detektif rumus fisika!").'
    ]
    story.append(ListFlowable([ListItem(p(r, 'activity_desc')) for r in list_guru_2], style=MY_LIST_STYLE))
    story.append(p('<b>Kegiatan Siswa:</b>', 'activity_label'))
    list_siswa_2 = [
        'Berpartisipasi aktif dalam diskusi Logika Dimensi.',
        'Melakukan latihan analisis dimensi pada beberapa rumus fisika yang diberikan.',
        'Menerapkan aturan angka penting dalam penjumlahan/pengurangan dan perkalian/pembagian di LKPD.',
        'Mengubah bilangan ke notasi ilmiah dan sebaliknya.',
        'Melakukan konversi satuan yang melibatkan prefiks (misal: µm ke cm, GW ke MW).'
    ]
    story.append(ListFlowable([ListItem(p(r, 'activity_desc')) for r in list_siswa_2], style=MY_LIST_STYLE))
    story.append(Spacer(1, 0.5*cm))

    # Pertemuan 3
    story.append(p('<b>Pertemuan 3 (2 JP): Pengukuran & Pelaporan (Project Sederhana)</b>', 'h2'))
    story.append(p('<b>Tujuan:</b> Peserta didik dapat merancang & melakukan pengukuran sederhana, mengolah data, dan menganalisis konsistensi dimensi.', 'body'))
    story.append(p('<b>Kegiatan Guru:</b>', 'activity_label'))
    list_guru_3 = [
        'Menyediakan berbagai alat ukur sederhana (penggaris, jangka sorong, mikrometer sekrup, stopwatch).',
        'Membimbing peserta didik dalam merancang prosedur pengukuran sederhana dan mengidentifikasi sumber ketidakpastian.',
        'Memfasilitasi diskusi tentang cara mengolah data pengukuran (rata-rata, ketidakpastian).',
        'Memberi umpan balik pada laporan mini yang dibuat peserta didik (Meaningful: "Sains itu butuh bukti!").'
    ]
    story.append(ListFlowable([ListItem(p(r, 'activity_desc')) for r in list_guru_3], style=MY_LIST_STYLE))
    story.append(p('<b>Kegiatan Siswa:</b>', 'activity_label'))
    list_siswa_3 = [
        'Secara berkelompok merancang dan melakukan pengukuran besaran panjang atau waktu pada objek yang berbeda.',
        'Mencatat data hasil pengukuran, menghitung rata-rata dan ketidakpastian.',
        'Membuat laporan mini yang berisi tujuan, alat/bahan, prosedur, data, dan analisis hasil pengukuran.',
        'Mengkomunikasikan hasil pengukuran dan laporan mini di depan kelas (sederhana).'
    ]
    story.append(ListFlowable([ListItem(p(r, 'activity_desc')) for r in list_siswa_3], style=MY_LIST_STYLE))
    story.append(PageBreak())

    # --- 6. Asesmen ---
    story.append(p('<b>6. Asesmen (Berbasis Taksonomi SOLO & CP 2025)</b>', 'h1'))
    story.append(p('Asesmen dilakukan secara formatif sepanjang proses pembelajaran dan sumatif di akhir unit ini untuk mengukur ketercapaian TP.', 'body'))
    
    story.append(p('<b>6.1. Pertanyaan Pemantik (Asesmen Formatif Awal)</b>', 'h2'))
    story.append(p('Digunakan di awal setiap pertemuan untuk mengaktifkan pengetahuan awal dan memancing rasa ingin tahu. Contoh:', 'body'))
    story.append(ListFlowable([
        ListItem(p('<b>Unistruktural:</b> "Sebutkan 3 besaran pokok yang kamu tahu!"')),
        ListItem(p('<b>Relasional:</b> "Mengapa analisis dimensi penting sebelum menghitung dengan rumus?"')),
        ListItem(p('<b>Extended Abstract:</b> "Jika kamu diminta merancang pesawat luar angkasa, besaran apa saja yang perlu kamu ukur dengan sangat presisi?"'))
    ], style=MY_LIST_STYLE))
    story.append(Spacer(1, 0.3*cm))

    story.append(p('<b>6.2. Asesmen Formatif (Sepanjang Pembelajaran)</b>', 'h2'))
    list_af = [
        '<b>Observasi Guru:</b> Mengamati partisipasi diskusi, keterampilan praktikum, dan kerja sama kelompok.',
        '<b>Umpan Balik Cepat:</b> Koreksi langsung pada LKPD atau diskusi.',
        '<b>Kuis Singkat:</b> Soal isian singkat atau pilihan ganda untuk cek pemahaman konsep kunci.',
        '<b>Refleksi Diri Siswa:</b> "Apa yang saya pelajari hari ini? Bagian mana yang masih membingungkan?"'
    ]
    story.append(ListFlowable([ListItem(p(r, 'list_item')) for r in list_af], style=MY_LIST_STYLE))
    story.append(Spacer(1, 0.3*cm))

    story.append(p('<b>6.3. Asesmen Sumatif (Akhir Unit)</b>', 'h2'))
    list_as = [
        '<b>Soal Latihan (LOTS & HOTS):</b> Menguji pemahaman konsep hingga kemampuan analisis dan evaluasi.',
        '<b>Laporan Proyek Pengukuran:</b> Menilai kemampuan merancang, melakukan, mengolah data, dan mengkomunikasikan hasil.',
    ]
    story.append(ListFlowable([ListItem(p(r, 'list_item')) for r in list_as], style=MY_LIST_STYLE))
    story.append(Spacer(1, 0.5*cm))

    # Rubrik Penilaian SOLO
    story.append(p('<b>6.4. Rubrik Penilaian Ketercapaian TP (Taksonomi SOLO)</b>', 'h2'))
    story.append(p('Peserta didik dinilai berdasarkan level pemahaman tertinggi yang dicapai, dengan nilai 100 saat mencapai level Relasional (Cakap) dan bonus untuk Extended Abstract (Mahir).', 'body'))
    
    rubric_data_solo = [
        [p('<b>Level SOLO</b>', 'table_h'), p('<b>Capaian</b>', 'table_h'), p('<b>Kriteria</b>', 'table_h'), p('<b>Rentang Nilai</b>', 'table_h')],
        [p('Unistruktural', 'table_b'), p('Mulai Berkembang', 'table_b'), p('Mampu menyebutkan/mengidentifikasi satu fakta atau konsep dasar (e.g., nama besaran pokok, satuan).', 'table_b'), p('0 - 55', 'table_b_center')],
        [p('Multistruktural', 'table_b'), p('Layak', 'table_b'), p('Mampu menyebutkan/menjelaskan beberapa fakta/konsep yang terpisah (e.g., beberapa besaran, melakukan konversi sederhana).', 'table_b'), p('56 - 79', 'table_b_center')],
        [p('Relasional', 'table_b'), p('Cakap', 'table_b'), p('Mampu menghubungkan beberapa konsep, melakukan analisis dimensi, menerapkan aturan AP/NI pada perhitungan. Memahami hubungan sebab-akibat.', 'table_b'), p('80 - 100', 'table_b_center')],
        [p('Extended Abstract', 'table_b'), p('Mahir', 'table_b'), p('Mampu menerapkan konsep pada situasi baru, mengevaluasi, merancang eksperimen, atau mengaitkan dengan fenomena kompleks di dunia nyata (mampu berpikir di luar konteks yang diajarkan).', 'table_b'), p('100 + Bonus', 'table_b_center')],
    ]
    rubric_table_solo = Table(rubric_data_solo, colWidths=[UW*0.15, UW*0.15, UW*0.5, UW*0.1])
    rubric_table_solo.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DARK),
        ('GRID', (0,0), (-1,-1), 0.5, MID),
        ('BOX', (0,0), (-1,-1), 0.5, MID),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('LEFTPADDING', (0,1), (0,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4), ('TOPPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(rubric_table_solo)
    story.append(PageBreak())

    # --- 7. Lampiran ---
    story.append(p('<b>7. Lampiran</b>', 'h1'))
    story.append(p('<b>7.1. Lembar Kerja Peserta Didik (LKPD)</b>', 'h2'))
    story.append(p('Akan disediakan LKPD terpisah untuk setiap pertemuan, meliputi identifikasi besaran, latihan analisis dimensi, notasi ilmiah, angka penting, konversi satuan, serta panduan praktikum pengukuran sederhana.', 'body'))
    story.append(p('<b>7.2. Kumpulan Soal Latihan & Kunci Jawaban</b>', 'h2'))
    story.append(p('Terdiri dari soal-soal LOTS dan HOTS, serta soal tantangan berbasis penalaran dan analisis, dilengkapi dengan kunci jawaban ringkas.', 'body'))
    story.append(p('<b>7.3. Lembar Observasi Guru</b>', 'h2'))
    story.append(p('Digunakan untuk mencatat kemajuan peserta didik selama kegiatan praktikum dan diskusi kelompok.', 'body'))
    story.append(p('<b>7.4. Ringkasan Naskah Akademik Pembelajaran Mendalam</b>', 'h2'))
    story.append(p('Disertakan ringkasan prinsip-prinsip pembelajaran mendalam sebagai referensi pedagogis.', 'body'))
    story.append(p('<b>7.5. Ringkasan Artikel Jurnal (OJS)</b>', 'h2'))
    story.append(p('Disertakan ringkasan poin-poin relevan dari artikel jurnal Socius sebagai penguat konsep.', 'body'))
    
    doc.build(story)

build_pdf()
