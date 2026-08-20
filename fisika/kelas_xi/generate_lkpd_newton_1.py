#!/usr/bin/env python3
"""
LKPD Hukum Newton Pertemuan 1 — Pengenalan Hukum 1, 2, 3 Newton
Dirancang menarik untuk peserta didik, berbasis Taksonomi SOLO
"""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

OUT = Path('/home/ubuntu/materi_fisika/kelas_xi/LKPD_Hukum_Newton_Pertemuan_1.pdf')
OUT.parent.mkdir(parents=True, exist_ok=True)

DARK=HexColor('#12324A'); MID=HexColor('#2D5B7A'); TEAL=HexColor('#4C86B8')
LIGHT=HexColor('#EAF3F8'); LIGHT2=HexColor('#F7FBFE')
YELLOW=HexColor('#FFF4CC'); GREEN=HexColor('#E4F5E9'); PURPLE=HexColor('#EDE7F6')
ORANGE=HexColor('#FDE9D9'); PINK=HexColor('#FCE4EC')
GRAY=HexColor('#666666'); TEXT=HexColor('#243238')

LM=1.6*cm; RM=1.6*cm; TM=1.5*cm; BM=1.5*cm
PW,PH=A4; UW=PW-LM-RM

def SS():
    s=getSampleStyleSheet()
    return {
        'title':ParagraphStyle('t',s['Title'],fontName='Helvetica-Bold',fontSize=18,leading=22,alignment=TA_CENTER,textColor=DARK,spaceAfter=4),
        'sub':ParagraphStyle('sb',s['Normal'],fontName='Helvetica-Bold',fontSize=12,leading=15,alignment=TA_CENTER,textColor=TEAL,spaceAfter=6),
        'h1':ParagraphStyle('h1',s['Heading1'],fontName='Helvetica-Bold',fontSize=12,leading=15,textColor=white,backColor=DARK,spaceBefore=6,spaceAfter=5,borderPadding=(4,6,4,6)),
        'h2':ParagraphStyle('h2',s['Heading2'],fontName='Helvetica-Bold',fontSize=11,leading=14,textColor=MID,spaceBefore=5,spaceAfter=3),
        'body':ParagraphStyle('b',s['Normal'],fontName='Helvetica',fontSize=10,leading=14,alignment=TA_JUSTIFY,textColor=TEXT,spaceAfter=4),
        'small':ParagraphStyle('sm',s['Normal'],fontName='Helvetica',fontSize=9,leading=12,textColor=TEXT,spaceAfter=2),
        'bullet':ParagraphStyle('bl',s['Normal'],fontName='Helvetica',fontSize=10,leading=13,textColor=TEXT,leftIndent=12,firstLineIndent=-10,spaceAfter=3),
        'center':ParagraphStyle('ct',s['Normal'],fontName='Helvetica',fontSize=10,leading=13,textColor=TEXT,alignment=TA_CENTER,spaceAfter=3),
        'cell':ParagraphStyle('cl',s['Normal'],fontName='Helvetica',fontSize=9,leading=12,textColor=TEXT),
        'cell_h':ParagraphStyle('ch',s['Normal'],fontName='Helvetica-Bold',fontSize=9,leading=12,textColor=white,alignment=TA_CENTER),
        'ans':ParagraphStyle('ans',s['Normal'],fontName='Helvetica',fontSize=9.5,leading=20,textColor=HexColor('#888888')),
    }
ST=SS()
def p(t,s='body'): return Paragraph(t,ST[s])
def section(t): return Paragraph(t,ST['h1'])
def sub(t): return Paragraph(t,ST['h2'])
def bullet(t): return Paragraph(f'• {t}',ST['bullet'])

def box(title,lines,bg=YELLOW,border=HexColor('#D5B64B')):
    e=[Paragraph(f'<b>{title}</b>',ST['body'])]+[Paragraph(x,ST['small']) for x in lines]
    t=Table([[e]],colWidths=[UW])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg),('BOX',(0,0),(-1,-1),0.7,border),('PADDING',(0,0),(-1,-1),8),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return t

