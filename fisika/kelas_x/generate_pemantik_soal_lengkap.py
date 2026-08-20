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

# Styles & Constants
DARK = HexColor('#12324A'); MID = HexColor('#2D5B7A'); TEAL = HexColor('#4C86B8'); LIGHT = HexColor('#EAF3F8')
YELLOW = HexColor('#FFF4CC'); GREEN = HexColor('#E4F5E9'); PURPLE = HexColor('#EDE7F6'); GRAY = HexColor('#666666')
OUT = Path('/home/ubuntu/materi_fisika/kelas_x/Pertanyaan_Pemantik_Soal_Besaran_Satuan.pdf')

def get_st():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t', ss['Title'], fontName='Helvetica-Bold', fontSize=18, textColor=DARK, alignment=1, spaceAfter=0.5*cm),
        'subtitle': ParagraphStyle('st', ss['Normal'], fontName='Helvetica-Bold', fontSize=12, textColor=MID, alignment=1, spaceAfter=0.8*cm),
        'h1': ParagraphStyle('h1', ss['Heading1'], fontName='Helvetica-Bold', fontSize=14, textColor=DARK, spaceBefore=0.8*cm, spaceAfter=0.4*cm),
        'h2': ParagraphStyle('h2', ss['Heading2'], fontName='Helvetica-Bold', fontSize=12, textColor=TEAL, spaceBefore=0.6*cm, spaceAfter=0.3*cm),
        'h3': ParagraphStyle('h3', ss['Heading3'], fontName='Helvetica-Bold', fontSize=10, textColor=DARK, spaceBefore=0.4*cm, spaceAfter=0.2*cm),
        'body': ParagraphStyle('b', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), spaceAfter=0.2*cm),
        'solo_level': ParagraphStyle('sl', ss['Normal'], fontName='Helvetica-Bold', fontSize=10, leading=13, textColor=DARK, spaceBefore=0.3*cm, spaceAfter=0.1*cm),
        'q_text': ParagraphStyle('q_tx', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=HexColor('#243238'), spaceAfter=3, leftIndent=6),
        'kktp_item': ParagraphStyle('ki', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=HexColor('#243238'), leftIndent=0.7*cm, firstLineIndent=-0.7*cm, spaceAfter=0.1*cm),
        'section_header': ParagraphStyle('sh', ss['Normal'], fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=white, backColor=DARK, spaceBefore=0.8*cm, spaceAfter=0.4*cm, borderPadding=(3,5,3,5)),
    }
ST = get_st()

def p(text, style_name='body', **kwargs):
    style = ParagraphStyle(name=style_name, parent=ST[style_name])
    for key, value in kwargs.items():
        setattr(style, key, value)
    return Paragraph(text, style)

# List Style for consistency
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

# Page footer
def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(MID); canvas.setLineWidth(0.4)
    canvas.line(doc.leftMargin, doc.bottomMargin + 0.6 * cm, doc.width + doc.leftMargin, doc.bottomMargin + 0.6 * cm)
    canvas.setFont('Helvetica', 7.5); canvas.setFillColor(GRAY)
    canvas.drawString(doc.leftMargin, doc.bottomMargin + 0.15 * cm, 'SMA Negeri 1 SINGKEP SELATAN — Pertanyaan Pemantik & Soal Besaran Satuan')
    canvas.drawRightString(doc.width + doc.leftMargin, doc.bottomMargin + 0.15 * cm, f'Halaman {doc.page}')
    canvas.restoreState()

