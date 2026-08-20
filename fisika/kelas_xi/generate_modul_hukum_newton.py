#!/usr/bin/env python3
"""
Modul Ajar Hukum Newton Kelas XI Semester 1
dengan pemetaan materi berdasarkan TP & SOLO
"""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors

OUT = Path('/home/ubuntu/materi_fisika/kelas_xi/Modul_Ajar_Hukum_Newton_Kelas_XI.pdf')
OUT.parent.mkdir(parents=True, exist_ok=True)

DARK=HexColor('#12324A'); MID=HexColor('#2D5B7A'); TEAL=HexColor('#4C86B8')
LIGHT=HexColor('#EAF3F8'); LIGHT2=HexColor('#F7FBFE')
YELLOW=HexColor('#FFF4CC'); GREEN=HexColor('#E4F5E9'); PURPLE=HexColor('#EDE7F6'); ORANGE=HexColor('#FDE9D9')
WHITE=HexColor('#FFFFFF'); GRAY=HexColor('#666666')

LM=1.8*cm; RM=1.8*cm; TM=1.8*cm; BM=1.8*cm
PAGE_W,PAGE_H=A4; UW=PAGE_W-LM-RM

def SS():
    s=getSampleStyleSheet()
    return {
        'title':ParagraphStyle('t',s['Title'],fontName='Helvetica-Bold',fontSize=18,leading=22,alignment=TA_CENTER,textColor=DARK,spaceAfter=6),
        'sub':ParagraphStyle('sb',s['Normal'],fontName='Helvetica-Bold',fontSize=11,leading=14,alignment=TA_CENTER,textColor=MID,spaceAfter=4),
        'h1':ParagraphStyle('h1',s['Heading1'],fontName='Helvetica-Bold',fontSize=12,leading=15,textColor=white,backColor=DARK,spaceBefore=8,spaceAfter=6,borderPadding=(5,7,5,7)),
        'h2':ParagraphStyle('h2',s['Heading2'],fontName='Helvetica-Bold',fontSize=11,leading=14,textColor=MID,spaceBefore=6,spaceAfter=3),
        'body':ParagraphStyle('b',s['Normal'],fontName='Helvetica',fontSize=9.5,leading=13.5,alignment=TA_JUSTIFY,textColor=HexColor('#243238'),spaceAfter=4),
        'list':ParagraphStyle('l',s['Normal'],fontName='Helvetica',fontSize=9.5,leading=13,textColor=HexColor('#243238'),leftIndent=12,firstLineIndent=-10,spaceAfter=3),
        'cell':ParagraphStyle('c',s['Normal'],fontName='Helvetica',fontSize=8.8,leading=12,textColor=HexColor('#243238')),
        'cell_h':ParagraphStyle('ch',s['Normal'],fontName='Helvetica-Bold',fontSize=8.8,leading=12,textColor=white,alignment=TA_CENTER),
        'center':ParagraphStyle('ctr',s['Normal'],fontName='Helvetica',fontSize=9.5,leading=12,textColor=DARK,alignment=TA_CENTER),
    }
ST=SS()

def p(t,s='body'): return Paragraph(t,ST[s])
def section(t): return Paragraph(t,ST['h1'])
def sub(t): return Paragraph(t,ST['h2'])
def bullet(t): return Paragraph(f'• {t}',ST['list'])

def info_box(title,lines,bg=YELLOW):
    e=[Paragraph(f'<b>{title}</b>',ST['body'])]+[Paragraph(x,ST['list']) for x in lines]
    t=Table([[e]],colWidths=[UW])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg),('BOX',(0,0),(-1,-1),0.5,HexColor('#9BBFD4')),('PADDING',(0,0),(-1,-1),8),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return t