def answer_lines(n=3):
    """Generate blank lines for student answers"""
    lines = []
    for _ in range(n):
        lines.append(Paragraph('..............................................................................................................................................', ST['ans']))
    return lines

def footer(cv,doc):
    cv.saveState()
    cv.setStrokeColor(MID); cv.setLineWidth(0.4)
    cv.line(LM,BM+0.6*cm,PW-RM,BM+0.6*cm)
    cv.setFont('Helvetica',7.5); cv.setFillColor(GRAY)
    cv.drawString(LM,BM+0.15*cm,'SMA Negeri 1 Selayar — LKPD Hukum Newton Pertemuan 1')
    cv.drawRightString(PW-RM,BM+0.15*cm,f'Halaman {doc.page}')
    cv.restoreState()

doc=SimpleDocTemplate(str(OUT),pagesize=A4,leftMargin=LM,rightMargin=RM,topMargin=TM,bottomMargin=BM)
story=[]

# ============================================================
# HALAMAN 1: COVER + IDENTITAS
# ============================================================
# Header banner
hdr=Table([[Paragraph('<b>LEMBAR KERJA PESERTA DIDIK (LKPD)</b>',ST['cell_h'])]],colWidths=[UW])
hdr.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),DARK),('PADDING',(0,0),(-1,-1),8),('ALIGN',(0,0),(-1,-1),'CENTER')]))
story.append(hdr)
story.append(Spacer(1,0.2*cm))

story.append(p('HUKUM NEWTON','title'))
story.append(p('Pertemuan 1: Pengenalan Hukum 1, 2, dan 3 Newton','sub'))
story.append(Spacer(1,0.3*cm))

# Identitas siswa
id_t=Table([
    [Paragraph('<b>Nama Siswa</b>',ST['cell']),Paragraph('.......................................................................',ST['cell'])],
    [Paragraph('<b>Kelas / No. Absen</b>',ST['cell']),Paragraph('.......................................................................',ST['cell'])],
    [Paragraph('<b>Kelompok</b>',ST['cell']),Paragraph('.......................................................................',ST['cell'])],
    [Paragraph('<b>Tanggal</b>',ST['cell']),Paragraph('.......................................................................',ST['cell'])],
],colWidths=[4*cm,UW-4*cm])
id_t.setStyle(TableStyle([('BOX',(0,0),(-1,-1),0.6,TEAL),('GRID',(0,0),(-1,-1),0.3,HexColor('#B7CBD8')),('BACKGROUND',(0,0),(0,-1),LIGHT),('PADDING',(0,0),(-1,-1),6),('VALIGN',(0,0),(-1,-1),'MIDDLE')]))
story.append(id_t)
story.append(Spacer(1,0.4*cm))

# Info box
story.append(box('📚 Tujuan Pembelajaran Pertemuan 1',[
    '1. Mengidentifikasi bunyi Hukum 1, 2, dan 3 Newton.',
    '2. Menjelaskan konsep kelembaman (inersia) dengan kata sendiri.',
    '3. Memberikan contoh penerapan Hukum Newton dalam kehidupan sehari-hari.',
],bg=GREEN,border=HexColor('#6DAA5C')))
story.append(Spacer(1,0.3*cm))

story.append(box('💡 Petunjuk Pengerjaan',[
    '• Bacalah setiap instruksi dengan teliti sebelum menjawab.',
    '• Diskusikan dengan kelompok, tetapi tuliskan jawaban dengan bahasa sendiri.',
    '• Gunakan buku catatan atau sumber belajar jika diperlukan.',
    '• Jangan ragu bertanya kepada guru jika ada yang kurang jelas.',
],bg=YELLOW,border=HexColor('#D5B64B')))
story.append(PageBreak())

