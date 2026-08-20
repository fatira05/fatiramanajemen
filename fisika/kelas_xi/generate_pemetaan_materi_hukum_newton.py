#!/usr/bin/env python3
"""Pemetaan Materi Hukum Newton Kelas XI berdasarkan TP dan Taksonomi SOLO"""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

DARK = HexColor('#12324A'); MID = HexColor('#2D5B7A'); TEAL = HexColor('#4C86B8')
LIGHT = HexColor('#EAF3F8'); LIGHT2 = HexColor('#F7FBFE')
YELLOW = HexColor('#FFF4CC'); GREEN = HexColor('#E4F5E9'); PURPLE = HexColor('#EDE7F6'); ORANGE = HexColor('#FDE9D9')
WHITE = HexColor('#FFFFFF'); GRAY = HexColor('#666666')

OUT = Path('/home/ubuntu/materi_fisika/kelas_xi/Pemetaan_Materi_Hukum_Newton_Kelas_XI.pdf')
OUT.parent.mkdir(parents=True, exist_ok=True)

LM=1.8*cm; RM=1.8*cm; TM=1.8*cm; BM=1.8*cm
PAGE_W, PAGE_H = A4; UW = PAGE_W-LM-RM

def SS():
    s=getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t',s['Title'],fontName='Helvetica-Bold',fontSize=18,leading=22,alignment=TA_CENTER,textColor=DARK,spaceAfter=8),
        'sub': ParagraphStyle('sb',s['Normal'],fontName='Helvetica-Bold',fontSize=11,leading=14,alignment=TA_CENTER,textColor=MID,spaceAfter=6),
        'h1': ParagraphStyle('h1',s['Heading1'],fontName='Helvetica-Bold',fontSize=12,leading=15,textColor=white,backColor=DARK,spaceBefore=8,spaceAfter=6,borderPadding=(5,7,5,7)),
        'h2': ParagraphStyle('h2',s['Heading2'],fontName='Helvetica-Bold',fontSize=11,leading=14,textColor=MID,spaceBefore=6,spaceAfter=3),
        'tp': ParagraphStyle('tp',s['Normal'],fontName='Helvetica-Bold',fontSize=11,leading=14,textColor=TEAL,spaceBefore=4,spaceAfter=2),
        'body': ParagraphStyle('b',s['Normal'],fontName='Helvetica',fontSize=9.5,leading=13.5,alignment=TA_JUSTIFY,textColor=HexColor('#243238'),spaceAfter=3),
        'list': ParagraphStyle('l',s['Normal'],fontName='Helvetica',fontSize=9.5,leading=13,textColor=HexColor('#243238'),leftIndent=12,firstLineIndent=-10,bulletIndent=6,spaceAfter=2),
        'cell': ParagraphStyle('c',s['Normal'],fontName='Helvetica',fontSize=8.8,leading=12,textColor=DARK,spaceAfter=1),
        'cell_h': ParagraphStyle('ch',s['Normal'],fontName='Helvetica-Bold',fontSize=8.8,leading=12,textColor=white,alignment=TA_CENTER),
        'center': ParagraphStyle('ct',s['Normal'],fontName='Helvetica',fontSize=9,leading=12,textColor=DARK,alignment=TA_CENTER),
    }

ST = SS()
def p(t,s='body'): return Paragraph(t,ST[s])
def section(t): return Paragraph(t,ST['h1'])
def sub(t): return Paragraph(t,ST['h2'])
def bullet(t): return Paragraph(f'• {t}',ST['list'])

def box(title, lines, bg=YELLOW):
    e=[Paragraph(f'<b>{title}</b>',ST['body'])]+[Paragraph(x,ST['list']) for x in lines]
    t=Table([[e]],colWidths=[UW])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg),('BOX',(0,0),(-1,-1),0.5,HexColor('#9BBFD4')),('PADDING',(0,0),(-1,-1),8),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return t

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(MID); canvas.setLineWidth(0.5)
    canvas.line(LM,BM+0.7*cm,PAGE_W-RM,BM+0.7*cm)
    canvas.setFont('Helvetica',8); canvas.setFillColor(GRAY)
    canvas.drawString(LM,BM+0.2*cm,'SMA Negeri 1 Selayar — Pemetaan Materi Hukum Newton Kelas XI')
    canvas.drawRightString(PAGE_W-RM,BM+0.2*cm,f'Halaman {doc.page}')
    canvas.restoreState()

