#!/usr/bin/env python3
"""
Dokumen Komprehensif: TP, KKTP, Pertanyaan Pemantik, Interval Nilai Hukum Newton Kelas XI
Dibuat dengan standar fisika-profesional
"""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib import colors

# Colors for SOLO levels and general design
DARK = HexColor('#12324A')
MID = HexColor('#2D5B7A')
TEAL = HexColor('#4C86B8')
LIGHT = HexColor('#EAF3F8')
YELLOW = HexColor('#FFF4CC')
GREEN = HexColor('#E4F5E9')
PURPLE = HexColor('#EDE7F6')
GRAY = HexColor('#666666')
TEXT_COLOR = HexColor('#243238')

# Output path
OUT = Path('/home/ubuntu/materi_fisika/kelas_xi/Perangkat_Asesmen_Hukum_Newton_Kelas_XI.pdf')
OUT.parent.mkdir(parents=True, exist_ok=True)

# Margins and page dimensions
LM = 1.8 * cm
RM = 1.8 * cm
TM = 1.6 * cm
BM = 1.6 * cm
PW, PH = A4  # Page width, Page height
UW = PW - LM - RM  # Usable width

# Define Paragraph Styles
def get_styles():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t', ss['Title'], fontName='Helvetica-Bold', fontSize=18, leading=22, alignment=TA_CENTER, textColor=DARK, spaceAfter=12),
        'subtitle': ParagraphStyle('st', ss['Normal'], fontName='Helvetica-Bold', fontSize=12, leading=15, alignment=TA_CENTER, textColor=MID, spaceAfter=8),
        'h1': ParagraphStyle('h1', ss['Heading1'], fontName='Helvetica-Bold', fontSize=14, leading=17, textColor=DARK, spaceBefore=15, spaceAfter=8),
        'h2': ParagraphStyle('h2', ss['Heading2'], fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=MID, spaceBefore=10, spaceAfter=5),
        'h3': ParagraphStyle('h3', ss['Heading3'], fontName='Helvetica-Bold', fontSize=10, leading=12, textColor=TEAL, spaceBefore=8, spaceAfter=4),
        'body': ParagraphStyle('b', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=TEXT_COLOR, spaceAfter=4),
        'list_item': ParagraphStyle('li', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=TEXT_COLOR, leftIndent=0.5*cm, spaceAfter=2),
        'q_tp_title': ParagraphStyle('q_tp', ss['Normal'], fontName='Helvetica-Bold', fontSize=12, leading=15, textColor=TEAL, backColor=LIGHT, spaceBefore=8, spaceAfter=6, borderPadding=(5, 7, 5, 7), alignment=TA_CENTER),
        'q_level': ParagraphStyle('q_lv', ss['Normal'], fontName='Helvetica-Bold', fontSize=10.5, leading=13, textColor=DARK, spaceBefore=4, spaceAfter=3),
        'q_text': ParagraphStyle('q_tx', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=TEXT_COLOR, spaceAfter=3, leftIndent=6),
        'table_h': ParagraphStyle('th', ss['Normal'], fontName='Helvetica-Bold', fontSize=9, leading=11, textColor=white, alignment=TA_CENTER),
        'table_b': ParagraphStyle('tb', ss['Normal'], fontName='Helvetica', fontSize=9, leading=11, textColor=TEXT_COLOR, alignment=TA_LEFT),
        'table_b_center': ParagraphStyle('tbc', ss['Normal'], fontName='Helvetica', fontSize=9, leading=11, textColor=TEXT_COLOR, alignment=TA_CENTER),
        'table_footer': ParagraphStyle('tf', ss['Normal'], fontName='Helvetica-Oblique', fontSize=8, leading=10, textColor=GRAY, spaceBefore=5),
        'info': ParagraphStyle('info', ss['Normal'], fontName='Helvetica-Bold', fontSize=9.5, leading=12, textColor=TEXT_COLOR, spaceAfter=3),
    }

ST = get_styles()

# Page footer for all pages
def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(MID)
    canvas.setLineWidth(0.4)
    canvas.line(LM, BM + 0.6 * cm, PW - RM, BM + 0.6 * cm)
    canvas.setFont('Helvetica', 7.5)
    canvas.setFillColor(GRAY)
    canvas.drawString(LM, BM + 0.15 * cm, 'SMA Negeri 1 Selayar — Perangkat Asesmen Hukum Newton')
    canvas.drawRightString(PW - RM, BM + 0.15 * cm, f'Halaman {doc.page}')
    canvas.restoreState()