# Helper for SOLO level boxes
def solo_box(level_label, questions, bg_color, title="Pertanyaan Pemantik"):
    rows = []
    rows.append([p(f'<b>Level SOLO: {level_label}</b>', 'solo_level')])
    rows.append([p(f'<b>{title}</b>', 'solo_level', textColor=TEAL)])
    for i, q_text in enumerate(questions, 1):
        rows.append([p(f'{i}. {q_text}', 'q_text')])
    
    t = Table(rows, colWidths=[doc.width])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), bg_color), # Level header background
        ('BOX', (0,0), (-1,-1), 0.5, MID),
        ('GRID', (0,0), (-1,-1), 0.25, GRAY),
        ('PADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    return t

def build_questions_pdf():
    LM = 1.5*cm; RM = 1.5*cm; TM = 2*cm; BM = 2*cm
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM)
    story = []

    # Cover Page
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

    # TP Data
    tp_content = [
        {
            'tp_title': 'TP1 (Mengidentifikasi): Besaran Pokok & Turunan, Simbol, Dimensi, Satuan SI',
            'kktp_items': [
                '1.1 Menyebutkan 7 besaran pokok beserta satuan SI dan simbolnya.',
                '1.2 Mengklasifikasikan minimal 5 contoh besaran turunan (misalnya: kecepatan, percepatan, gaya, energi, tekanan) beserta satuan SI dan dimensinya.'
            ],
            'pemantik': {
                'Unistruktural (Mulai Berkembang)': GREEN,
                'q': ['Apa yang kamu ukur hari ini?', 'Apa saja yang punya ukuran di kelas ini?', 'Bagaimana cara kita tahu suatu benda itu panjang?', 'Apakah kamu pernah mendengar kata "satuan"?', 'Sebutkan satu contoh besaran yang kamu tahu!']
            },
            'soal': {
                'Unistruktural (Mulai Berkembang)': GREEN,
                'q': ['Sebutkan 3 besaran pokok dan satuannya!', 'Tuliskan simbol dimensi untuk massa dan waktu!', 'Apa satuan SI untuk suhu?', 'Apakah volume termasuk besaran pokok atau turunan?', 'Berikan contoh 2 besaran turunan!']
            },
            'soal_multi': { # For KKTP 1.2
                'Multistruktural (Layak)': LIGHT,
                'q': [
                    'Lengkapi tabel berikut: <br/>| Besaran | Satuan SI | Dimensi |<br/>|---|---|---|<br/>| Luas | ? | ? |<br/>| Volume | ? | ? |<br/>| Kecepatan | ? | ? |<br/>| Percepatan | ? | ? |<br/>| Gaya | ? | ? |',
                    'Mengapa "berat" termasuk besaran turunan, bukan pokok?',
                    'Jika ada besaran "Intensitas Bunyi", apakah itu besaran pokok atau turunan? Berikan alasanmu!',
                    'Sebutkan 3 besaran turunan yang memiliki dimensi sama!',
                    'Apa perbedaan mendasar antara besaran pokok dan besaran turunan?'
                ]
            }
        },
        {
            'tp_title': 'TP2 (Menjelaskan): Hubungan Dimensi, Angka Penting, Notasi Ilmiah, Prefiks SI',
            'kktp_items': [
                '2.1 Menjelaskan aturan angka penting dan menerapkannya pada operasi hitung.',
                '2.2 Menjelaskan konsep notasi ilmiah dan menggunakannya untuk mengubah bilangan.',
                '2.3 Menjelaskan fungsi prefiks SI dan melakukan konversi satuan antar prefiks.',
                '2.4 Menjelaskan prinsip homogenitas dimensi dalam suatu persamaan fisika.'
            ],
            'pemantik': {
                'Unistruktural (Mulai Berkembang)': GREEN,
                'q': ['Angka berapakah yang penting dalam pengukuran?', 'Bagaimana cara menulis angka yang sangat besar?', 'Pernahkah kamu melihat satuan "km" atau "mm"? Apa artinya?', 'Mengapa rumus fisika harus "seimbang" dimensinya?', 'Apa guna angka penting?']
            },
            'soal': {
                'Unistruktural (Mulai Berkembang)': GREEN,
                'q': ['Berapa angka penting pada 0,0050 m?', 'Tuliskan 150.000.000 km dalam notasi ilmiah!', 'Ubah 5 km menjadi meter!', 'Apakah dimensi dari panjang?', 'Apakah satuan massa sesuai dengan dimensinya?']
            },
            'soal_multi': {
                'Multistruktural (Layak)': LIGHT,
                'q': [
                    'Jelaskan mengapa 2,500 memiliki 4 angka penting, tetapi 0,0025 memiliki 2 angka penting!',
                    'Gunakan aturan angka penting untuk menghitung: 12,3 cm + 5,25 cm!',
                    'Ubah $3.4 \\times 10^{-7}$ meter menjadi notasi biasa!',
                    'Lakukan konversi: 250 GW = ... MW!',
                    'Jelaskan apa itu prinsip homogenitas dimensi dengan contoh!'
                ]
            },
            'soal_relasional': {
                'Relasional (Cakap)': YELLOW,
                'q': [
                    'Sebuah kotak memiliki panjang 12,5 cm dan lebar 4,0 cm. Hitung luasnya dengan aturan angka penting!',
                    'Massa elektron adalah $9,11 \\times 10^{-31}$ kg. Jika ada $6,02 \\times 10^{23}$ elektron, berapa total massa dalam notasi ilmiah?',
                    'Buktikan bahwa rumus Energi Kinetik ($E_k = \\frac{1}{2}mv^2$) konsisten secara dimensi!',
                    'Suatu besaran memiliki dimensi $[M][L][T]^{-2}$. Tentukan satuannya dan berikan contoh besaran tersebut!',
                    'Jelaskan mengapa penjumlahan $2 \\text{ kg} + 5 \\text{ m}$ tidak dapat dilakukan dalam fisika!'
                ]
            },
            'soal_extended': {
                'Extended Abstract (Mahir)': PURPLE,
                'q': [
                    'Seorang ilmuwan mengukur diameter bakteri A (5.2 µm) dan bakteri B (0.000000007 km). Jika hasil pengukurannya digabungkan, berapa selisih diameter kedua bakteri tersebut dalam notasi ilmiah dengan aturan angka penting yang benar?',
                    'Rumus periode ayunan bandul adalah $T = 2\\pi \\sqrt{\\frac{L}{g}}$. Dengan $T$ = waktu, $L$ = panjang, $g$ = percepatan gravitasi. Buktikan konsistensi rumus ini secara dimensi!',
                    'Rancang sebuah masalah pengukuran di kehidupan nyata yang memerlukan penerapan notasi ilmiah, angka penting, dan konversi satuan sekaligus. Jelaskan mengapa ketiga konsep itu penting dalam kasusmu!',
                    'Seorang insinyur merancang sebuah jembatan. Untuk perhitungan kekuatan, ia menggunakan satuan "kilopound per square inch". Analisis mengapa satuan tersebut mungkin kurang tepat dibanding SI, dan bagaimana efeknya jika terjadi kesalahan konversi!',
                    'Berdasarkan pemahamanmu tentang besaran, satuan, dan dimensi, mengapa penting bagi semua ilmuwan di dunia menggunakan standar yang sama (SI)? Apa konsekuensi jika tidak ada standar tersebut?'
                ]
            }
        },
        {
            'tp_title': 'TP3 (Menganalisis): Merancang Pengukuran, Mengolah Data, Analisis Konsistensi Dimensi',
            'kktp_items': [
                '3.1 Merancang dan melakukan percobaan pengukuran panjang (misal: dengan jangka sorong atau mikrometer sekrup) atau waktu (misal: dengan stopwatch), termasuk menentukan ketidakpastian pengukuran.',
                '3.2 Mengolah data hasil pengukuran (menghitung rata-rata dan ketidakpastian relatif).',
                '3.3 Menggunakan analisis dimensi untuk memverifikasi konsistensi rumus fisika dan menyelesaikan soal aplikasi.'
            ],
            'pemantik': {
                'Unistruktural (Mulai Berkembang)': GREEN,
                'q': ['Bagaimana cara mengukur panjang meja?', 'Apa itu penggaris?', 'Mengapa pengukuran tidak selalu tepat?', 'Apa yang kamu lakukan setelah mengukur?', 'Sebutkan alat ukur panjang yang kamu tahu!']
            },
            'soal': {
                'Unistruktural (Mulai Berkembang)': GREEN,
                'q': ['Tentukan hasil pengukuran tebal buku menggunakan penggaris!', 'Tuliskan hasil pengukuran waktu sebuah bandul berayun!', 'Berapakah ketidakpastian pengukuran jika menggunakan penggaris?', 'Apa itu nilai rata-rata dari beberapa pengukuran?', 'Apa guna mengulang pengukuran berkali-kali?']
            },
            'soal_multi': {
                'Multistruktural (Layak)': LIGHT,
                'q': [
                    'Sebuah benda diukur panjangnya 3 kali: 12,3 cm; 12,5 cm; 12,4 cm. Hitung rata-rata panjangnya!',
                    'Jelaskan langkah-langkah menggunakan jangka sorong untuk mengukur diameter koin!',
                    'Sebuah stopwatch menunjukkan 15,24 detik untuk 10 kali ayunan. Hitung periode ayunan tersebut!',
                    'Mengapa penting untuk menuliskan satuan pada setiap hasil pengukuran?',
                    'Jika kamu mengukur dengan alat yang skalanya terkecil 1 mm, berapa ketidakpastian mutlak pengukuranmu?'
                ]
            },
            'soal_relasional': {
                'Relasional (Cakap)': YELLOW,
                'q': [
                    'Lakukan pengukuran diameter kelereng menggunakan jangka sorong. Catat 5 kali pengukuran, tentukan rata-rata dan ketidakpastian relatifnya!',
                    'Sebuah rumus fisika diberikan sebagai $E = kx^2$, di mana $E$ adalah energi (Joule) dan $x$ adalah panjang (meter). Tentukan dimensi dan satuan SI dari konstanta $k$!',
                    'Rancang percobaan sederhana untuk membuktikan bahwa percepatan gravitasi bumi memiliki dimensi yang sama dengan percepatan.',
                    'Data pengukuran massa suatu benda adalah 20,4 gram dengan ketidakpastian 0,2 gram. Tuliskan hasil pengukuran ini dengan benar!',
                    'Dua siswa mengukur panjang meja. Siswa A mendapat 1,50 m (penggaris), siswa B mendapat 1,500 m (jangka sorong). Siapa yang lebih presisi? Jelaskan!'
                ]
            },
            'soal_extended': {
                'Extended Abstract (Mahir)': PURPLE,
                'q': [
                    'Seorang mahasiswa melakukan percobaan untuk menentukan konstanta pegas $k$. Rumus yang digunakan adalah $T = 2\\pi \\sqrt{\\frac{m}{k}}$, di mana $T$ adalah periode, $m$ adalah massa. Mahasiswa tersebut mengukur periode $T = 1.25 \\pm 0.05 \\text{ s}$ dan massa $m = 0.500 \\pm 0.001 \\text{ kg}$. Tentukan nilai $k$ beserta ketidakpastiannya dan tuliskan hasil akhirnya dengan angka penting yang benar!',
                    'Rancang sebuah protokol eksperimen untuk mengukur kecepatan cahaya menggunakan metode yang memungkinkan pengukuran langsung atau tidak langsung dari besaran panjang dan waktu. Identifikasi sumber ketidakpastian dan bagaimana menguranginya!',
                    'Analisis kesalahan pada suatu percobaan dan identifikasi jenis-jenis kesalahan (sistematis dan acak) yang mungkin terjadi saat mengukur. Bagaimana cara meminimalkannya?',
                    'Sebuah tim ilmuwan di CERN melakukan eksperimen fisika partikel. Mereka mengukur waktu hidup partikel yang sangat singkat ($10^{-23}$ s) dan massa yang sangat kecil ($10^{-27}$ kg). Jelaskan mengapa notasi ilmiah, angka penting, dan konsep ketidakpastian pengukuran menjadi krusial dalam konteks ini!',
                    'Evaluasi pernyataan: "Pengukuran yang presisi selalu menghasilkan hasil yang akurat." Berikan contoh fisika untuk mendukung argumenmu!'
                ]
            }
        },
    ]

    for tp_item in tp_content:
        # TP Section
        story.append(p(f'<b>TP: {tp_item["tp_title"]}</b>', 'h1'))
        story.append(p('<b>KKTP:</b>', 'h2'))
        story.append(ListFlowable([ListItem(p(r, 'kktp_item')) for r in tp_item['kktp_items']], style=MY_LIST_STYLE))
        story.append(Spacer(1, 0.5*cm))

        # Pertanyaan Pemantik
        story.append(p('<b>Pertanyaan Pemantik (Untuk Diskusi Awal)</b>', 'h2'))
        for level_label, color_code in [('Unistruktural (Mulai Berkembang)', GREEN),
                                         ('Multistruktural (Layak)', LIGHT),
                                         ('Relasional (Cakap)', YELLOW),
                                         ('Extended Abstract (Mahir)', PURPLE)]:
            if level_label in tp_item['pemantik']:
                story.append(KeepTogether([
                    solo_box(level_label, tp_item['pemantik'][level_label]['q'], color_code, "Pertanyaan Pemantik")
                ]))
                story.append(Spacer(1, 0.3*cm))
        story.append(PageBreak())

        # Soal Latihan
        story.append(p(f'<b>Soal Latihan (Untuk Evaluasi / Asesmen Formatif)</b>', 'h2'))
        for level_label, color_code in [('Unistruktural (Mulai Berkembang)', GREEN),
                                         ('Multistruktural (Layak)', LIGHT),
                                         ('Relasional (Cakap)', YELLOW),
                                         ('Extended Abstract (Mahir)', PURPLE)]:
            # Logic to pick questions based on TP and level
            questions = []
            if level_label == 'Unistruktural (Mulai Berkembang)' and 'soal' in tp_item:
                questions = tp_item['soal']['q']
            elif level_label == 'Multistruktural (Layak)' and 'soal_multi' in tp_item:
                questions = tp_item['soal_multi']['q']
            elif level_label == 'Relasional (Cakap)' and 'soal_relasional' in tp_item:
                questions = tp_item['soal_relasional']['q']
            elif level_label == 'Extended Abstract (Mahir)' and 'soal_extended' in tp_item:
                questions = tp_item['soal_extended']['q']

            if questions:
                story.append(KeepTogether([
                    solo_box(level_label, questions, color_code, "Soal Latihan")
                ]))
                story.append(Spacer(1, 0.3*cm))
        story.append(PageBreak())

    doc.build(story, onFirstPage=footer, onLaterPages=footer)

build_questions_pdf()