# ============================================================
# HALAMAN 2: KEGIATAN 1 — AYO AMATI (Unistruktural)
# ============================================================
keg1=Table([[Paragraph('<b>🔍 KEGIATAN 1: AYO AMATI!</b>',ST['cell_h']),Paragraph('Level: Mulai Berkembang',ST['cell_h'])]],colWidths=[UW*0.7,UW*0.3])
keg1.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),TEAL),('PADDING',(0,0),(-1,-1),6),('ALIGN',(0,0),(-1,-1),'CENTER')]))
story.append(keg1)
story.append(Spacer(1,0.3*cm))

story.append(p('<b>Fenomena 1:</b> Bayangkan kamu sedang naik bus. Tiba-tiba sopir mengerem mendadak.'))
story.append(p('<b>Fenomena 2:</b> Kamu meletakkan buku di atas meja. Buku tetap diam meskipun tidak dipegang.'))
story.append(p('<b>Fenomena 3:</b> Saat kamu mendorong tembok, telapak tanganmu terasa sakit.'))
story.append(Spacer(1,0.2*cm))

obs=Table([
    [Paragraph('<b>No</b>',ST['cell_h']),Paragraph('<b>Fenomena</b>',ST['cell_h']),Paragraph('<b>Apa yang Terjadi?</b>',ST['cell_h']),Paragraph('<b>Menurutmu, Mengapa?</b>',ST['cell_h'])],
    ['1','Bus direm mendadak','',''],
    ['2','Buku diam di atas meja','',''],
    ['3','Mendorong tembok','',''],
],colWidths=[1*cm,4*cm,5.3*cm,5.3*cm])
obs.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),DARK),('TEXTCOLOR',(0,0),(-1,0),white),('GRID',(0,0),(-1,-1),0.4,HexColor('#9BBFD4')),('PADDING',(0,0),(-1,-1),5),('VALIGN',(0,0),(-1,-1),'TOP'),('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),9),('BACKGROUND',(0,1),(-1,1),LIGHT2),('BACKGROUND',(0,2),(-1,2),LIGHT),('BACKGROUND',(0,3),(-1,3),LIGHT2),('ROWHEIGHT',(0,1),(-1,-1),60)]))
story.append(obs)
story.append(Spacer(1,0.3*cm))

story.append(box('🧠 Tahukah Kamu?',[
    'Ketiga fenomena di atas dapat dijelaskan oleh Hukum Newton!',
    'Fenomena 1 → Hukum 1 Newton (Kelembaman)',
    'Fenomena 2 → Hukum 1 Newton (Benda diam tetap diam jika resultan gaya nol)',
    'Fenomena 3 → Hukum 3 Newton (Aksi = Reaksi)',
],bg=ORANGE,border=HexColor('#D58B5A')))
story.append(PageBreak())

# ============================================================
# HALAMAN 3: KEGIATAN 2 — AYO CARI TAHU (Multistruktural)
# ============================================================
keg2=Table([[Paragraph('<b>📖 KEGIATAN 2: AYO CARI TAHU!</b>',ST['cell_h']),Paragraph('Level: Layak',ST['cell_h'])]],colWidths=[UW*0.7,UW*0.3])
keg2.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),MID),('PADDING',(0,0),(-1,-1),6),('ALIGN',(0,0),(-1,-1),'CENTER')]))
story.append(keg2)
story.append(Spacer(1,0.3*cm))

story.append(p('Bacalah ringkasan materi berikut, lalu lengkapi tabel di bawahnya.'))
story.append(Spacer(1,0.2*cm))