# Helper for paragraph creation
def p(text, style='body', fontName=None, fontSize=None, leading=None, alignment=None, textColor=None, backColor=None, spaceAfter=None, leftIndent=None):
    s = ST[style]
    if fontName: s.fontName = fontName
    if fontSize: s.fontSize = fontSize
    if leading: s.leading = leading
    if alignment: s.alignment = alignment
    if textColor: s.textColor = textColor
    if backColor: s.backColor = backColor
    if spaceAfter: s.spaceAfter = spaceAfter
    if leftIndent: s.leftIndent = leftIndent
    return Paragraph(text, s)

# Helper for colored sections
def make_solo_section(level_label, questions, bg_color):
    rows = []
    rows.append([p(f'<b>Level: {level_label}</b>', 'q_level')])
    for i, q_text in enumerate(questions, 1):
        rows.append([p(f'{i}. {q_text}', 'q_text')])
    
    t = Table(rows, colWidths=[UW])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), bg_color), # Level header background
        ('BOX', (0, 0), (-1, -1), 0.5, MID),
        ('GRID', (0, 0), (-1, -1), 0.25, GRAY),
        ('PADDING', (0, 0), (-1, -1), 6),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    return t

# --- DATA FOR TP, KKTP, Pertanyaan Pemantik ---
TP_DATA = {
    'TP1: MENGIDENTIFIKASI HUKUM I, II, DAN III NEWTON': {
        'KKTP': [
            '1.1 Mampu menyebutkan bunyi Hukum I, II, dan III Newton.',
            '1.2 Mampu menyebutkan rumus Hukum I, II, dan III Newton.',
            '1.3 Mampu menunjukkan penerapan Hukum I, II, dan III Newton dalam kejadian sehari-hari.'
        ],
        'Pertanyaan_Pemantik': {
            'Unistruktural (Mulai Berkembang)': {
                'color': GREEN,
                'q': ['Apa satuan SI dari gaya?', 'Apa satuan SI dari massa?', 'Apa satuan SI dari percepatan?', 'Sebutkan satu alat untuk mengukur gaya!', 'Apakah massa dan berat itu sama?']
            },
            'Multistruktural (Layak)': {
                'color': LIGHT,
                'q': ['Sebutkan rumus Hukum 1, 2, dan 3 Newton!', 'Sebutkan tiga besaran dalam Hukum II Newton!', 'Apa simbol untuk gaya? massa? percepatan?', 'Identifikasi arah gaya pada benda ditarik ke kanan!', 'Apa dimensi dari gaya?']
            },
            'Relasional (Cakap)': {
                'color': YELLOW,
                'q': ['Mengapa gaya termasuk besaran vektor?', 'Jika dua gaya berlawanan arah, bagaimana resultannya?', 'Apa yang dimaksud dengan "gaya total" (ΣF)?', 'Mengapa massa benda mempengaruhi percepatan?', 'Bagaimana hubungan antara $\\vec{F}$, $m$, dan $\\vec{a}$?']
            },
            'Extended Abstract (Mahir)': {
                'color': PURPLE,
                'q': ['Identifikasi gaya-gaya yang bekerja pada roket saat lepas landas!', 'Apa perbedaan gaya aksi pada Hk 3 dengan $\\vec{F}$ pada Hk 2?', 'Cari contoh penerapan Hk 2 Newton di rumahmu!', 'Prediksikan gerak benda jika gaya berubah terhadap waktu!', 'Mengapa berat astronot di bulan lebih kecil daripada di bumi?']
            }
        }
    },
    'TP2: MENJELASKAN HUKUM I, II, DAN III NEWTON': {
        'KKTP': [
            '2.1 Mampu menjelaskan Hukum I Newton dengan bahasa sendiri.',
            '2.2 Mampu menjelaskan Hukum II Newton (hubungan F, m, a).',
            '2.3 Mampu menjelaskan Hukum III Newton (aksi-reaksi).'
        ],
        'Pertanyaan_Pemantik': {
            'Unistruktural (Mulai Berkembang)': {
                'color': GREEN,
                'q': ['Jelaskan secara singkat apa itu gaya!', 'Jelaskan apa yang dimaksud dengan massa!', 'Jelaskan arti percepatan dalam fisika!', 'Jelaskan Hukum I Newton!', 'Jelaskan Hukum III Newton!']
            },
            'Multistruktural (Layak)': {
                'color': LIGHT,
                'q': ['Jelaskan hubungan antara $\\vec{F}$, $m$, dan $\\vec{a}$ menggunakan rumus!', 'Jelaskan mengapa massa yang lebih besar menghasilkan percepatan lebih kecil!', 'Jelaskan mengapa arah $\\vec{a}$ sama dengan arah $\\vec{F}$!', 'Jelaskan kenapa satuan gaya adalah kg·m/s²!', 'Jelaskan perbedaan antara massa dan berat!']
            },
            'Relasional (Cakap)': {
                'color': YELLOW,
                'q': ['Jelaskan hubungan Hk II Newton dengan konsep kelembaman!', 'Jelaskan mengapa benda yang lebih berat lebih sulit dipercepat!', 'Jelaskan peran massa dalam mempertahankan keadaan gerak!', 'Jelaskan mengapa resultan gaya sama dengan nol pada benda diam!', 'Hubungkan Hk II Newton dengan Hk I Newton!']
            },
            'Extended Abstract (Mahir)': {
                'color': PURPLE,
                'q': ['Jelaskan fenomena roket meluncur menggunakan Hk II Newton!', 'Jelaskan mengapa penumpang terdorong ke belakang saat mobil digas!', 'Jelaskan penerapan Hk II Newton pada kecelakaan lalu lintas!', 'Jelaskan konsep gaya, massa, dan percepatan dalam sistem katrol!', 'Jelaskan hubungan $\\Sigma F = 0$ dengan gerak lurus beraturan!']
            }
        }
    },
    'TP3: MENGANALISIS HUKUM I, II, DAN III NEWTON': {
        'KKTP': [
            '3.1 Mampu menghubungkan Hukum I Newton dan Hukum II Newton sebagai kondisi khusus ($\\Sigma F = 0$ dan $\\Sigma F = m \\cdot a$).',
            '3.2 Mampu menganalisis pengaruh variabel massa dan gaya terhadap percepatan benda dari grafik/data eksperimen.',
            '3.3 Mampu membedakan gaya aksi-reaksi (Hukum III Newton) dengan dua gaya seimbang (Hukum I Newton).'
        ],
        'Pertanyaan_Pemantik': {
            'Unistruktural (Mulai Berkembang)': {
                'color': GREEN,
                'q': ['Sebuah benda 2 kg, F=10 N, berapa $\\vec{a}$?', 'Benda 10 kg, $\\vec{a}=2$, hitung F!', 'Gaya 50 N, $\\vec{a}=5$, berapa massa?', 'Benda diam, F=0, berapa $\\vec{a}$?', 'Benda bergerak dengan kecepatan konstan. Berapa $\\Sigma F$nya?']
            },
            'Multistruktural (Layak)': {
                'color': LIGHT,
                'q': ['Dua gaya 10 N ke kanan dan 4 N ke kiri bekerja pada benda 2 kg. Hitung percepatan!', 'Benda 5 kg di bidang licin ditarik gaya 20 N. Hitung percepatan!', 'Jika massa benda 8 kg dan percepatan 3 m/s², hitung gaya total!', 'Bandingkan percepatan benda 2 kg dan 4 kg jika gaya sama 12 N!', 'Benda 6 kg bergerak dengan $v_t = 20 \\text{ m/s}$ dari diam dalam 4 s. Hitung gaya!']
            },
            'Relasional (Cakap)': {
                'color': YELLOW,
                'q': ['Dua benda $m_1=4 \\text{ kg}$ dan $m_2=6 \\text{ kg}$ dihubungkan tali melalui katrol. Hitung percepatan sistem!', 'Balok 5 kg di bidang miring 30° licin. Hitung percepatan balok!', 'Dua benda $m_1=2 \\text{ kg}$, $m_2=3 \\text{ kg}$ dihubungkan tali di bidang datar licin, ditarik $F=15 \\text{ N}$. Hitung tegangan tali!', 'Seseorang 60 kg berdiri di lift yang dipercepat ke atas 2 m/s². Hitung gaya normal!', 'Benda 4 kg ditimbang di timbangan pegas dalam lift yang dipercepat ke bawah 2 m/s². Analisis bacaan timbangan!']
            },
            'Extended Abstract (Mahir)': {
                'color': PURPLE,
                'q': ['Rancang diagram gaya lengkap pada mobil bermassa 1000 kg yang berakselerasi dengan gaya mesin 5000 N dan gesekan 1000 N!', 'Analisis gerak roket bermassa 5000 kg yang menyemburkan gas dengan gaya dorong 60.000 N!', 'Evaluasi pernyataan: "Benda dengan massa lebih besar selalu membutuhkan gaya lebih besar untuk mencapai percepatan yang sama"!', 'Jika sebuah benda bermassa 2 kg dikenai gaya yang berubah terhadap waktu mengikuti $F(t)=4t$, analisis gerak benda dari $t=0$ hingga $t=5 \\text{ detik}$!', 'Rancang sebuah soal analisis Hk II Newton yang melibatkan sistem dua benda dengan gesekan!']
            }
        }
    }
}