def mytable(headers,rows,col_widths,bg_rows=None,bg_header=DARK):
    data=[headers]+rows
    t=Table(data,colWidths=col_widths,repeatRows=1)
    style=[('BACKGROUND',(0,0),(-1,0),bg_header),('TEXTCOLOR',(0,0),(-1,0),white),('GRID',(0,0),(-1,-1),0.35,HexColor('#9BBFD4')),('VALIGN',(0,0),(-1,-1),'TOP'),('PADDING',(0,0),(-1,-1),4)]
    if bg_rows:
        for i,bg in enumerate(bg_rows):
            if bg: style.append(('BACKGROUND',(0,i+1),(-1,i+1),bg))
    t.setStyle(TableStyle(style))
    return t

def footer(cv,doc):
    cv.saveState()
    cv.setStrokeColor(MID); cv.setLineWidth(0.5)
    cv.line(LM,BM+0.7*cm,PAGE_W-RM,BM+0.7*cm)
    cv.setFont('Helvetica',8); cv.setFillColor(GRAY)
    cv.drawString(LM,BM+0.2*cm,'SMA Negeri 1 Selayar — Modul Ajar Hukum Newton Kelas XI')
    cv.drawRightString(PAGE_W-RM,BM+0.2*cm,f'Halaman {doc.page}')
    cv.restoreState()

doc=SimpleDocTemplate(str(OUT),pagesize=A4,leftMargin=LM,rightMargin=RM,topMargin=TM,bottomMargin=BM)
story=[]

# ============ COVER ============
story.append(Spacer(1,3*cm))
story.append(p('MODUL AJAR FISIKA','title'))
story.append(p('HUKUM NEWTON','title'))
story.append(p('KELAS XI SEMESTER 1','sub'))
story.append(Spacer(1,1*cm))

cover_t=Table([
    [Paragraph('<b>IDENTITAS PENYUSUN</b>',ST['cell_h'])],
    [Paragraph(f'<b>Nama Guru Mapel</b><br/>..........................',ST['body'])],
    [Paragraph(f'<b>NIP</b><br/>..........................',ST['body'])],
    [Paragraph(f'<b>Kepala Sekolah</b><br/>..........................',ST['body'])],
    [Paragraph(f'<b>NIP</b><br/>..........................',ST['body'])],
    [Paragraph(f'<b>Sekolah</b><br/>SMA Negeri 1 Selayar',ST['body'])],
    [Paragraph(f'<b>Tahun Pelajaran</b><br/>2024/2025',ST['body'])],
],colWidths=[UW])
cover_t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),DARK),('TEXTCOLOR',(0,0),(-1,0),white),('ALIGN',(0,0),(-1,0),'CENTER'),('BOX',(0,0),(-1,-1),1,HexColor('#9BBFD4')),('GRID',(0,0),(-1,-1),0.5,HexColor('#B7CBD8')),('BACKGROUND',(0,1),(-1,-1),LIGHT2),('PADDING',(0,0),(-1,-1),7),('VALIGN',(0,0),(-1,-1),'MIDDLE')]))
story.append(cover_t)
story.append(Spacer(1,0.8*cm))

sign_t=Table([
    [Paragraph('<b>Disusun oleh</b>',ST['center']),Paragraph('<b>Diperiksa oleh</b>',ST['center'])],
    [Paragraph('__________________________',ST['center']),Paragraph('__________________________',ST['center'])],
    [Paragraph('..........................',ST['center']),Paragraph('..........................',ST['center'])],
    [Paragraph('NIP. ..........................',ST['center']),Paragraph('NIP. ..........................',ST['center'])],
],colWidths=[UW/2,UW/2])
sign_t.setStyle(TableStyle([('BOX',(0,0),(-1,-1),0.7,HexColor('#9BBFD4')),('GRID',(0,0),(-1,-1),0.4,HexColor('#D5E2EA')),('BACKGROUND',(0,0),(-1,0),LIGHT),('BACKGROUND',(0,2),(-1,2),LIGHT2),('PADDING',(0,0),(-1,-1),7),('VALIGN',(0,0),(-1,-1),'MIDDLE')]))
story.append(sign_t)
story.append(PageBreak())