# === Build ===
doc = SimpleDocTemplate(str(OUT),pagesize=A4,leftMargin=LM,rightMargin=RM,topMargin=TM,bottomMargin=BM)
story=[]

# Cover
story.append(Spacer(1,3*cm))
story.append(p('PEMETAAN MATERI','title'))
story.append(p('HUKUM NEWTON — KELAS XI SEMESTER 1','title'))
story.append(Spacer(1,0.5*cm))
story.append(p('Berdasarkan TP dan Tingkatan Taksonomi SOLO','sub'))
story.append(Spacer(1,1.5*cm))
info = [
    ['Sekolah','SMA Negeri 1 Selayar'],
    ['Mata Pelajaran','Fisika'],
    ['Kelas/Semester','XI / 1'],
    ['Topik ATP','Hukum Newton (Hk 1, 2, 3)'],
    ['Jumlah TP','3 (Identifikasi, Jelaskan, Analisis)'],
    ['Pendekatan','Taksonomi SOLO: Unistruktural → Extended Abstract'],
]
data = [[Paragraph('<b>Komponen</b>',ST['cell_h']),Paragraph('<b>Keterangan</b>',ST['cell_h'])]]
for k,v in info:
    data.append([Paragraph(k,ST['cell']),Paragraph(v,ST['cell'])])
t=Table(data,colWidths=[4*cm,UW-4*cm])
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),DARK),('TEXTCOLOR',(0,0),(-1,0),white),
    ('GRID',(0,0),(-1,-1),0.4,HexColor('#9BBFD4')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
    ('PADDING',(0,0),(-1,-1),6),
    ('BACKGROUND',(0,1),(-1,-1),LIGHT2),
    ('BACKGROUND',(0,2),(-1,2),LIGHT),('BACKGROUND',(0,4),(-1,5),LIGHT)]))
story.append(t)
story.append(Spacer(1,1*cm))
story.append(box('Keterangan Warna SOLO',[
    '🟢  Unistruktural (Mulai Berkembang) — mengenali satu konsep dasar',
    '🔵  Multistruktural (Layak) — mengenali beberapa konsep terpisah',
    '🟡  Relasional (Cakap) — menghubungkan antar konsep',
    '🟣  Extended Abstract (Mahir) — transfer ke konteks baru/orisinal'
]))
story.append(PageBreak())

# ============================================================
# Mapping Table
# ============================================================
story.append(section('PETA MATERI HUKUM NEWTON BERDASARKAN TP DAN SOLO'))
story.append(Spacer(1,0.2*cm))

# Build mapping data
SOLO_LV = [
    ('Unistruktural\nMulai Berkembang', GREEN, '🟢'),
    ('Multistruktural\nLayak', LIGHT, '🔵'),
    ('Relasional\nCakap', YELLOW, '🟡'),
    ('Extended Abstract\nMahir', PURPLE, '🟣'),
]

