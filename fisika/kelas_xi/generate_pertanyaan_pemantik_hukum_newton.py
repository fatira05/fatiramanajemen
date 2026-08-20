#!/usr/bin/env python3
"""Pertanyaan Pemantik Hukum Newton per TP per Level SOLO"""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors

DARK = HexColor('#12324A'); MID = HexColor('#2D5B7A'); TEAL = HexColor('#4C86B8')
LIGHT = HexColor('#EAF3F8'); LIGHT2 = HexColor('#F7FBFE')
YELLOW = HexColor('#FFF4CC'); GREEN = HexColor('#E4F5E9'); PURPLE = HexColor('#EDE7F6')
WHITE = HexColor('#FFFFFF'); GRAY = HexColor('#666666')

OUT = Path('/home/ubuntu/materi_fisika/kelas_xi/Pertanyaan_Pemantik_Hukum_Newton_Kelas_XI.pdf')
OUT.parent.mkdir(parents=True, exist_ok=True)

LM = 1.8*cm; RM = 1.8*cm; TM = 1.8*cm; BM = 1.8*cm
PAGE_W, PAGE_H = A4

def S():
    ss=getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t',ss['Title'],fontName='Helvetica-Bold',fontSize=16,leading=20,alignment=TA_CENTER,textColor=DARK,spaceAfter=6),
        'h1': ParagraphStyle('h1',ss['Heading1'],fontName='Helvetica-Bold',fontSize=12,leading=15,textColor=white,backColor=DARK,spaceBefore=8,spaceAfter=6,borderPadding=(5,7,5,7)),
        'h2': ParagraphStyle('h2',ss['Heading2'],fontName='Helvetica-Bold',fontSize=10.5,leading=13,textColor=MID,spaceBefore=6,spaceAfter=3),
        'tp': ParagraphStyle('tp',ss['Normal'],fontName='Helvetica-Bold',fontSize=11,leading=14,textColor=TEAL,alignment=TA_LEFT,spaceBefore=4,spaceAfter=2),
        'level': ParagraphStyle('lv',ss['Normal'],fontName='Helvetica-Bold',fontSize=10,leading=13,textColor=DARK,spaceBefore=2,spaceAfter=2),
        'body': ParagraphStyle('b',ss['Normal'],fontName='Helvetica',fontSize=9.5,leading=13.5,alignment=TA_JUSTIFY,textColor=HexColor('#243238'),spaceAfter=3),
        'q': ParagraphStyle('q',ss['Normal'],fontName='Helvetica',fontSize=9.5,leading=13,textColor=HexColor('#243238'),spaceAfter=4,leftIndent=6),
    }

ST = S()

def p(text,s='body'): return Paragraph(text, ST[s])
def section(text): return Paragraph(text, ST['h1'])
def tp(text): return Paragraph(text, ST['tp'])
def lv(text): return Paragraph(text, ST['level'])

def box(title, lines, bg=YELLOW, border=HexColor('#D5B64B')):
    elems=[Paragraph(f'<b>{title}</b>',ST['body'])]
    for x in lines: elems.append(Paragraph(x,ST['q']))
    t=Table([[elems]],colWidths=[PAGE_W-LM-RM])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg),('BOX',(0,0),(-1,-1),0.6,border),('PADDING',(0,0),(-1,-1),8),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return t

def pertanyaan_box(label, color, questions):
    rows = [[lv(label), Paragraph(q, ST['q'])] for q in questions]
    t = Table(rows, colWidths=[2.8*cm, PAGE_W-LM-RM-2.8*cm])
    style = [
        ('BACKGROUND',(0,0),(-1,-1),color),
        ('BOX',(0,0),(-1,-1),0.5,HexColor('#9BBFD4')),
        ('GRID',(0,0),(-1,-1),0.3,HexColor('#CBDCE6')),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),
        ('FONTNAME',(0,0),(0,-1),'Helvetica-Bold'),
        ('FONTSIZE',(0,0),(0,-1),9.5),
    ]
    t.setStyle(TableStyle(style))
    return t