# ============ PEMETAAN MATERI (Bagian Awal) ============
story.append(section('PEMETAAN MATERI HUKUM NEWTON'))
story.append(p('Bagian ini menyajikan peta materi berdasarkan Tujuan Pembelajaran (TP) dan tahapan Taksonomi SOLO.', 'body'))
story.append(Spacer(1,0.2*cm))

# --- TP1 ---
sub('TP1: Mengidentifikasi Hukum 1, 2, dan 3 Newton')
tp1=[
    ['','<b>Tahap SOLO</b>','<b>Cakupan Materi</b>','<b>Kata Kerja</b>'],
    ['🟢','Unistruktural (Mulai Berkembang)','Bunyi Hk 1, 2, 3; contoh sederhana tiap hukum; pengertian gaya dan kelembaman','Menyebutkan, Menunjuk'],
    ['🔵','Multistruktural (Layak)','Konsep inersia, F=ma, pasangan aksi-reaksi; contoh bervariasi','Membedakan, Mengelompokkan'],
    ['🟡','Relasional (Cakap)','Kaitan massa dengan inersia; menentukan hukum yang berlaku pada suatu situasi','Menentukan, Menghubungkan'],
    ['🟣','Extended Abstract (Mahir)','Mengidentifikasi >1 hukum pada satu peristiwa kompleks (roket, tabrakan)','Mengidentifikasi, Menemukan'],
]
bg1=[None,GREEN,LIGHT,YELLOW,PURPLE]
r1=[[Paragraph(c,ST['cell_h']) if i==0 and j==0 else Paragraph(str(c),ST['cell']) for j,c in enumerate(r)] for i,r in enumerate(tp1)]
story.append(mytable(r1[0],r1[1:],[UW*0.08,UW*0.28,UW*0.42,UW*0.22],bg1))
story.append(Spacer(1,0.3*cm))

sub('TP2: Menjelaskan Hukum 1, 2, dan 3 Newton')
tp2=[
    ['','<b>Tahap SOLO</b>','<b>Cakupan Materi</b>','<b>Kata Kerja</b>'],
    ['🟢','Unistruktural','Menjelaskan kelembaman, F=ma, aksi-reaksi dengan kata sendiri','Menjelaskan'],
    ['🔵','Multistruktural','Menjelaskan tiap hukum, rumus F=ma, pasangan aksi-reaksi, perbedaan dgn resultan','Menjelaskan, Merumuskan'],
    ['🟡','Relasional','Hubungan Hk 1 dan Hk 2; mengapa aksi-reaksi tdk saling tiada; sabuk pengaman','Menjelaskan, Mengaitkan'],
    ['🟣','Extended Abstract','Prinsip roket, tanpa bobot, tarik tambang, tabrakan beruntun (integrasi 3 hukum)','Menjelaskan, Menggeneralisasi'],
]
bg2=[None,GREEN,LIGHT,YELLOW,PURPLE]
r2=[[Paragraph(c,ST['cell_h']) if i==0 and j==0 else Paragraph(str(c),ST['cell']) for j,c in enumerate(r)] for i,r in enumerate(tp2)]
story.append(mytable(r2[0],r2[1:],[UW*0.08,UW*0.28,UW*0.42,UW*0.22],bg2))
story.append(Spacer(1,0.3*cm))

sub('TP3: Menganalisis Hukum 1, 2, dan 3 Newton')
tp3=[
    ['','<b>Tahap SOLO</b>','<b>Cakupan Materi</b>','<b>Kata Kerja</b>'],
    ['🟢','Unistruktural','Analisis gaya pada benda diam, gerak di lantai, pengaruh gaya thd kecepatan','Menganalisis (dasar)'],
    ['🔵','Multistruktural','Perhitungan F=ma, analisis aksi-reaksi, membandingkan percepatan 2 benda','Menghitung, Menganalisis'],
    ['🟡','Relasional','Sistem 2 benda dgn tali, bidang miring, katrol, lift bergerak, gerak vertikal','Menganalisis, Menerapkan'],
    ['🟣','Extended Abstract','Diagram gaya lengkap, soal HOTS, evaluasi pernyataan, rancang eksperimen','Mengevaluasi, Merancang'],
]
bg3=[None,GREEN,LIGHT,YELLOW,PURPLE]
r3=[[Paragraph(c,ST['cell_h']) if i==0 and j==0 else Paragraph(str(c),ST['cell']) for j,c in enumerate(r)] for i,r in enumerate(tp3)]
story.append(mytable(r3[0],r3[1:],[UW*0.08,UW*0.28,UW*0.42,UW*0.22],bg3))
story.append(PageBreak())

