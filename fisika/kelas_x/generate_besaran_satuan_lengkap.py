#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle, ListStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, ListFlowable, ListItem
from pathlib import Path

# Styles & Constants
DARK = HexColor('#12324A')
MID = HexColor('#2D5B7A')
TEAL = HexColor('#4C86B8')
LIGHT = HexColor('#EAF3F8')
OUT = Path('/home/ubuntu/materi_fisika/kelas_x/Materi_Ajar_Besaran_dan_Satuan_Lengkap.pdf')

def get_st():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t', ss['Title'], fontName='Helvetica-Bold', fontSize=18, textColor=DARK, alignment=1, spaceAfter=0.5*cm),
        'subtitle': ParagraphStyle('st', ss['Normal'], fontName='Helvetica-Bold', fontSize=12, textColor=MID, alignment=1, spaceAfter=0.8*cm),
        'h1': ParagraphStyle('h1', ss['Heading1'], fontName='Helvetica-Bold', fontSize=14, textColor=DARK, spaceBefore=0.8*cm, spaceAfter=0.4*cm),
        'h2': ParagraphStyle('h2', ss['Heading2'], fontName='Helvetica-Bold', fontSize=12, textColor=TEAL, spaceBefore=0.6*cm, spaceAfter=0.3*cm),
        'h3': ParagraphStyle('h3', ss['Heading3'], fontName='Helvetica-Bold', fontSize=10, textColor=DARK, spaceBefore=0.4*cm, spaceAfter=0.2*cm),
        'body': ParagraphStyle('b', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), spaceAfter=0.2*cm),
        'code': ParagraphStyle('code', ss['Code'], fontName='Courier', fontSize=9, leading=12, textColor=HexColor('#000000'), backColor=LIGHT, spaceBefore=0.2*cm, spaceAfter=0.2*cm, borderPadding=5),
        'list_item': ParagraphStyle('li', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), leftIndent=0.5*cm, spaceAfter=0.1*cm),
        'table_h': ParagraphStyle('th', ss['Normal'], fontName='Helvetica-Bold', fontSize=9, leading=11, textColor=white, alignment=1),
        'table_b': ParagraphStyle('tb', ss['Normal'], fontName='Helvetica', fontSize=9, leading=11, textColor=HexColor('#243238'), alignment=0),
        'table_b_center': ParagraphStyle('tbc', ss['Normal'], fontName='Helvetica', fontSize=9, leading=11, textColor=HexColor('#243238'), alignment=1),
        'footnote': ParagraphStyle('fn', ss['Normal'], fontName='Helvetica-Oblique', fontSize=8, leading=10, textColor=HexColor('#666666'), spaceBefore=0.5*cm),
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
    LM = 1.5*cm
    RM = 1.5*cm
    TM = 2*cm
    BM = 2*cm
    PW, PH = A4
    UW = PW - LM - RM
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM)
    story = []
    
    # Cover Page
    story.append(p('<b>MATERI AJAR: BESARAN DAN SATUAN</b>', 'title'))
    story.append(p('Fisika Kelas X — SMA Negeri 1 Selayar', 'subtitle'))
    story.append(Spacer(1, 4*cm))
    story.append(p('Disusun Oleh:', 'body', alignment=1))
    story.append(p('<b>Indah Resty Norwita, S.Pd</b>', 'body', alignment=1))
    story.append(p('NIP. 199301132019032003', 'body', alignment=1))
    story.append(Spacer(1, 2*cm))
    story.append(p('Disahkan Oleh:', 'body', alignment=1))
    story.append(p('<b>Joshua Ginting, S.Pd</b>', 'body', alignment=1))
    story.append(p('NIP. 197004071993011002', 'body', alignment=1))
    story.append(PageBreak())

    # 1. Filosofi Pengukuran (Mindful)
    story.append(p('<b>1. Filosofi Pengukuran (Pendekatan Mindfulness)</b>', 'h1'))
    story.append(p('Mengapa kita harus mengukur? Karena alam semesta adalah sebuah struktur yang presisi, diatur oleh hukum-hukum fundamental. Pengukuran adalah cara manusia "berdialog" dengan hukum alam ini, mencoba memahami dan meniru keteraturan tersebut. Setiap angka yang kita catat, setiap satuan yang kita gunakan, adalah bentuk apresiasi kita terhadap keteraturan ciptaan-Nya dan upaya kita untuk menyingkap rahasia alam.', 'body'))
    story.append(p('<b>"Mengukur bukan hanya tentang angka, tapi tentang memahami cerita di balik angka itu."</b>', 'body', alignment=1, fontName='Helvetica-Oblique'))
    story.append(Spacer(1, 0.5*cm))

    # 2. Besaran Pokok dan Besaran Turunan (Standard Profesi)
    story.append(p('<b>2. Besaran Pokok dan Besaran Turunan (Standard Profesional)</b>', 'h1'))
    story.append(p('Dalam fisika, kita mengenal dua jenis besaran utama: Besaran Pokok dan Besaran Turunan. Konsep ini adalah fondasi untuk membangun seluruh pemahaman kita tentang alam semesta secara kuantitatif.', 'body'))
    
    story.append(p('<b>2.1. Besaran Pokok dalam Sistem Internasional (SI)</b>', 'h2'))
    story.append(p('Besaran pokok adalah besaran yang satuannya telah didefinisikan secara independen dan menjadi dasar untuk besaran-besaran lain. Ada 7 besaran pokok dalam Sistem Internasional (SI).', 'body'))
    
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

    story.append(p('<b>2.2. Besaran Turunan</b>', 'h2'))
    story.append(p('Besaran turunan adalah besaran yang diturunkan dari satu atau lebih besaran pokok. Contohnya adalah kecepatan, yang merupakan turunan dari panjang dan waktu.', 'body'))
    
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

    # 3. Logika Dimensi (Analisis Konseptual)
    story.append(p('<b>3. Logika Dimensi (Analisis Konseptual)</b>', 'h1'))
    story.append(p('Analisis dimensi adalah alat yang sangat ampuh dalam fisika, bahkan sebelum kita menghitung angka. Ini adalah cara kita memeriksa "kebenaran" sebuah rumus secara struktural. Setiap sisi persamaan harus memiliki dimensi yang sama.', 'body'))
    story.append(p('<b>Prinsip Homogenitas Dimensi:</b> "Setiap suku dalam suatu persamaan fisika harus memiliki dimensi yang sama." Ini seperti memastikan kita tidak menjumlahkan apel dengan jeruk!', 'body'))
    
    story.append(p('<b>3.1. Memeriksa Konsistensi Rumus</b>', 'h2'))
    story.append(p('Mari kita ambil contoh rumus kecepatan gerak lurus berubah beraturan (GLBB): $v_t = v_0 + a \\cdot t$.', 'body'))
    story.append(p('Dimensi masing-masing suku:', 'body'))
    
    my_nested_list_style = ListStyle('my_nested_list_style',
                                     bulletType='bullet',
                                     bulletColor=HexColor('#243238'),
                                     bulletFontName='Helvetica',
                                     bulletFontSize=10,
                                     bulletIndent=0.5*cm,
                                     leftIndent=1.5*cm, # Increased indent for nested list
                                     rightIndent=0,
                                     spaceBefore=0.1*cm,
                                     spaceAfter=0.1*cm,
                                     leading=14)

    list_items = [
        ListItem(p('Dimensi $v_t$ (kecepatan akhir) = [L][T]<sup>-1</sup>', 'body')),
        ListItem(p('Dimensi $v_0$ (kecepatan awal) = [L][T]<sup>-1</sup>', 'body')),
        ListItem(p('Dimensi $a \\cdot t$ (percepatan × waktu):', 'body')),
        ListFlowable([
            ListItem(p('Dimensi $a$ = [L][T]<sup>-2</sup>', 'body')),
            ListItem(p('Dimensi $t$ = [T]', 'body')),
            ListItem(p('Maka, dimensi $a \\cdot t$ = [L][T]<sup>-2</sup> × [T] = [L][T]<sup>-1</sup>', 'body')),
        ], style=my_nested_list_style), # Use the ListStyle for nested list
    ]
    story.append(ListFlowable(list_items, style=MY_LIST_STYLE)) # Use the ListStyle
    story.append(p('Karena semua suku memiliki dimensi [L][T]<sup>-1</sup>, maka rumus $v_t = v_0 + a \\cdot t$ adalah konsisten secara dimensi.', 'body'))
    story.append(Spacer(1, 0.5*cm))

    story.append(p('<b>3.2. Menentukan Satuan dari Dimensi</b>', 'h2'))
    story.append(p('Kita bisa menentukan satuan suatu besaran jika dimensinya diketahui. Contoh, jika dimensi suatu besaran adalah [M][L]<sup>2</sup>[T]<sup>-2</sup>.', 'body'))
    story.append(p('Dari tabel besaran pokok, kita tahu:', 'body'))
    list_items = [
        ListItem(p('[M] = kilogram (kg)', 'body')),
        ListItem(p('[L] = meter (m)', 'body')),
        ListItem(p('[T] = sekon (s)', 'body')),
    ]
    story.append(ListFlowable(list_items, style=MY_LIST_STYLE))
    story.append(p('Maka, satuan besaran tersebut adalah kg·m<sup>2</sup>·s<sup>-2</sup> atau yang kita kenal sebagai Joule (satuan energi/usaha).', 'body'))
    story.append(PageBreak())

    # 4. Notasi Ilmiah dan Angka Penting (Meaningful)
    story.append(p('<b>4. Notasi Ilmiah dan Angka Penting (Pendekatan Meaningful)</b>', 'h1'))
    story.append(p('Dunia fisika penuh dengan angka-angka ekstrem, dari yang sangat kecil hingga sangat besar. Notasi ilmiah dan angka penting membantu kita merepresentasikan hasil pengukuran dengan akurat dan efisien, serta menunjukkan tingkat kepercayaan pada suatu nilai.', 'body'))
    
    story.append(p('<b>4.1. Notasi Ilmiah</b>', 'h2'))
    story.append(p('Notasi ilmiah adalah cara ringkas untuk menuliskan bilangan yang sangat besar atau sangat kecil. Bentuk umumnya $a \\times 10^n$, di mana $1 \\le a < 10$ dan $n$ adalah bilangan bulat.', 'body'))
    list_items = [
        ListItem(p('Jarak Bumi-Matahari: 150.000.000.000 m = $1.5 \\times 10^{11}$ m', 'body')),
        ListItem(p('Massa elektron: 0.000000000000000000000000000000911 kg = $9.11 \\times 10^{-31}$ kg', 'body')),
    ]
    story.append(ListFlowable(list_items, style=MY_LIST_STYLE))
    story.append(p('<b>Pentingnya:</b> Mempermudah penulisan dan perhitungan, terutama dalam konteks astronomi atau fisika kuantum.', 'body'))
    story.append(Spacer(1, 0.5*cm))

    story.append(p('<b>4.2. Angka Penting</b>', 'h2'))
    story.append(p('Angka penting adalah semua angka hasil pengukuran yang meliputi angka pasti dan satu angka taksiran. Mereka menunjukkan seberapa presisi suatu pengukuran.', 'body'))
    
    story.append(p('<b>Aturan Penentuan Angka Penting:</b>', 'h3'))
    rules_ap = [
        'Semua angka bukan nol adalah angka penting. (e.g., 123.45 memiliki 5 AP)',
        'Angka nol yang terletak di antara angka bukan nol adalah angka penting. (e.g., 2005 memiliki 4 AP)',
        'Angka nol di belakang koma desimal dan didahului angka bukan nol adalah angka penting. (e.g., 2.500 memiliki 4 AP)',
        'Angka nol di depan angka bukan nol (sebelum koma) BUKAN angka penting. (e.g., 0.0025 memiliki 2 AP)',
    ]
    story.append(ListFlowable([ListItem(p(r, 'list_item')) for r in rules_ap], style=MY_LIST_STYLE))
    story.append(Spacer(1, 0.3*cm))
    story.append(p('<b>Aturan Operasi Angka Penting:</b>', 'h3'))
    rules_op_ap = [
        'Penjumlahan/Pengurangan: Hasil akhir memiliki jumlah angka di belakang koma (desimal) paling sedikit sesuai dengan bilangan yang memiliki angka di belakang koma paling sedikit. (e.g., 2.1 + 1.05 = 3.2)',
        'Perkalian/Pembagian: Hasil akhir memiliki jumlah angka penting paling sedikit sesuai dengan bilangan yang memiliki angka penting paling sedikit. (e.g., 2.1 × 1.05 = 2.2)',
    ]
    story.append(ListFlowable([ListItem(p(r, 'list_item')) for r in rules_op_ap], style=MY_LIST_STYLE))
    story.append(Spacer(1, 0.3*cm))
    story.append(p('<b>Pembulatan:</b>', 'h3'))
    rules_pembulatan = [
        'Angka > 5 dibulatkan ke atas. (e.g., 2.76 menjadi 2.8)',
        'Angka < 5 dibulatkan ke bawah. (e.g., 2.74 menjadi 2.7)',
        'Angka = 5: jika angka sebelumnya ganjil dibulatkan ke atas; jika genap dibulatkan ke bawah. (e.g., 2.75 menjadi 2.8; 2.85 menjadi 2.8)',
    ]
    story.append(ListFlowable([ListItem(p(r, 'list_item')) for r in rules_pembulatan], style=MY_LIST_STYLE))
    story.append(PageBreak())

    # 5. Konversi Satuan (Joyful)
    story.append(p('<b>5. Konversi Satuan (Pendekatan Joyful)</b>', 'h1'))
    story.append(p('Terkadang, fisika itu seperti perjalanan melintasi kota-kota dengan mata uang berbeda! Kita perlu "menukar" satuan agar bisa menghitung dengan benar. Konversi satuan adalah keterampilan fundamental yang membuat perhitungan kita akurat.', 'body'))
    story.append(p('<b>5.1. Prefiks Satuan SI</b>', 'h2'))
    story.append(p('Sistem SI memiliki prefiks untuk menyederhanakan penulisan bilangan yang sangat besar atau sangat kecil. Ini seperti mata uang dengan denominasi berbeda.', 'body'))
    
    data_prefiks = [
        [p('<b>Prefiks</b>', 'table_h'), p('<b>Simbol</b>', 'table_h'), p('<b>Faktor</b>', 'table_h'), p('<b>Contoh</b>', 'table_h')],
        [p('Tera', 'table_b'), p('T', 'table_b_center'), p('10<sup>12</sup>', 'table_b_center'), p('Terabyte', 'table_b')],
        [p('Giga', 'table_b'), p('G', 'table_b_center'), p('10<sup>9</sup>', 'table_b_center'), p('Gigabyte', 'table_b')],
        [p('Mega', 'table_b'), p('M', 'table_b_center'), p('10<sup>6</sup>', 'table_b_center'), p('Megawatt', 'table_b')],
        [p('Kilo', 'table_b'), p('k', 'table_b_center'), p('10<sup>3</sup>', 'table_b_center'), p('Kilogram', 'table_b')],
        [p('Hecto', 'table_b'), p('h', 'table_b_center'), p('10<sup>2</sup>', 'table_b_center'), p('Hectometer', 'table_b')],
        [p('Deka', 'table_b'), p('da', 'table_b_center'), p('10<sup>1</sup>', 'table_b_center'), p('Dekaliter', 'table_b')],
        [p('Desi', 'table_b'), p('d', 'table_b_center'), p('10<sup>-1</sup>', 'table_b_center'), p('Desimeter', 'table_b')],
        [p('Centi', 'table_b'), p('c', 'table_b_center'), p('10<sup>-2</sup>', 'table_b_center'), p('Centimeter', 'table_b')],
        [p('Mili', 'table_b'), p('m', 'table_b_center'), p('10<sup>-3</sup>', 'table_b_center'), p('Milimeter', 'table_b')],
        [p('Mikro', 'table_b'), p('µ', 'table_b_center'), p('10<sup>-6</sup>', 'table_b_center'), p('Mikrometer', 'table_b')],
        [p('Nano', 'table_b'), p('n', 'table_b_center'), p('10<sup>-9</sup>', 'table_b_center'), p('Nanometer', 'table_b')],
        [p('Piko', 'table_b'), p('p', 'table_b_center'), p('10<sup>-12</sup>', 'table_b_center'), p('Pikofarad', 'table_b')],
    ]
    table_prefiks = Table(data_prefiks, colWidths=[UW*0.15, UW*0.1, UW*0.2, UW*0.25])
    table_prefiks.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DARK),
        ('GRID', (0,0), (-1,-1), 0.5, MID),
        ('BOX', (0,0), (-1,-1), 0.5, MID),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2), ('TOPPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(table_prefiks)
    story.append(Spacer(1, 0.5*cm))

    story.append(p('<b>5.2. Teknik Konversi (Faktor Konversi)</b>', 'h2'))
    story.append(p('Untuk mengubah satuan, kita gunakan faktor konversi. Ini adalah rasio yang sama dengan satu, yang memiliki satuan awal di penyebut dan satuan tujuan di pembilang.', 'body'))
    story.append(p('Contoh: Ubah 72 km/jam menjadi m/s.', 'body'))
    list_konversi = [
        ListItem(p('Kita tahu: 1 km = 1000 m dan 1 jam = 3600 s.', 'body')),
        ListItem(p('Maka, faktor konversinya adalah $\\frac{1000\\text{ m}}{1\\text{ km}}$ dan $\\frac{1\\text{ jam}}{3600\\text{ s}}$.', 'body')),
        ListItem(p('Jadi, $72 \\frac{\\text{km}}{\\text{jam}} \\times \\frac{1000\\text{ m}}{1\\text{ km}} \\times \\frac{1\\text{ jam}}{3600\\text{ s}} = \\frac{72 \\times 1000}{3600} \\frac{\\text{m}}{\\text{s}} = 20 \\frac{\\text{m}}{\\text{s}}$.', 'body')),
    ]
    story.append(ListFlowable(list_konversi, style=MY_LIST_STYLE))
    story.append(Spacer(1, 1*cm))
    story.append(p('<b>"Konversi satuan itu seperti kamus bahasa fisika. Tanpanya, kita takkan bisa berkomunikasi dengan benar!"</b>', 'footnote', alignment=1))
    
    doc.build(story)

build_pdf()