# === DATA ===
LEVELS = [
    ('Unistruktural – Mulai Berkembang', GREEN),
    ('Multistruktural – Layak', LIGHT),
    ('Relasional – Cakap', YELLOW),
    ('Extended Abstract – Mahir', PURPLE),
]

Q = {
    'TP1 Identifikasi': [
        # Unistruktural
        ['Apa yang dimaksud dengan kelembaman benda?',
         'Sebutkan satu contoh benda yang diam dan tidak bergerak di sekitarmu!',
         'Apa yang diperlukan agar benda yang diam bisa bergerak?',
         'Pernahkah kamu naik kendaraan yang direm mendadak? Apa yang terjadi pada badanmu?',
         'Sebutkan satu kegiatan sehari-hari yang menunjukkan gaya!'],
        # Multistruktural
        ['Apa perbedaan antara benda diam dan benda bergerak lurus beraturan menurut Hukum 1 Newton?',
         'Jika sebuah mobil direm, ke arah mana badan penumpang terdorong? Mengapa?',
         'Sebutkan contoh aksi dan reaksi dalam kehidupan sehari-hari!',
         'Apa rumus Hukum 2 Newton? Apa hubungan antara gaya, massa, dan percepatan?',
         'Mengapa mendorong lemari kosong lebih mudah daripada mendorong lemari penuh barang?'],
        # Relasional
        ['Mengapa seorang penumpang terdorong ke depan saat bus direm mendadak? Hukum Newton mana yang menjelaskan?',
         'Jika gaya yang diberikan pada dua benda berbeda massanya sama, bagaimana perbandingan percepatannya?',
         'Pada peristiwa memukul paku dengan palu, manakah gaya aksi dan gaya reaksinya?',
         'Mengapa saat kita berjalan, kaki kita mendorong tanah ke belakang?',
         'Bagaimana hubungan antara massa benda dan kecenderungan benda untuk mempertahankan keadaannya?'],
        # Extended Abstract
        ['Jika seorang astronot berada di luar angkasa dan mendorong satelit, apa yang akan terjadi pada astronot tersebut? Hukum Newton apa yang menjelaskan?',
         'Pada peristiwa roket meluncur, identifikasikan Hukum 1, 2, dan 3 Newton yang bekerja!',
         'Jika kamu naik lift yang tiba-tiba putus kabelnya dan jatuh bebas, apa yang akan kamu rasakan? Jelaskan dengan Hukum Newton!',
         'Dalam kecelakaan beruntun di jalan tol, bagaimana Hukum Newton dapat menjelaskan urutan tabrakan?',
         'Mengapa penggunaan sabuk pengaman sangat penting? Jelaskan dalam kerangka Hukum 1 dan 2 Newton!']
    ],
    'TP2 Menjelaskan': [
        # Unistruktural
        ['Jelaskan dengan kata-katamu sendiri: apa itu kelembaman?',
         'Mengapa benda yang diam cenderung tetap diam?',
         'Apa yang dimaksud dengan resultan gaya nol?',
         'Jelaskan secara singkat: apa yang terjadi jika suatu benda dikenai gaya?',
         'Mengapa bola yang menggelinding di lantai kasar akhirnya berhenti?'],
        # Multistruktural
        ['Jelaskan bunyi Hukum 1 Newton beserta satu contoh di sekitarmu!',
         'Jelaskan bunyi Hukum 2 Newton dan tuliskan persamaan matematisnya!',
         'Jelaskan apa yang dimaksud dengan pasangan gaya aksi-reaksi! Beri contoh!',
         'Mengapa seorang anak yang lebih ringan lebih mudah didorong daripada orang dewasa?',
         'Jelaskan perbedaan antara gaya aksi-reaksi dan gaya resultan!'],
        # Relasional
        ['Jelaskan hubungan antara Hukum 1 dan Hukum 2 Newton dalam menjelaskan gerak benda!',
         'Mengapa gaya aksi dan reaksi tidak saling meniadakan meskipun besarnya sama?',
         'Jika massa benda diperbesar dua kali, bagaimana pengaruhnya terhadap percepatan jika gaya tetap? Jelaskan!',
         'Jelaskan mengapa kita bisa berjalan menggunakan konsep Hukum 3 Newton!',
         'Bagaimana Hukum 1 Newton menjelaskan pentingnya sabuk pengaman? Kaitkan juga dengan Hukum 2!'],
        # Extended Abstract
        ['Jelaskan secara menyeluruh prinsip kerja peluncuran roket dengan menggunakan Hukum 1, 2, dan 3 Newton!',
         'Mengapa seorang astronot di stasiun luar angkasa merasa "tanpa bobot"? Jelaskan dengan Hukum 1 Newton!',
         'Jelaskan mengapa kapal selam bisa bergerak naik dan turun di air menggunakan prinsip Hukum Newton!',
         'Dalam pertandingan tarik tambang, jelaskan mengapa salah satu tim bisa menang menggunakan Hukum 3 Newton!',
         'Jelaskan fenomena "rear-end collision" (tabrakan dari belakang) menggunakan ketiga Hukum Newton!']
    ],
    'TP3 Menganalisis': [
        # Unistruktural
        ['Jika sebuah buku bermassa 0,5 kg diam di atas meja, apa gaya-gaya yang bekerja pada buku?',
         'Sebuah bola menggelinding di lantai licin. Apakah bola akan berhenti dengan sendirinya? Mengapa?',
         'Jika kamu menarik mainan dengan gaya tetap, apa yang terjadi pada kecepatan mainan?',
         'Sebuah benda diam di lantai. Agar benda bergerak, apa yang harus dilakukan?',
         'Mengapa benda yang dilempar ke atas akhirnya jatuh kembali ke bumi?'],
        # Multistruktural
        ['Sebuah mobil bermassa 1000 kg bergerak dengan kecepatan 20 m/s. Jika sopir mengerem, analisis gaya apa yang bekerja pada mobil!',
         'Benda bermassa 5 kg dikenai gaya 25 N. Hitung percepatannya! Identifikasi Hukum Newton yang digunakan!',
         'Seorang anak mendorong tembok dengan gaya 50 N. Berapa gaya reaksi dari tembok? Analisis pasangan aksi-reaksinya!',
         'Dua benda dengan massa 2 kg dan 4 kg didorong dengan gaya yang sama. Bandingkan percepatan keduanya!',
         'Sebuah bola ditendang dengan gaya tertentu. Analisis faktor-faktor yang mempengaruhi gerak bola!'],
        # Relasional
        ['Dua benda A (3 kg) dan B (2 kg) dihubungkan tali pada bidang datar licin. Jika ditarik dengan gaya 20 N, analisis percepatan sistem dan tegangan tali!',
         'Sebuah balok diletakkan di bidang miring licin dengan sudut 30°. Analisis percepatan balok dan gaya normalnya!',
         'Sistem katrol dengan dua beban m1=4kg dan m2=2kg. Analisis percepatan sistem dan tegangan tali!',
         'Analisis gerak benda yang dilempar vertikal ke atas dengan kecepatan awal 20 m/s menggunakan Hukum Newton!',
         'Seorang bermassa 60 kg berdiri di dalam lift yang bergerak ke atas dengan percepatan 2 m/s². Analisis gaya normal yang dialami orang tersebut!'],
        # Extended Abstract
        ['Rancang analisis gaya lengkap pada sebuah mobil yang sedang berakselerasi di jalan datar. Sertakan diagram gaya, hitungan percepatan, dan identifikasi Hukum Newton yang berlaku!',
         'Evaluasi pernyataan: "Semakin besar massa roket, semakin sulit roket lepas landas." Benarkah? Analisis dengan Hukum 2 Newton!',
         'Rancang eksperimen sederhana untuk membuktikan Hukum 3 Newton menggunakan alat yang ada di sekitar sekolah!',
         'Analisis gerak seorang pemanjat tebing menggunakan ketiga Hukum Newton. Bagaimana ia bisa tetap menempel di dinding?',
         'Seorang sopir mengebut di tikungan tajam lalu mengalami kecelakaan. Analisis peristiwa ini menggunakan Hukum 1, 2, dan 3 Newton secara terintegrasi!']
    ]
}