# --- DATA FOR INTERVAL NILAI ---
INTERVAL_DATA = {
    'general': {
        'title': 'SISTEM INTERVAL NILAI TAKSONOMI SOLO',
        'subtitle': 'HUKUM NEWTON — KELAS XI',
        'principles': [
            ('Prinsip', 'Setiap level SOLO punya rentang nilai. Siswa dinilai berdasarkan level tertinggi yang dicapai.'),
            ('Nilai 100', 'Dicapai saat siswa mampu menjawab soal level Relasional (Cakap) dengan benar.'),
            ('Nilai Bonus', 'Extended Abstract (Mahir) memberi nilai tambahan di atas 100.'),
            ('Rentang', 'Mulai Berkembang (MB): 0-55 | Layak: 56-79 | Cakap: 80-100 | Mahir: 100 + bonus')
        ],
        'rubric_headers': ['Tahap SOLO', 'Level', 'Rentang Skor', 'Nilai Akhir', 'Keterangan Capaian'],
        'rubric_data': [
            ('Unistruktural', 'Mulai Berkembang', '0 - 55', '0 - 55', 'Menyebutkan 1-2 fakta dasar'),
            ('Multistruktural', 'Layak', '56 - 79', '56 - 79', 'Menjelaskan beberapa konsep'),
            ('Relasional', 'Cakap', '80 - 100', '80 - 100', 'Menghubungkan & menganalisis'),
            ('Extended Abstract', 'Mahir', '80 - 100', '100 + bonus', 'Transfer ke konteks baru')
        ],
        'bonus_info': [
            'Setiap soal Mahir benar mendapat bonus +4 poin. Maksimal bonus = +20.',
            'Nilai akhir maksimal (dengan bonus) = 120.',
            'Rumus: Nilai Akhir = Nilai Relasional + (Jumlah Soal Mahir Benar × 4)',
            'Contoh: Siswa mendapat nilai Relasional 90, dan 3 soal Mahir benar → Nilai = 90 + (3×4) = 102'
        ]
    }
}