MATERI = {
    'TP1: Mengidentifikasi': [
        [ # Unistruktural
            'Pengertian gerak dan gaya',
            'Bunyi Hukum 1 Newton (kelembaman)',
            'Bunyi Hukum 2 Newton (F=ma)',
            'Bunyi Hukum 3 Newton (aksi-reaksi)',
            'Contoh sederhana masing-masing hukum']
        ,
        [ # Multistruktural
            'Konsep kelembaman/inersia benda',
            'Hubungan gaya dan percepatan (F=ma)',
            'Pasangan gaya aksi-reaksi',
            'Contoh Hk 1: benda diam, mobil direm',
            'Contoh Hk 2: mendorong benda',
            'Contoh Hk 3: berjalan, mendorong tembok']
        ,
        [ # Relasional
            'Membedakan ketiga hukum berdasarkan situasi',
            'Menentukan hukum yang berlaku pada gambar/fenomena',
            'Kaitan antara massa dan inersia',
            'Kaitan Hk 2 dan Hk 3 dalam satu peristiwa']
        ,
        [ # Extended Abstract
            'Mengidentifikasi >1 hukum pada satu peristiwa',
            'Menemukan contoh baru di luar buku',
            'Mengidentifikasi hukum dalam peristiwa kompleks (roket, tabrakan)']
    ],
    'TP2: Menjelaskan': [
        [ # Unistruktural
            'Menjelaskan kelembaman dengan kata sendiri',
            'Menjelaskan hubungan F=ma secara kualitatif',
            'Menjelaskan aksi-reaksi sederhana']
        ,
        [ # Multistruktural
            'Menjelaskan Hk 1 + contoh (diam, GLB)',
            'Menjelaskan Hk 2 + rumus + contoh',
            'Menjelaskan Hk 3 + pasangan gaya aksi-reaksi',
            'Perbedaan gaya aksi-reaksi dan resultan gaya']
        ,
        [ # Relasional
            'Hubungan Hk 1 dan Hk 2 dalam gerak',
            'Mengapa aksi-reaksi tidak saling meniadakan',
            'Pengaruh massa thd percepatan (Hk 2)',
            'Penjelasan berjalan dengan Hk 3',
            'Penjelasan sabuk pengaman dengan Hk 1 & 2']
        ,
        [ # Extended Abstract
            'Prinsip roket (Hk 1,2,3 terintegrasi)',
            'Konsep tanpa bobot di luar angkasa (Hk 1)',
            'Fenomena tarik tambang (Hk 3)',
            'Tabrakan beruntun (Hk 1,2,3)']
    ],
    'TP3: Menganalisis': [
        [ # Unistruktural
            'Analisis gaya pada benda diam',
            'Analisis gerak benda pada lantai licin/kasar',
            'Pengaruh gaya terhadap kecepatan']
        ,
        [ # Multistruktural
            'Analisis gaya pada mobil direm',
            'Perhitungan F=ma',
            'Analisis pasangan aksi-reaksi',
            'Membandingkan percepatan 2 benda',
            'Faktor yang mempengaruhi gerak bola']
        ,
        [ # Relasional
            'Sistem dua benda dihubungkan tali',
            'Balok pada bidang miring',
            'Sistem katrol sederhana',
            'Gerak vertikal ke atas',
            'Gaya normal dalam lift bergerak']
        ,
        [ # Extended Abstract
            'Analisis gaya mobil berakselerasi + diagram',
            'Evaluasi roket lepas landas (Hk 2)',
            'Rancang eksperimen Hk 3',
            'Analisis pemanjat tebing (Hk 1,2,3)',
            'Analisis kecelakaan tikungan tajam (Hk 1,2,3)']
    ]
}

# Build table
headers = [
    '',
    Paragraph('<b>Tahap SOLO</b>', ST['cell_h']),
    Paragraph('<b>Level Capaian</b>', ST['cell_h']),
    Paragraph('<b>Cakupan Materi / Subtopik</b>', ST['cell_h']),
    Paragraph('<b>Kata Kerja & Aktivitas</b>', ST['cell_h']),
    Paragraph('<b>Jenis Soal</b>', ST['cell_h']),
]

TP_SHORT = ['TP1\nIdentifikasi','TP2\nJelaskan','TP3\nAnalisis']