# Mini materi boxes
for hk,bunyi,rumus,contoh,bg in [
    ('HUKUM 1 NEWTON','Setiap benda akan tetap diam atau bergerak lurus beraturan jika resultan gaya yang bekerja padanya sama dengan nol.','ΣF = 0','Buku diam di meja, penumpang terdorong saat bus direm.',GREEN),
    ('HUKUM 2 NEWTON','Percepatan sebuah benda sebanding dengan gaya total yang bekerja dan berbanding terbalik dengan massanya.','F = m × a','Mendorong gerobak kosong vs penuh, menendang bola.',LIGHT),
    ('HUKUM 3 NEWTON','Jika benda A memberikan gaya pada benda B, maka benda B akan memberikan gaya yang sama besar tetapi berlawanan arah pada benda A.','F aksi = −F reaksi','Mendorong tembok, roket meluncur, berenang.',PURPLE),
]:
    mini=Table([
        [Paragraph(f'<b>{hk}</b>',ST['cell_h'])],
        [Paragraph(f'<b>Bunyi:</b> {bunyi}',ST['small'])],
        [Paragraph(f'<b>Rumus:</b> {rumus}',ST['small'])],
        [Paragraph(f'<b>Contoh:</b> {contoh}',ST['small'])],
    ],colWidths=[UW])
    mini.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),DARK),('TEXTCOLOR',(0,0),(-1,0),white),('BACKGROUND',(0,1),(-1,-1),bg),('BOX',(0,0),(-1,-1),0.5,HexColor('#9BBFD4')),('PADDING',(0,0),(-1,-1),6),('VALIGN',(0,0),(-1,-1),'TOP')]))
    story.append(mini)
    story.append(Spacer(1,0.15*cm))

story.append(Spacer(1,0.2*cm))
story.append(sub('Lengkapi Tabel Berikut!'))
isi=Table([
    [Paragraph('<b>No</b>',ST['cell_h']),Paragraph('<b>Hukum Newton</b>',ST['cell_h']),Paragraph('<b>Bunyi (tulis dengan kata sendiri)</b>',ST['cell_h']),Paragraph('<b>Contoh dalam Kehidupan</b>',ST['cell_h'])],
    ['1','Hukum 1','',''],
    ['2','Hukum 2','',''],
    ['3','Hukum 3','',''],
],colWidths=[1*cm,3*cm,6.3*cm,5.3*cm])
isi.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),DARK),('TEXTCOLOR',(0,0),(-1,0),white),('GRID',(0,0),(-1,-1),0.4,HexColor('#9BBFD4')),('PADDING',(0,0),(-1,-1),5),('VALIGN',(0,0),(-1,-1),'TOP'),('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),9),('BACKGROUND',(0,1),(-1,1),LIGHT2),('BACKGROUND',(0,2),(-1,2),LIGHT),('BACKGROUND',(0,3),(-1,3),LIGHT2),('ROWHEIGHT',(0,1),(-1,-1),55)]))
story.append(isi)
story.append(PageBreak())

# ============================================================
# HALAMAN 4: KEGIATAN 3 — AYO BERPIKIR (Relasional)
# ============================================================
keg3=Table([[Paragraph('<b>🤔 KEGIATAN 3: AYO BERPIKIR!</b>',ST['cell_h']),Paragraph('Level: Cakap',ST['cell_h'])]],colWidths=[UW*0.7,UW*0.3])
keg3.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),TEAL),('PADDING',(0,0),(-1,-1),6),('ALIGN',(0,0),(-1,-1),'CENTER')]))
story.append(keg3)
story.append(Spacer(1,0.3*cm))

story.append(p('Jawablah pertanyaan berikut dengan menghubungkan konsep Hukum Newton yang telah kamu pelajari.'))
story.append(Spacer(1,0.2*cm))

soal_cakap=[
    'Seorang penumpang berdiri di bus tanpa pegangan. Saat bus berbelok ke kanan, penumpang terdorong ke kiri. Hukum Newton mana yang menjelaskan peristiwa ini? Mengapa?',
    'Jika kamu mendorong meja dengan gaya 20 N dan temanmu mendorong dari arah berlawanan dengan gaya 20 N, apa yang terjadi pada meja? Hukum Newton mana yang berlaku? Jelaskan!',
    'Saat kamu berenang, tanganmu mendorong air ke belakang. Mengapa tubuhmu bergerak ke depan? Hubungkan jawabanmu dengan Hukum Newton!',
    'Perhatikan gambar di bawah ini (bayangkan): sebuah bola ditendang. Bola bergerak cepat, lalu perlahan melambat dan berhenti. Hukum Newton mana yang menjelaskan mengapa bola melambat? Apa yang menyebabkannya?',
]