# ============ ALUR PEMBELAJARAN ============
story.append(section('ALUR PEMBELAJARAN HUKUM NEWTON'))
story.append(Spacer(1,0.2*cm))

tahapan=[
    ('TAHAP 1\nUnistruktural\n(Mulai Berkembang)',GREEN,
     ['TP1: Identifikasi bunyi Hk 1,2,3 dan contoh sederhana','TP2: Menjelaskan kelembaman secara dasar','TP3: Analisis gaya pada benda diam/bergerak (kualitatif)']),
    ('TAHAP 2\nMultistruktural\n(Layak)',LIGHT,
     ['TP1: Membedakan ketiga hukum, contoh bervariasi','TP2: Menjelaskan tiap hukum + rumus F=ma','TP3: Menghitung gaya, massa, percepatan (kuantitatif)']),
    ('TAHAP 3\nRelasional\n(Cakap)',YELLOW,
     ['TP1: Menentukan hukum pada suatu situasi','TP2: Hubungan Hk 1 dan 2; aksi-reaksi tidak saling tiada','TP3: Sistem katrol, bidang miring, lift, gerak vertikal']),
    ('TAHAP 4\nExtended Abstract\n(Mahir)',PURPLE,
     ['TP1: >1 hukum pada satu peristiwa','TP2: Penjelasan terintegrasi (roket, tabrakan, tarik tambang)','TP3: Diagram gaya lengkap, eksperimen, soal HOTS']),
]

for i,(judul,warna,items) in enumerate(tahapan):
    e=[Paragraph(f'<b>{judul}</b>',ST['body'])]+[Paragraph(f'• {it}',ST['body']) for it in items]
    t=Table([[e]],colWidths=[UW])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),warna),('BOX',(0,0),(-1,-1),0.6,DARK),('PADDING',(0,0),(-1,-1),8),('VALIGN',(0,0),(-1,-1),'TOP')]))
    story.append(t)
    if i<3:
        story.append(Paragraph('⬇  Lanjut ke tahap berikutnya  ⬇',ST['center']))
        story.append(Spacer(1,0.05*cm))
    else:
        story.append(Spacer(1,0.2*cm))

story.append(PageBreak())

# ============ INFORMASI UMUM ============
story.append(section('INFORMASI UMUM'))
id_t=Table([
    [Paragraph('<b>Komponen</b>',ST['cell_h']),Paragraph('<b>Keterangan</b>',ST['cell_h'])],
    [Paragraph('Mata Pelajaran',ST['cell']),Paragraph('Fisika',ST['cell'])],
    [Paragraph('Kelas/Semester',ST['cell']),Paragraph('XI / 1',ST['cell'])],
    [Paragraph('Topik ATP',ST['cell']),Paragraph('Hukum Newton (Hk 1, 2, 3)',ST['cell'])],
    [Paragraph('Fase',ST['cell']),Paragraph('F',ST['cell'])],
    [Paragraph('Alokasi Waktu',ST['cell']),Paragraph('15 JP (5 pertemuan)',ST['cell'])],
    [Paragraph('Tahun Pelajaran',ST['cell']),Paragraph('2024/2025',ST['cell'])],
],colWidths=[5*cm,UW-5*cm])
id_t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),DARK),('GRID',(0,0),(-1,-1),0.35,HexColor('#9BBFD4')),('PADDING',(0,0),(-1,-1),5),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('BACKGROUND',(0,1),(-1,1),LIGHT2),('BACKGROUND',(0,2),(-1,2),LIGHT),('BACKGROUND',(0,3),(-1,3),LIGHT2),('BACKGROUND',(0,4),(-1,4),LIGHT),('BACKGROUND',(0,5),(-1,5),LIGHT2),('BACKGROUND',(0,6),(-1,6),LIGHT)]))
story.append(id_t)
story.append(Spacer(1,0.3*cm))