for tp_idx, (tp_key, levels) in enumerate(MATERI.items()):
    story.append(sub(tp_key))
    
    data = [headers]
    for li, ((lv_name, lv_color, icon), items) in enumerate(zip(SOLO_LV, levels)):
        is_first = (li == 0)
        tp_lbl = TP_SHORT[tp_idx] if is_first else ''
        
        materi_str = '\n'.join(f'• {x}' for x in items)
        
        kata_kerja = {
            0: 'Menyebutkan, Menunjuk, Menyatakan',
            1: 'Membedakan, Mengelompokkan, Menentukan',
            2: 'Menganalisis, Menghubungkan, Mengaitkan',
            3: 'Mengevaluasi, Merancang, Menggeneralisasi',
        }
        
        jenis_soal = {
            0: 'Pertanyaan lisan, menjodohkan, benar-salah',
            1: 'Pilihan ganda, isian singkat, contoh mandiri',
            2: 'Uraian, diagram bebas, studi kasus',
            3: 'Proyek, eksperimen, analisis kompleks',
        }
        
        data.append([
            Paragraph(tp_lbl, ST['cell']),
            Paragraph(f'{icon} {lv_name.split(chr(10))[0]}', ST['cell']),
            Paragraph(lv_name.split(chr(10))[1], ST['cell']),
            Paragraph(materi_str, ST['cell']),
            Paragraph(kata_kerja[li], ST['cell']),
            Paragraph(jenis_soal[li], ST['cell']),
        ])
    
    t = Table(data, colWidths=[2.2*cm, 3.3*cm, 2.8*cm, 5.5*cm, 3.5*cm, 3.2*cm])
    style = [
        ('BACKGROUND',(0,0),(-1,0),DARK),
        ('GRID',(0,0),(-1,-1),0.35,HexColor('#9BBFD4')),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('PADDING',(0,0),(-1,-1),5),
    ]
    for li in range(4):
        lv_color = SOLO_LV[li][1]
        style.append(('BACKGROUND',(1,1+li),(-1,1+li),lv_color))
        if li == 0:
            style.append(('BACKGROUND',(0,1),(0,1),TEAL))
            style.append(('FONTNAME',(0,1),(0,1),'Helvetica-Bold'))
            style.append(('TEXTCOLOR',(0,1),(0,1),white))
    
    t.setStyle(TableStyle(style))
    story.append(t)
    story.append(Spacer(1,0.5*cm))

story.append(PageBreak())

# ============================================================
# PETA ALUR PEMBELAJARAN (Visual Flow)
# ============================================================
story.append(section('ALUR PEMBELAJARAN HUKUM NEWTON'))
story.append(Spacer(1,0.2*cm))
story.append(p('Berikut alur materi yang disarankan dari tingkat paling dasar hingga kompleks:', 'body'))
story.append(Spacer(1,0.3*cm))

alur = [
    ('TAHAP 1\nUnistruktural\n(Mulai Berkembang)', GREEN,
     ['Perkenalan Hk 1: benda diam & bergerak GLB',
      'Perkenalan Hk 2: gaya, massa, percepatan',
      'Perkenalan Hk 3: aksi = reaksi',
      'TP1: identifikasi bunyi dan contoh tiap hukum']),
    ('TAHAP 2\nMultistruktural\n(Layak)', LIGHT,
     ['Pendalaman tiap hukum dengan contoh lebih bervariasi',
      'Rumus F=ma dan penerapan hitungan sederhana',
      'Pasangan aksi-reaksi pada berbagai situasi',
      'TP1 (lanjutan) + TP2: menjelaskan tiap hukum']),
    ('TAHAP 3\nRelasional\n(Cakap)', YELLOW,
     ['Hubungan Hk 1 dan Hk 2: mengapa inersia penting',
      'Hubungan Hk 2 dan Hk 3: aksi-reaksi tidak saling tiada',
      'Soal kontekstual: lift, sabuk pengaman, bidang miring',
      'TP2 (menjelaskan) + TP3: menganalisis sistem sederhana']),
    ('TAHAP 4\nExtended Abstract\n(Mahir)', PURPLE,
     ['Integrasi 3 hukum dalam satu fenomena: roket, tabrakan',
      'Diagram gaya lengkap + argumen ilmiah',
      'Soal HOTS: evaluasi, rancang eksperimen, analisis kompleks',
      'TP3: menganalisis dan merancang pemecahan masalah']),
]