for i,soal in enumerate(soal_cakap,1):
    soal_box=Table([
        [Paragraph(f'<b>Soal {i}</b>',ST['cell_h'])],
        [Paragraph(soal,ST['body'])],
        [Paragraph('Jawaban:',ST['body'])],
        [Paragraph('...............................................................................................................................................',ST['ans'])],
        [Paragraph('...............................................................................................................................................',ST['ans'])],
        [Paragraph('...............................................................................................................................................',ST['ans'])],
    ],colWidths=[UW])
    bg_c=[YELLOW,GREEN,LIGHT,ORANGE][i-1]
    soal_box.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),TEAL),('TEXTCOLOR',(0,0),(-1,0),white),('BACKGROUND',(0,1),(0,1),bg_c),('BOX',(0,0),(-1,-1),0.4,HexColor('#9BBFD4')),('PADDING',(0,0),(-1,-1),6),('VALIGN',(0,0),(-1,-1),'TOP')]))
    story.append(soal_box)
    story.append(Spacer(1,0.15*cm))

story.append(PageBreak())

# ============================================================
# HALAMAN 5: KEGIATAN 4 — AYO TANTANG DIRIMU (Extended Abstract)
# ============================================================
keg4=Table([[Paragraph('<b>🚀 KEGIATAN 4: AYO TANTANG DIRIMU!</b>',ST['cell_h']),Paragraph('Level: Mahir',ST['cell_h'])]],colWidths=[UW*0.7,UW*0.3])
keg4.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),DARK),('PADDING',(0,0),(-1,-1),6),('ALIGN',(0,0),(-1,-1),'CENTER')]))
story.append(keg4)
story.append(Spacer(1,0.3*cm))

story.append(p('Untuk siswa yang ingin tantangan lebih! Jawab pertanyaan berikut dengan analisis mendalam.'))
story.append(Spacer(1,0.2*cm))

tantangan=[
    ('🚗 Tantangan 1: Kecelakaan Lalu Lintas',
     'Sebuah mobil melaju kencang lalu menabrak pohon. Pengemudi yang tidak memakai sabuk pengaman terlempar ke depan. Jelaskan peristiwa ini menggunakan Hukum 1 dan Hukum 2 Newton sekaligus! Mengapa sabuk pengaman sangat penting?'),
    ('🚀 Tantangan 2: Peluncuran Roket',
     'Saat roket diluncurkan, gas panas disemburkan ke bawah dengan kecepatan tinggi, dan roket bergerak ke atas. Identifikasi dan jelaskan Hukum 1, 2, DAN 3 Newton yang bekerja pada peristiwa ini!'),
    ('💡 Tantangan 3: Buat Contoh Sendiri',
     'Carilah SATU peristiwa di sekitar sekolah atau rumahmu yang melibatkan ketiga Hukum Newton sekaligus. Jelaskan masing-masing hukum yang berlaku!'),
]

for judul,isi_t in tantangan:
    t_box=Table([
        [Paragraph(f'<b>{judul}</b>',ST['cell_h'])],
        [Paragraph(isi_t,ST['body'])],
        [Paragraph('<b>Jawaban:</b>',ST['body'])],
        [Paragraph('...............................................................................................................................................',ST['ans'])],
        [Paragraph('...............................................................................................................................................',ST['ans'])],
        [Paragraph('...............................................................................................................................................',ST['ans'])],
        [Paragraph('...............................................................................................................................................',ST['ans'])],
    ],colWidths=[UW])
    t_box.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),DARK),('TEXTCOLOR',(0,0),(-1,0),white),('BACKGROUND',(0,1),(0,1),PURPLE),('BOX',(0,0),(-1,-1),0.5,HexColor('#9BBFD4')),('PADDING',(0,0),(-1,-1),6),('VALIGN',(0,0),(-1,-1),'TOP')]))
    story.append(t_box)
    story.append(Spacer(1,0.15*cm))