sub('Profil Lulusan')
pl=['Beriman dan bertakwa kepada Tuhan YME','Bernalar kritis','Kreatif','Mandiri','Berkolaborasi']
for x in pl: story.append(bullet(x))

sub('Sarana dan Prasarana')
sp=['Laptop, proyektor, papan tulis','Buku paket Fisika Kelas XI','Simulasi PhET: Forces and Motion','Alat praktikum: katrol, beban, lintasan, stopwatch','LKPD dan lembar observasi']
for x in sp: story.append(bullet(x))

sub('Pendekatan Pembelajaran')
story.append(bullet('<b>Mindfulness</b> — hadir penuh perhatian'))
story.append(bullet('<b>Joyful</b> — belajar menyenangkan'))
story.append(bullet('<b>Meaningful</b> — bermakna dalam kehidupan'))
story.append(Spacer(1,0.2*cm))
sub('Model dan Metode')
story.append(p('Discovery Learning, diskusi, tanya jawab, demonstrasi, praktikum, dan penugasan.'))
story.append(PageBreak())

# ============ CP, TP, ATP ============
story.append(section('CP, TP, DAN ATP BERBASIS TAKSONOMI SOLO'))
sub('A. Capaian Pembelajaran (CP)')
story.append(p('Peserta didik mampu menerapkan konsep gaya dan gerak menggunakan Hukum Newton, menganalisis hubungan antara gaya, massa, dan percepatan, serta menyelesaikan permasalahan fisis terkait Hukum 1, 2, dan 3 Newton secara kualitatif dan kuantitatif.'))
sub('B. Tujuan Pembelajaran (TP)')
tps=['Mengidentifikasi Hukum 1, 2, dan 3 Newton dari pernyataan, gambar, atau situasi.','Menjelaskan konsep Hukum 1, 2, dan 3 Newton secara lisan dan tertulis.','Menganalisis penerapan Hukum 1, 2, dan 3 Newton dalam berbagai situasi fisika.']
for i,tp_ in enumerate(tps,1): story.append(bullet(f'<b>TP{i}:</b> {tp_}'))

sub('C. Alur Tujuan Pembelajaran (ATP) berdasarkan SOLO')
atp=[[Paragraph('<b>Tahap SOLO</b>',ST['cell_h']),Paragraph('<b>Level</b>',ST['cell_h']),Paragraph('<b>Fokus Kompetensi</b>',ST['cell_h'])]]
atp_d=[('Unistruktural','Mulai Berkembang','Mengenali satu konsep dasar (satu hukum)'),
       ('Multistruktural','Layak','Menjelaskan beberapa konsep terpisah (3 hukum)'),
       ('Relasional','Cakap','Menghubungkan dan menganalisis beberapa konsep'),
       ('Extended Abstract','Mahir','Menerapkan dan menggeneralisasi ke konteks baru')]
for solo,level,fokus in atp_d:
    atp.append([Paragraph(solo,ST['cell']),Paragraph(level,ST['cell']),Paragraph(fokus,ST['cell'])])