# --- Build the PDF ---
doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM)
story = []

# --- COVER PAGE ---
story.append(p('<b>PERANGKAT ASESMEN HUKUM NEWTON</b>', 'title'))
story.append(p('<b>(TP, KKTP, PERTANYAAN PEMANTIK, INTERVAL NILAI)</b>', 'title'))
story.append(p('Kelas XI SMA Negeri 1 Selayar', 'subtitle'))
story.append(p('Kurikulum Merdeka', 'subtitle'))
story.append(Spacer(1, 3*cm))

# Teacher and Principal Info
table_data = [
    [p('Disusun Oleh:', 'info'), p('Disahkan Oleh:', 'info')],
    [p('<b>Indah Resty Norwita, S.Pd</b>', 'info'), p('<b>Joshua Ginting, S.Pd</b>', 'info')],
    [p('NIP. 199301132019032003', 'info'), p('NIP. 197004071993011002', 'info')],
    [Spacer(1, 1.5*cm), Spacer(1, 1.5*cm)],
    [p('<b>Guru Mata Pelajaran Fisika</b>', 'info'), p('<b>Kepala Sekolah</b>', 'info')]
]
info_table = Table(table_data, colWidths=[UW/2, UW/2], rowHeights=[None, None, None, 1.5*cm, None])
info_table.setStyle(TableStyle([
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 0.1*cm),
]))
story.append(info_table)
story.append(PageBreak())

# --- TP & KKTP SECTIONS ---
for tp_key, tp_content in TP_DATA.items():
    story.append(p(f'<b>{tp_key}</b>', 'h1'))
    story.append(p('<b>Kriteria Ketercapaian Tujuan Pembelajaran (KKTP):</b>', 'h2'))
    for kktp_item in tp_content['KKTP']:
        story.append(p(f'- {kktp_item}', 'list_item'))
    story.append(Spacer(1, 0.5*cm))
    story.append(PageBreak())