# === BUILD PDF ===
doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM)

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(MID); canvas.setLineWidth(0.5)
    canvas.line(LM, BM+0.7*cm, PAGE_W-RM, BM+0.7*cm)
    canvas.setFont('Helvetica',8); canvas.setFillColor(GRAY)
    canvas.drawString(LM, BM+0.2*cm, 'SMA Negeri 1 Selayar — Pertanyaan Pemantik Hukum Newton Kelas XI')
    canvas.drawRightString(PAGE_W-RM, BM+0.2*cm, f'Halaman {doc.page}')
    canvas.restoreState()

story = []
story.append(Spacer(1,2.5*cm))
story.append(p('KUMPULAN PERTANYAAN PEMANTIK','title'))
story.append(p('HUKUM NEWTON — KELAS XI SEMESTER 1','title'))
story.append(Spacer(1,0.5*cm))
story.append(p('Berdasarkan Taksonomi SOLO — 5 soal per level per TP', 'tp'))
story.append(Spacer(1,0.3*cm))
info = Table([
    [Paragraph(f'<b>Sekolah:</b> SMA Negeri 1 Selayar', ST['body'])],
    [Paragraph(f'<b>Mata Pelajaran:</b> Fisika', ST['body'])],
    [Paragraph(f'<b>Kelas/Semester:</b> XI / 1', ST['body'])],
    [Paragraph(f'<b>Topik:</b> Hukum Newton (1, 2, 3)', ST['body'])],
], colWidths=[PAGE_W-LM-RM])
info.setStyle(TableStyle([('BOX',(0,0),(-1,-1),0.5,HexColor('#9BBFD4')),('BACKGROUND',(0,0),(-1,-1),LIGHT),('PADDING',(0,0),(-1,-1),8),('VALIGN',(0,0),(-1,-1),'TOP')]))
story.append(info)
story.append(Spacer(1,0.3*cm))
story.append(box('Petunjuk Penggunaan',[
    'Gunakan pertanyaan pemantik di awal pembelajaran untuk membangun rasa ingin tahu siswa.',
    'Sesuaikan level pertanyaan dengan tahap perkembangan SOLO siswa.',
    'TP1: Mengidentifikasi | TP2: Menjelaskan | TP3: Menganalisis.',
    'Setiap TP memiliki 4 level, masing-masing 5 pertanyaan.',
],YELLOW))
story.append(PageBreak())