story.append(PageBreak())

# ============================================================
# HALAMAN 6: REFLEKSI + PENILAIAN DIRI
# ============================================================
refl=Table([[Paragraph('<b>✨ REFLEKSI DIRI</b>',ST['cell_h'])]],colWidths=[UW])
refl.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),TEAL),('PADDING',(0,0),(-1,-1),6),('ALIGN',(0,0),(-1,-1),'CENTER')]))
story.append(refl)
story.append(Spacer(1,0.3*cm))

story.append(p('Jawablah pertanyaan refleksi berikut dengan jujur.'))
story.append(Spacer(1,0.2*cm))

refleksi=[
    'Apa hal paling menarik yang kamu pelajari hari ini tentang Hukum Newton?',
    'Bagian mana yang masih membingungkan? Apa yang akan kamu lakukan untuk memahaminya?',
    'Berikan satu contoh penerapan Hukum Newton yang kamu temukan di perjalanan dari rumah ke sekolah!',
]

for i,r in enumerate(refleksi,1):
    story.append(Paragraph(f'<b>{i}.</b> {r}',ST['body']))
    for _ in range(2):
        story.append(Paragraph('...............................................................................................................................................',ST['ans']))
    story.append(Spacer(1,0.2*cm))

story.append(Spacer(1,0.3*cm))

# Penilaian diri SOLO
story.append(sub('Penilaian Diri: Di Level Mana Kamu Hari Ini?'))
story.append(p('Beri tanda ✓ pada level yang menurutmu paling sesuai dengan pemahamanmu hari ini.'))

pd_t=Table([
    [Paragraph('<b>Level</b>',ST['cell_h']),Paragraph('<b>Deskripsi</b>',ST['cell_h']),Paragraph('<b>✓</b>',ST['cell_h'])],
    [Paragraph('🟢 Mulai Berkembang',ST['cell']),Paragraph('Aku baru bisa menyebutkan bunyi satu Hukum Newton.',ST['cell']),Paragraph('☐',ST['center'])],
    [Paragraph('🔵 Layak',ST['cell']),Paragraph('Aku bisa menyebutkan dan menjelaskan ketiga Hukum Newton.',ST['cell']),Paragraph('☐',ST['center'])],
    [Paragraph('🟡 Cakap',ST['cell']),Paragraph('Aku bisa menghubungkan Hukum Newton dengan peristiwa nyata.',ST['cell']),Paragraph('☐',ST['center'])],
    [Paragraph('🟣 Mahir',ST['cell']),Paragraph('Aku bisa menganalisis suatu peristiwa menggunakan lebih dari satu Hukum Newton.',ST['cell']),Paragraph('☐',ST['center'])],
],colWidths=[4.5*cm,9*cm,2.1*cm])
pd_t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),DARK),('TEXTCOLOR',(0,0),(-1,0),white),
    ('GRID',(0,0),(-1,-1),0.4,HexColor('#9BBFD4')),('PADDING',(0,0),(-1,-1),6),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
    ('BACKGROUND',(0,1),(-1,1),GREEN),('BACKGROUND',(0,2),(-1,2),LIGHT),
    ('BACKGROUND',(0,3),(-1,3),YELLOW),('BACKGROUND',(0,4),(-1,4),PURPLE),
    ('FONTSIZE',(-1,1),(-1,-1),16)]))
story.append(pd_t)
story.append(Spacer(1,0.4*cm))

# Footer catatan guru
story.append(box('📝 Catatan Guru',[
    '.............................................................................................................................................................',
    '.............................................................................................................................................................',
    '.............................................................................................................................................................',
],bg=PINK,border=HexColor('#E57373')))

# Build
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f'LKPD generated: {OUT}')