# --- PERTANYAAN PEMANTIK SECTIONS ---
story.append(p('<b>KUMPULAN PERTANYAAN PEMANTIK HUKUM NEWTON</b>', 'h1'))
story.append(p('Kelas XI SMA Negeri 1 Selayar', 'subtitle'))
story.append(Spacer(1, 0.5*cm))

# Legend for colors
legend_data = [
    [p('🟢 Unistruktural (Mulai Berkembang)', 'q_level'), p('🔵 Multistruktural (Layak)', 'q_level'),
     p('🟡 Relasional (Cakap)', 'q_level'), p('🟣 Extended Abstract (Mahir)', 'q_level')]
]
legend_table = Table(legend_data, colWidths=[UW/4]*4)
legend_table.setStyle(TableStyle([
    ('BOX', (0, 0), (-1, -1), 0.5, MID),
    ('INNERGRID', (0, 0), (-1, -1), 0.25, GRAY),
    ('BACKGROUND', (0, 0), (-1, -1), LIGHT),
    ('PADDING', (0, 0), (-1, -1), 4),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
]))
story.append(legend_table)
story.append(Spacer(1, 0.5*cm))

for tp_key, tp_content in TP_DATA.items():
    story.append(p(f'<b>{tp_key}</b>', 'q_tp_title'))
    story.append(Spacer(1, 0.2*cm))
    for level_name, level_content in tp_content['Pertanyaan_Pemantik'].items():
        story.append(KeepTogether(
            make_solo_section(level_name, level_content['q'], level_content['color'])
        ))
        story.append(Spacer(1, 0.3*cm))
    story.append(PageBreak())

# --- INTERVAL NILAI SECTION ---
story.append(p('<b>SISTEM INTERVAL NILAI TAKSONOMI SOLO</b>', 'h1'))
story.append(p('Hukum Newton — Kelas XI SMA Negeri 1 Selayar', 'subtitle'))
story.append(Spacer(1, 0.5*cm))

# Principles Table
principles_data = [[p(k, 'table_h', textColor=white, backColor=TEAL), p(v, 'table_b', backColor=LIGHT)] for k,v in INTERVAL_DATA['general']['principles']]
principles_table = Table(principles_data, colWidths=[UW*0.25, UW*0.75])
principles_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, -1), LIGHT),
    ('GRID', (0, 0), (-1, -1), 0.5, MID),
    ('BOX', (0, 0), (-1, -1), 0.5, MID),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('TOPPADDING', (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ('BACKGROUND', (0,0),(0,-1), TEAL), ('TEXTCOLOR',(0,0),(0,-1), white),
]))
story.append(principles_table)
story.append(Spacer(1, 0.8*cm))

# Rubric Table
rubric_headers = [p(h, 'table_h') for h in INTERVAL_DATA['general']['rubric_headers']]
rubric_data_rows = [rubric_headers]
for i, (tahap, level, skor, nilai, ket) in enumerate(INTERVAL_DATA['general']['rubric_data']):
    bg_color = [GREEN, LIGHT, YELLOW, PURPLE][i]
    row = [
        p(tahap, 'table_b_center', backColor=bg_color, textColor='000000', fontName='Helvetica-Bold'),
        p(level, 'table_b_center', backColor=bg_color, textColor='000000'),
        p(skor, 'table_b_center', backColor=bg_color, textColor='000000'),
        p(nilai, 'table_b_center', backColor=bg_color, textColor='000000', fontName='Helvetica-Bold'),
        p(ket, 'table_b', backColor=bg_color, textColor='000000'),
    ]
    rubric_data_rows.append(row)

rubric_table = Table(rubric_data_rows, colWidths=[UW*0.18, UW*0.2, UW*0.12, UW*0.15, UW*0.35])
rubric_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), DARK),
    ('TEXTCOLOR', (0, 0), (-1, 0), white),
    ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('GRID', (0, 0), (-1, -1), 0.5, MID),
    ('BOX', (0, 0), (-1, -1), 0.5, MID),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4), ('TOPPADDING', (0,0), (-1,-1), 4),
]))
story.append(rubric_table)
story.append(Spacer(1, 0.8*cm))

# Bonus Info
story.append(p('<b>SISTEM NILAI BONUS (LEVEL EXTENDED ABSTRACT)</b>', 'h2'))
for bonus_item in INTERVAL_DATA['general']['bonus_info']:
    story.append(p(f'- {bonus_item}', 'list_item'))
story.append(PageBreak())

# Build the document
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f'PDF generated: {OUT}')