for tp_key, levels_q in Q.items():
    story.append(section(tp_key))
    story.append(Spacer(1,0.2*cm))
    for (lv_name, lv_color), questions in zip(LEVELS, levels_q):
        story.append(pertanyaan_box(lv_name, lv_color, questions))
        story.append(Spacer(1,0.2*cm))
    story.append(PageBreak())

story.append(section('CATATAN PENGGUNAAN'))
penggunaan = [
    '<b>1. Cara menggunakan pertanyaan pemantik:</b>',
    'Sebelum memulai materi, guru mengajukan 1–2 pertanyaan dari level yang sesuai dengan kesiapan siswa. Beri waktu berpikir 10–15 detik sebelum meminta jawaban.',
    '',
    '<b>2. Peningkatan level:</b>',
    'Mulai dari level Unistruktural (Mulai Berkembang), lalu naikkan level secara bertahap sesuai respons siswa. Jangan langsung menggunakan level tinggi jika siswa belum siap.',
    '',
    '<b>3. Integrasi dengan KKTP:</b>',
    'Jawaban siswa terhadap pertanyaan pemantik dapat dijadikan bukti awal dalam KKTP. Catat level jawaban siswa pada rubrik SOLO yang sudah disediakan.',
    '',
    '<b>4. Pembelajaran joyful:</b>',
    'Selingi pertanyaan dengan diskusi ringan atau demonstrasi sederhana agar siswa merasa nyaman dan tertantang, bukan tertekan.',
]
for line in penggunaan:
    story.append(Paragraph(line, ST['body']))

doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f'PDF generated: {OUT}')