atp_t=Table(atp,colWidths=[UW*0.3,UW*0.25,UW*0.45],repeatRows=1)
atp_style=[('BACKGROUND',(0,0),(-1,0),DARK),('TEXTCOLOR',(0,0),(-1,0),white),('GRID',(0,0),(-1,-1),0.35,HexColor('#9BBFD4')),('PADDING',(0,0),(-1,-1),5),('VALIGN',(0,0),(-1,-1),'MIDDLE')]
# set background for each ATP row explicitly
atp_style.append(('BACKGROUND',(0,1),(-1,1),GREEN))
atp_style.append(('BACKGROUND',(0,2),(-1,2),LIGHT))
atp_style.append(('BACKGROUND',(0,3),(-1,3),YELLOW))
atp_style.append(('BACKGROUND',(0,4),(-1,4),PURPLE))
atp_t.setStyle(TableStyle(atp_style))
story.append(atp_t)
story.append(PageBreak())

# ============ KEGIATAN PEMBELAJARAN ============
story.append(section('KEGIATAN PEMBELAJARAN'))
pertemuan=[
    ('Pertemuan 1: Pengenalan Hukum Newton (3 JP)',TEAL,
     '| Guru | Siswa |\n|------|-------|\n| Membuka dg salam, doa, mindfulness 2 menit | Fokus, menarik napas dalam |\n| Pertanyaan pemantik level Unistruktural | Menjawab lisan |\n| Menjelaskan Hk 1 Newton + contoh | Mencatat, menanya |\n| Demonstrasi sederhana kelembaman | Mengamati dan mencatat |\n| Membimbing diskusi kelompok | Diskusi LKPD 1 |\n| Menutup dg refleksi & exit ticket | Menulis refleksi |'),
    ('Pertemuan 2: Hukum 2 dan 3 Newton (3 JP)',MID,
     '| Guru | Siswa |\n|------|-------|\n| Review pertemuan 1 lewat tanya jawab | Menjawab pertanyaan |\n| Menjelaskan Hk 2 Newton + F=ma | Menulis rumus dan contoh |\n| Menjelaskan Hk 3 + aksi-reaksi | Menulis pasangan gaya |\n| Simulasi PhET Forces and Motion | Mencoba simulasi berpasangan |\n| Membimbing diskusi dan LKPD 2 | Mengerjakan LKPD 2 |\n| Kuis singkat 3 soal formatif | Menjawab kuis |'),
    ('Pertemuan 3: Hubungan Antar Hukum Newton (3 JP)',TEAL,
     '| Guru | Siswa |\n|------|-------|\n| Pertanyaan pemantik level Relasional | Menjawab dan menjelaskan |\n| Membahas hubungan Hk 1 dan 2 | Menganalisis hubungan |\n| Mengapa aksi-reaksi tdk saling meniadakan? | Diskusi kelompok |\n| Soal kontekstual: sabuk pengaman, lift | Menyelesaikan soal |\n| Latihan soal variatif | Mengerjakan mandiri |\n| Refleksi dan umpan balik | Menulis refleksi |'),
    ('Pertemuan 4: Analisis Sistem Benda (3 JP)',MID,
     '| Guru | Siswa |\n|------|-------|\n| Pertanyaan pemantik level Relasional-Extended | Menjawab dengan analisis |\n| Sistem 2 benda dgn tali di bidang licin | Menganalisis bersama guru |\n| Bidang miring & katrol | Praktikum sederhana kelompok |\n| Lift bergerak dan gerak vertikal | Mengolah data praktikum |\n| Membimbing dan memberi umpan balik | Menyajikan hasil diskusi |\n| Tugas rumah: soal analisis | Mencatat tugas |'),
    ('Pertemuan 5: Evaluasi & HOTS (3 JP)',TEAL,
     '| Guru | Siswa |\n|------|-------|\n| Pertanyaan pemantik Extended Abstract | Menjawab dg argumen |\n| Soal HOTS diagram gaya lengkap | Mengerjakan individu/kelompok |\n| Evaluasi post-test | Mengerjakan tes sumatif |\n| Refleksi akhir bab | Menulis refleksi |\n| Umpan balik dan tindak lanjut | Mendengarkan |\n| Penutup: makna Hk Newton dalam hidup | Merefleksikan |'),
]