for title, color, items in alur:
    elems = [Paragraph(f'<b>{title}</b>', ST['tp'])]
    for it in items:
        elems.append(Paragraph(f'• {it}', ST['list']))
    t = Table([[elems]], colWidths=[UW])
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,-1),color),
        ('BOX',(0,0),(-1,-1),0.6,DARK),
        ('PADDING',(0,0),(-1,-1),10),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
    ]))
    story.append(t)
    story.append(Spacer(1,0.15*cm))
    # arrow between stages
    if alur.index((title,color,items)) < 3:
        story.append(Paragraph('⬇  Lanjut ke tahap berikutnya  ⬇',ST['center']))
        story.append(Spacer(1,0.1*cm))

story.append(PageBreak())

# ============================================================
# Rekomendasi Waktu per TP
# ============================================================
story.append(section('REKOMENDASI ALOKASI WAKTU'))
story.append(Spacer(1,0.2*cm))
waktu = [
    ['TP', 'Level SOLO', 'Materi Pokok', 'JP', 'Pertemuan Ke-'],
    ['TP1\nIdentifikasi', 'Uni–Multi', 'Bunyi hukum, contoh sederhana, pengenalan rumus', '2 JP', '1'],
    ['', 'Multi–Relasi', 'Klasifikasi hukum pada situasi, contoh bervariasi', '2 JP', '2'],
    ['TP2\nMenjelaskan', 'Multi–Relasi', 'Penjelasan tiap hukum, rumus F=ma, aksi-reaksi', '2 JP', '2-3'],
    ['', 'Relasi–Extended', 'Hubungan antar hukum, penjelasan terintegrasi', '2 JP', '3'],
    ['TP3\nMenganalisis', 'Multi–Relasi', 'Perhitungan F=ma, sistem 2 benda, bidang miring, katrol', '3 JP', '4-5'],
    ['', 'Extended', 'Diagram gaya, soal HOTS, evaluasi, eksperimen', '2 JP', '5'],
    [Paragraph('<b>Total</b>',ST['cell']), '', '', Paragraph('<b>15 JP</b>',ST['cell']), Paragraph('<b>5 x pertemuan</b>',ST['cell'])],
]
data_w=[]
for row in waktu:
    data_w.append([Paragraph(str(c),ST['cell_h']) if i==0 and isinstance(row[i],str) else Paragraph(str(row[i]),ST['cell'] if i>0 else ST['cell_h']) for i,c in enumerate(row)])

tw=Table(data_w,colWidths=[2.5*cm,3.2*cm,8*cm,2*cm,3.2*cm])
tw.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),DARK),
    ('TEXTCOLOR',(0,0),(-1,0),white),
    ('GRID',(0,0),(-1,-1),0.4,HexColor('#9BBFD4')),
    ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
    ('PADDING',(0,0),(-1,-1),5),
    ('BACKGROUND',(0,1),(-1,1),GREEN),
    ('BACKGROUND',(0,2),(-1,2),LIGHT),
    ('BACKGROUND',(0,3),(-1,3),LIGHT),
    ('BACKGROUND',(0,4),(-1,4),YELLOW),
    ('BACKGROUND',(0,5),(-1,5),YELLOW),
    ('BACKGROUND',(0,6),(-1,6),LIGHT2),
    ('BACKGROUND',(0,7),(-1,7),PURPLE),
    ('BACKGROUND',(0,-1),(-1,-1),DARK),
    ('TEXTCOLOR',(0,-1),(-1,-1),white),
]))
story.append(tw)
story.append(Spacer(1,0.5*cm))
story.append(box('Catatan Penting',[
    'TP1 dan TP2 dapat berjalan beriringan — mengidentifikasi sambil menjelaskan.',
    'TP3 membutuhkan lebih banyak waktu karena melibatkan hitungan dan analisis.',
    'Siswa dengan level Mahir (Extended Abstract) bisa diberikan soal pengayaan.',
    'Sesuaikan jumlah JP dengan kebutuhan dan kecepatan belajar siswa di kelas.'
]))

# Save
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f'PDF generated: {OUT}')