for judul,warna,isi in pertemuan:
    sub(judul)
    lines=isi.split('\n')
    e=[Paragraph(f'<b>{lines[0]}</b>',ST['body'])]
    for l in lines[1:]:
        if l.startswith('|'): continue
        if l: e.append(Paragraph(l,ST['body']))
    # Guru-Siswa table
    gs_rows=[[Paragraph('<b>Kegiatan Guru</b>',ST['cell_h']),Paragraph('<b>Kegiatan Siswa</b>',ST['cell_h'])]]
    for l in lines[1:]:
        if l.startswith('|'):
            parts=[x.strip() for x in l.split('|')[1:-1]]
            if len(parts)==2:
                gs_rows.append([Paragraph(parts[0],ST['cell']),Paragraph(parts[1],ST['cell'])])
    if len(gs_rows)>1:
        gs_t=Table(gs_rows,colWidths=[UW*0.5,UW*0.5],repeatRows=1)
        gs_s=[('BACKGROUND',(0,0),(-1,0),warna),('TEXTCOLOR',(0,0),(-1,0),white),('GRID',(0,0),(-1,-1),0.3,HexColor('#9BBFD4')),('PADDING',(0,0),(-1,-1),4),('VALIGN',(0,0),(-1,-1),'TOP'),('FONTSIZE',(0,0),(-1,-1),8.5)]
        gs_t.setStyle(TableStyle(gs_s))
        story.append(gs_t)
    story.append(Spacer(1,0.2*cm))

story.append(PageBreak())

# ============ ASESMEN ============
story.append(section('ASESMEN'))
sub('A. Asesmen Diagnostik')
story.append(p('Tes awal berupa pertanyaan lisan tentang gerak dan gaya untuk mengetahui pengetahuan awal siswa.'))
sub('B. Asesmen Formatif')
aform=['Observasi partisipasi dan diskusi','Penilaian LKPD (tiap pertemuan)','Kuis singkat akhir pertemuan','Refleksi siswa (exit ticket)','Pertanyaan pemantik lisan']
for x in aform: story.append(bullet(x))
sub('C. Asesmen Sumatif')
story.append(p('Tes tertulis akhir bab (pilihan ganda dan uraian) yang mencakup identifikasi, penjelasan, dan analisis Hukum Newton pada level SOLO Unistruktural hingga Extended Abstract.'))
sub('D. Refleksi Guru dan Siswa')
rg=['Apakah siswa mencapai level SOLO yang ditargetkan?','Strategi apa yang efektif?','Perbaikan untuk pembelajaran berikutnya?']
for x in rg: story.append(bullet(x))
story.append(PageBreak())

# ============ LAMPIRAN ============
story.append(section('LAMPIRAN'))
story.append(p('Berikut lampiran yang menyertai modul ajar ini:'))
story.append(bullet('<b>LKPD Hukum Newton</b> (tiap pertemuan)'))
story.append(bullet('<b>KKTP dengan Rubrik SOLO</b> (file terpisah: KKTP_Hukum_Newton_Kelas_XI.xlsx)'))
story.append(bullet('<b>Kumpulan Pertanyaan Pemantik</b> (file terpisah: Pertanyaan_Pemantik_Hukum_Newton_Kelas_XI.pdf)'))
story.append(bullet('<b>Peta Materi Hukum Newton</b> (sudah tersaji di awal modul ini)'))
story.append(bullet('<b>Kunci Jawaban dan Pembahasan Soal</b> (dapat disusun sesuai kebutuhan)'))
story.append(Spacer(1,0.3*cm))
story.append(info_box('Catatan',[
    'Modul ini dapat disesuaikan dengan kondisi dan kebutuhan kelas masing-masing.',
    'Mindfulness dilakukan 1-2 menit di awal untuk menenangkan pikiran siswa.',
    'Joyful: gunakan ice breaking, simulasi interaktif, dan games edukatif.',
    'Meaningful: kaitkan setiap konsep dengan peristiwa nyata sehari-hari siswa.'
]))

# Build
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f'PDF generated: {OUT}')
print('Done: PDF generated')
