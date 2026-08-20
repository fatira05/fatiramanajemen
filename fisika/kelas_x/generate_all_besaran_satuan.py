#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate PPT, Soal Latihan PDF, and LKPD PDF for Besaran dan Satuan Kelas X."""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from pypdf import PdfReader

OUT = Path('/home/ubuntu/materi_fisika/kelas_x')
OUT.mkdir(parents=True, exist_ok=True)

DARK = HexColor('#065A82')
TEAL = HexColor('#1C7293')
MID = HexColor('#21295C')
LIGHT = HexColor('#E8F4FA')
YELLOW = HexColor('#FFF7D6')
GRAY = HexColor('#333333')

# ---------------- PDF Helpers ----------------
PAGE_W, PAGE_H = A4

def styles():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('title', parent=ss['Title'], alignment=TA_CENTER, textColor=DARK, fontName='Helvetica-Bold', fontSize=18, leading=22, spaceAfter=10),
        'subtitle': ParagraphStyle('subtitle', parent=ss['Normal'], alignment=TA_CENTER, textColor=MID, fontName='Helvetica-Bold', fontSize=12, leading=16, spaceAfter=12),
        'h1': ParagraphStyle('h1', parent=ss['Heading1'], textColor=colors.white, backColor=DARK, fontName='Helvetica-Bold', fontSize=12, leading=16, borderPadding=(5,7,5,7), spaceBefore=8, spaceAfter=8),
        'h2': ParagraphStyle('h2', parent=ss['Heading2'], textColor=DARK, fontName='Helvetica-Bold', fontSize=11, leading=14, spaceBefore=8, spaceAfter=5),
        'body': ParagraphStyle('body', parent=ss['Normal'], alignment=TA_JUSTIFY, fontName='Helvetica', fontSize=9.5, leading=14, spaceAfter=4),
        'body_left': ParagraphStyle('body_left', parent=ss['Normal'], alignment=TA_LEFT, fontName='Helvetica', fontSize=9.5, leading=14, spaceAfter=4),
        'small': ParagraphStyle('small', parent=ss['Normal'], fontName='Helvetica', fontSize=8.5, leading=12, spaceAfter=3),
        'center': ParagraphStyle('center', parent=ss['Normal'], alignment=TA_CENTER, fontName='Helvetica', fontSize=9, leading=12),
        'answer': ParagraphStyle('answer', parent=ss['Normal'], textColor=HexColor('#555555'), fontName='Helvetica-Oblique', fontSize=9, leading=12, spaceAfter=5),
    }

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(DARK); canvas.setLineWidth(0.7)
    canvas.line(1.5*cm, 1.35*cm, PAGE_W-1.5*cm, 1.35*cm)
    canvas.setFont('Helvetica', 8); canvas.setFillColor(GRAY)
    canvas.drawString(1.5*cm, 1.0*cm, 'Physic Learn — SMAN 1 Singkep Selatan')
    canvas.drawRightString(PAGE_W-1.5*cm, 1.0*cm, f'Halaman {doc.page}')
    canvas.restoreState()

def p(text, st='body'):
    return Paragraph(text, S[st])

def section(text):
    return Paragraph(text, S['h1'])

def table(data, widths=None, header=True, font=8.5):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    cmds=[('GRID',(0,0),(-1,-1),0.35,HexColor('#9BB7C8')),('VALIGN',(0,0),(-1,-1),'TOP'),('FONTSIZE',(0,0),(-1,-1),font),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]
    if header:
        cmds += [('BACKGROUND',(0,0),(-1,0),DARK),('TEXTCOLOR',(0,0),(-1,0),colors.white),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('ALIGN',(0,0),(-1,0),'CENTER')]
        start=1
    else: start=0
    for r in range(start, len(data)):
        if (r-start)%2==1: cmds.append(('BACKGROUND',(0,r),(-1,r),LIGHT))
    t.setStyle(TableStyle(cmds)); return t

def box(title, lines, bg=YELLOW):
    elems=[Paragraph(f'<b>{title}</b>', S['body_left'])]+[Paragraph(x, S['small']) for x in lines]
    t=Table([[elems]], colWidths=[PAGE_W-3*cm])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg),('BOX',(0,0),(-1,-1),0.7,DARK),('PADDING',(0,0),(-1,-1),8),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return t

S=styles()

def build_soal_pdf():
    path=OUT/'Soal_Latihan_Besaran_dan_Satuan_Kelas_X.pdf'
    doc=SimpleDocTemplate(str(path), pagesize=A4, leftMargin=1.5*cm, rightMargin=1.5*cm, topMargin=1.6*cm, bottomMargin=1.8*cm)
    story=[]
    story += [p('SOAL LATIHAN FISIKA KELAS X', 'title'), p('Besaran dan Satuan — LOTS, HOTS, UTBK, dan Tes Mandiri PTN', 'subtitle')]
    story.append(box('Petunjuk Umum', ['Kerjakan soal secara mandiri. Untuk pilihan ganda, pilih satu jawaban paling tepat.', 'Untuk soal uraian, tuliskan langkah penyelesaian secara runtut dan gunakan satuan yang benar.']))
    story.append(Spacer(1,8))
    lots = [
        ('C1', 'Besaran yang satuannya telah ditetapkan terlebih dahulu dan tidak diturunkan dari besaran lain disebut ....<br/>A. besaran vektor &nbsp; B. besaran pokok &nbsp; C. besaran turunan &nbsp; D. satuan baku &nbsp; E. dimensi'),
        ('C1', 'Satuan SI untuk massa adalah ....<br/>A. gram &nbsp; B. ton &nbsp; C. kilogram &nbsp; D. newton &nbsp; E. joule'),
        ('C1', 'Berikut yang termasuk besaran pokok adalah ....<br/>A. gaya &nbsp; B. energi &nbsp; C. kecepatan &nbsp; D. suhu &nbsp; E. tekanan'),
        ('C2', 'Mengapa jengkal tidak digunakan sebagai satuan baku dalam fisika? Jelaskan alasan paling tepat melalui pilihan berikut.<br/>A. terlalu pendek &nbsp; B. nilainya berbeda pada setiap orang &nbsp; C. tidak dapat dihitung &nbsp; D. hanya untuk panjang &nbsp; E. tidak memiliki angka'),
        ('C2', 'Pasangan besaran turunan dan satuan SI yang benar adalah ....<br/>A. gaya—kg &nbsp; B. luas—m<super>3</super> &nbsp; C. tekanan—Pa &nbsp; D. suhu—C &nbsp; E. waktu—jam'),
        ('C2', 'Angka 0,00450 memiliki angka penting sebanyak ....<br/>A. 1 &nbsp; B. 2 &nbsp; C. 3 &nbsp; D. 4 &nbsp; E. 5'),
        ('C2', 'Dimensi kecepatan adalah ....<br/>A. [L][T]<super>-1</super> &nbsp; B. [M][L][T]<super>-2</super> &nbsp; C. [L]<super>2</super> &nbsp; D. [M][L]<super>2</super>[T]<super>-2</super> &nbsp; E. [T][L]<super>-1</super>'),
        ('C3', 'Konversikan 90 km/jam ke m/s.<br/>A. 15 &nbsp; B. 20 &nbsp; C. 25 &nbsp; D. 30 &nbsp; E. 36'),
        ('C3', 'Hasil perkalian 2,5 × 3,21 menurut aturan angka penting adalah ....<br/>A. 8 &nbsp; B. 8,0 &nbsp; C. 8,03 &nbsp; D. 8,025 &nbsp; E. 8,0250'),
        ('C3', 'Notasi ilmiah dari 0,000072 m adalah ....<br/>A. 7,2 × 10<super>-5</super> m &nbsp; B. 72 × 10<super>-6</super> m &nbsp; C. 0,72 × 10<super>-4</super> m &nbsp; D. 7,2 × 10<super>5</super> m &nbsp; E. 72 × 10<super>5</super> m'),
    ]
    story.append(section('A. Soal LOTS (C1–C3)'))
    for i,(level,q) in enumerate(lots,1): story.append(p(f'<b>{i}. ({level})</b> {q}', 'body_left'))
    hots=[
        ('C4','Sebuah persamaan gerak dinyatakan s = vt + 1/2 at<super>2</super>. Buktikan bahwa persamaan tersebut homogen secara dimensi.'),
        ('C4','Analisis kesalahan siswa yang menyatakan bahwa energi memiliki dimensi [M][L][T]<super>-2</super>. Tunjukkan dimensi energi yang benar.'),
        ('C4','Dua siswa mengukur panjang meja: 1,25 m dan 125 cm. Analisis apakah kedua hasil tersebut menyatakan besaran yang sama.'),
        ('C4','Perhatikan rumus tekanan P = F/A. Turunkan dimensi tekanan dan jelaskan maknanya.'),
        ('C5','Seorang siswa menulis 2500 m memiliki 4 angka penting. Evaluasilah pernyataan tersebut.'),
        ('C5','Dalam laporan praktikum tertulis massa = 2 kg, panjang = 2,345 m, dan volume = 4,690 m<super>3</super>. Nilai massa jenis dihitung 0,426439 kg/m<super>3</super>. Evaluasi penulisan hasil akhirnya.'),
        ('C5','Evaluasi penggunaan satuan “langkah per detik” untuk kecepatan dalam laporan ilmiah.'),
        ('C6','Rancang prosedur sederhana untuk mengukur kecepatan rata-rata siswa berjalan di lapangan sekolah dengan alat yang tersedia.'),
        ('C6','Buat satu contoh rumus fisis baru berbentuk X = mv<super>2</super>/r, lalu tentukan satuan dan dimensinya.'),
        ('C6','Buat contoh masalah kontekstual di sekolah yang membutuhkan konversi satuan dan angka penting, lalu selesaikan.'),
    ]
    story.append(PageBreak()); story.append(section('B. Soal HOTS (C4–C6)'))
    for i,(level,q) in enumerate(hots,1): story.append(p(f'<b>{i}. ({level})</b> {q}', 'body_left'))
    story.append(section('C. Soal Tipe UTBK'))
    utbk=[
        'Stimulus: Data percobaan menunjukkan waktu 0,025 s dan panjang lintasan 1,50 m. Kecepatan rata-rata dalam notasi ilmiah yang tepat adalah ....<br/>A. 6,0 × 10<super>1</super> m/s &nbsp; B. 60,0 m/s &nbsp; C. 0,60 × 10<super>2</super> m/s &nbsp; D. 6 × 10<super>-1</super> m/s &nbsp; E. 3,75 × 10<super>-2</super> m/s',
        'Besaran X memenuhi X = Fv. Jika F adalah gaya dan v kecepatan, dimensi X adalah ....<br/>A. [M][L]<super>2</super>[T]<super>-3</super> &nbsp; B. [M][L][T]<super>-2</super> &nbsp; C. [M][L]<super>2</super>[T]<super>-2</super> &nbsp; D. [L][T]<super>-1</super> &nbsp; E. [M][T]<super>-3</super>',
        'Hasil pengukuran diameter kelereng 1,26 cm. Luas penampang dihitung dengan A = pi r<super>2</super>. Jumlah angka penting yang tepat untuk hasil A adalah ....<br/>A. 1 &nbsp; B. 2 &nbsp; C. 3 &nbsp; D. 4 &nbsp; E. tak terbatas',
        'Sebuah mobil bergerak 72 km/jam selama 10 s. Jarak yang ditempuh adalah ....<br/>A. 20 m &nbsp; B. 72 m &nbsp; C. 100 m &nbsp; D. 200 m &nbsp; E. 720 m',
        'Rumus periode ayunan sederhana T = 2pi sqrt(l/g). Jika l berdimensi [L], maka dimensi g agar rumus homogen adalah ....<br/>A. [L][T]<super>-2</super> &nbsp; B. [L][T]<super>-1</super> &nbsp; C. [T]<super>2</super>[L]<super>-1</super> &nbsp; D. [L]<super>2</super>[T]<super>-2</super> &nbsp; E. [T]<super>-2</super>'
    ]
    for i,q in enumerate(utbk,1): story.append(p(f'<b>{i}.</b> {q}', 'body_left'))
    story.append(section('D. Soal Tipe Tes Mandiri PTN'))
    mandiri=[
        'Suatu besaran Y dirumuskan Y = Pt/V, dengan P tekanan, t waktu, dan V volume. Tentukan dimensi dan satuan SI Y.',
        'Sebuah benda bergerak dengan kecepatan 36 km/jam selama 2 menit. Hitung jaraknya dalam meter dan tuliskan hasil dengan 2 angka penting.',
        'Diketahui massa benda 250 g dan volumenya 125 cm<super>3</super>. Tentukan massa jenis dalam kg/m<super>3</super>.',
        'Periksa kebenaran dimensi persamaan Ep = mgh dan Ek = 1/2 mv<super>2</super>. Apakah keduanya berdimensi sama?',
        'Dalam praktikum, panjang balok 12,50 cm, lebar 3,20 cm, tinggi 2,0 cm. Hitung volumenya sesuai aturan angka penting.'
    ]
    for i,q in enumerate(mandiri,1): story.append(p(f'<b>{i}.</b> {q}', 'body_left'))
    story.append(PageBreak()); story.append(section('E. Kunci Jawaban dan Pembahasan'))
    keys = ['LOTS: 1 B, 2 C, 3 D, 4 B, 5 C, 6 C, 7 A, 8 C, 9 B, 10 A.',
            'UTBK: 1 A, 2 A, 3 C, 4 D, 5 A.']
    for k in keys: story.append(p(k,'body_left'))
    pemb=[
        '<b>HOTS 1:</b> [s]=[L]. [vt]=[L][T]<super>-1</super>[T]=[L]. [at<super>2</super>]=[L][T]<super>-2</super>[T]<super>2</super>=[L]. Jadi homogen.',
        '<b>HOTS 2:</b> Energi = usaha = F s. Dimensi F = [M][L][T]<super>-2</super>, sehingga energi = [M][L]<super>2</super>[T]<super>-2</super>.',
        '<b>Mandiri 1:</b> P=[M][L]<super>-1</super>[T]<super>-2</super>, t=[T], V=[L]<super>3</super>. Y=[M][L]<super>-4</super>[T]<super>-1</super>, satuan kg m<super>-4</super> s<super>-1</super>.',
        '<b>Mandiri 2:</b> 36 km/jam = 10 m/s, waktu 2 menit = 120 s. Jarak = 10 × 120 = 1200 m = 1,2 × 10<super>3</super> m.',
        '<b>Mandiri 3:</b> 250 g = 0,250 kg; 125 cm<super>3</super> = 1,25 × 10<super>-4</super> m<super>3</super>. rho = 0,250/(1,25×10<super>-4</super>) = 2,0 × 10<super>3</super> kg/m<super>3</super>.',
        '<b>Mandiri 4:</b> mgh = [M][L][T]<super>-2</super>[L] = [M][L]<super>2</super>[T]<super>-2</super>; 1/2mv<super>2</super> = [M][L]<super>2</super>[T]<super>-2</super>. Sama.',
        '<b>Mandiri 5:</b> V = 12,50 × 3,20 × 2,0 = 80,0 cm<super>3</super>. Karena 2,0 memiliki 2 AP, hasil akhir 2 AP: 80 cm<super>3</super> atau 8,0 × 10<super>1</super> cm<super>3</super>.'
    ]
    for x in pemb: story.append(p(x,'body_left'))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return path

def build_lkpd_pdf():
    path=OUT/'LKPD_Besaran_dan_Satuan_Kelas_X.pdf'
    doc=SimpleDocTemplate(str(path), pagesize=A4, leftMargin=1.5*cm, rightMargin=1.5*cm, topMargin=1.6*cm, bottomMargin=1.8*cm)
    story=[p('LKPD FISIKA KELAS X', 'title'), p('Lembar Kerja Peserta Didik — Besaran dan Satuan', 'subtitle')]
    ident=[['Nama','........................................','Kelas','................'],['Kelompok','........................................','Tanggal','................']]
    story.append(table(ident, widths=[2.2*cm,6*cm,2.2*cm,5*cm], header=False)); story.append(Spacer(1,8))
    story.append(section('Kompetensi yang Dicapai'))
    story.append(p('Peserta didik mampu mengidentifikasi besaran dan satuan, mengelompokkan besaran pokok/turunan, menentukan dimensi, melakukan pengukuran sederhana, menerapkan angka penting, notasi ilmiah, dan konversi satuan.'))
    story.append(section('Petunjuk Pengerjaan'))
    for i,x in enumerate(['Baca setiap instruksi kegiatan dengan teliti.','Diskusikan dengan kelompok, tetapi tuliskan jawaban dengan bahasa sendiri.','Cantumkan satuan pada setiap hasil pengukuran/perhitungan.','Gunakan aturan angka penting pada hasil akhir.'],1): story.append(p(f'{i}. {x}','body_left'))
    story.append(section('Kegiatan 1 — Mengidentifikasi Besaran dan Bukan Besaran'))
    data=[[p('<b>No</b>','center'),p('<b>Pernyataan</b>','center'),p('<b>Besaran/Bukan</b>','center'),p('<b>Alasan</b>','center')]]
    items=['Panjang papan tulis 2 meter','Rasa senang saat belajar fisika','Massa buku 0,5 kg','Warna seragam siswa','Suhu ruang kelas 30 C','Waktu tempuh dari rumah ke sekolah']
    for i,it in enumerate(items,1): data.append([str(i),it,'........................','........................................'])
    story.append(table(data, widths=[1*cm,6.3*cm,4*cm,5.2*cm], header=True))
    story.append(section('Kegiatan 2 — Mengelompokkan Besaran Pokok dan Turunan'))
    story.append(p('Kelompokkan besaran berikut: panjang, volume, massa, gaya, waktu, luas, suhu, kecepatan, kuat arus, tekanan.','body_left'))
    story.append(table([[p('<b>Besaran Pokok</b>','center'),p('<b>Besaran Turunan</b>','center')],['1. ................................\n2. ................................\n3. ................................\n4. ................................\n5. ................................','1. ................................\n2. ................................\n3. ................................\n4. ................................\n5. ................................']], widths=[8*cm,8*cm], header=True))
    story.append(PageBreak())
    story.append(section('Kegiatan 3 — Menentukan Dimensi Besaran'))
    story.append(p('Lengkapi langkah penentuan dimensi berikut.','body_left'))
    dimdata=[[p('<b>Besaran</b>','center'),p('<b>Rumus</b>','center'),p('<b>Langkah Dimensi</b>','center'),p('<b>Hasil</b>','center')],['Kecepatan','v=s/t','[v]=........../..........','................'],['Percepatan','a=v/t','[a]=........../..........','................'],['Gaya','F=m a','[F]=.......... × ..........','................'],['Energi','W=F s','[W]=.......... × ..........','................']]
    story.append(table(dimdata, widths=[3*cm,3*cm,6*cm,4*cm], header=True))
    story.append(section('Kegiatan 4 — Praktikum Pengukuran Sederhana'))
    story.append(p('Alat: mistar, stopwatch, termometer, benda berbentuk balok. Ukur panjang, waktu, dan suhu, lalu tuliskan hasil dengan satuan dan angka penting.','body_left'))
    lab=[[p('<b>No</b>','center'),p('<b>Besaran Diukur</b>','center'),p('<b>Alat Ukur</b>','center'),p('<b>Hasil Ukur</b>','center'),p('<b>Satuan</b>','center')],['1','Panjang meja','Mistar','................','..........'],['2','Waktu berjalan 5 m','Stopwatch','................','..........'],['3','Suhu ruang','Termometer','................','..........'],['4','Panjang balok','Mistar','................','..........'],['5','Lebar balok','Mistar','................','..........']]
    story.append(table(lab, widths=[1*cm,4.5*cm,4*cm,4*cm,2.5*cm], header=True))
    story.append(p('Hitung kecepatan rata-rata berjalan 5 m: v = s/t = ............................................................','body_left'))
    story.append(PageBreak())
    story.append(section('Kegiatan 5 — Angka Penting dan Notasi Ilmiah'))
    ap=[[p('<b>No</b>','center'),p('<b>Bilangan</b>','center'),p('<b>Banyak AP</b>','center'),p('<b>Notasi Ilmiah</b>','center')],['1','0,00450','........','........................'],['2','2500','........','........................'],['3','3,200','........','........................'],['4','150000000','........','........................']]
    story.append(table(ap, widths=[1*cm,4*cm,4*cm,7*cm], header=True))
    story.append(section('Kegiatan 6 — Konversi Satuan'))
    conv=['72 km/jam = ................ m/s','15 m/s = ................ km/jam','2,5 km = ................ m','750 mg = ................ kg','125 cm<super>3</super> = ................ m<super>3</super>']
    for i,x in enumerate(conv,1): story.append(p(f'{i}. {x}','body_left'))
    story.append(section('Refleksi Diri'))
    refl=['Apa konsep yang paling mudah kamu pahami? Mengapa?','Apa bagian yang masih membingungkan?','Bagaimana cara kamu memastikan satuan hasil akhir sudah benar?']
    for i,x in enumerate(refl,1):
        story.append(p(f'{i}. {x}','body_left')); story.append(p('Jawaban: ....................................................................................................................','body_left')); story.append(p('.................................................................................................................................','body_left'))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return path

# ---------------- PPT Helpers ----------------
def build_ppt():
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
    from pptx.enum.shapes import MSO_SHAPE
    prs=Presentation(); prs.slide_width=Inches(10); prs.slide_height=Inches(5.625)
    blank=prs.slide_layouts[6]
    def rgb(hexstr):
        hexstr=hexstr.strip('#'); return RGBColor(int(hexstr[0:2],16), int(hexstr[2:4],16), int(hexstr[4:6],16))
    def add_title(slide,title,subtitle=None,dark=False):
        color=RGBColor(255,255,255) if dark else rgb('065A82')
        tb=slide.shapes.add_textbox(Inches(0.55), Inches(0.28), Inches(8.9), Inches(0.55)); tf=tb.text_frame; tf.clear(); p0=tf.paragraphs[0]; r=p0.add_run(); r.text=title; r.font.bold=True; r.font.size=Pt(28 if len(title)<34 else 23); r.font.name='Calibri'; r.font.color.rgb=color; p0.alignment=PP_ALIGN.LEFT
        if subtitle:
            tb2=slide.shapes.add_textbox(Inches(0.58), Inches(0.88), Inches(8.5), Inches(0.35)); tf2=tb2.text_frame; tf2.clear(); p=tf2.paragraphs[0]; rr=p.add_run(); rr.text=subtitle; rr.font.size=Pt(13); rr.font.name='Arial'; rr.font.color.rgb=RGBColor(230,245,250) if dark else rgb('333333')
    def txt(slide,x,y,w,h,text,size=14,bold=False,color='333333',align='left'):
        tb=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=tb.text_frame; tf.word_wrap=True; tf.margin_left=0; tf.margin_right=0; tf.margin_top=0; tf.margin_bottom=0; p=tf.paragraphs[0]; r=p.add_run(); r.text=text; r.font.name='Arial'; r.font.size=Pt(size); r.font.bold=bold; r.font.color.rgb=rgb(color); p.alignment={'left':PP_ALIGN.LEFT,'center':PP_ALIGN.CENTER,'right':PP_ALIGN.RIGHT}[align]; return tb
    def card(slide,x,y,w,h,title,body,fill='E8F4FA'):
        sh=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x),Inches(y),Inches(w),Inches(h)); sh.fill.solid(); sh.fill.fore_color.rgb=rgb(fill); sh.line.color.rgb=rgb('B7D8E8')
        txt(slide,x+0.15,y+0.12,w-0.3,0.28,title,13,True,'065A82'); txt(slide,x+0.15,y+0.48,w-0.3,h-0.58,body,10,False,'333333')
    def bullets(slide,x,y,w,h,items,size=13,color='333333'):
        tb=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=tb.text_frame; tf.word_wrap=True; tf.margin_left=0; tf.margin_right=0
        tf.clear()
        for idx,it in enumerate(items):
            p=tf.paragraphs[0] if idx==0 else tf.add_paragraph(); p.text=it; p.level=0; p.font.name='Arial'; p.font.size=Pt(size); p.font.color.rgb=rgb(color); p.space_after=Pt(5)
        return tb
    def bg(slide,color):
        sh=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,0,0,prs.slide_width,prs.slide_height); sh.fill.solid(); sh.fill.fore_color.rgb=rgb(color); sh.line.fill.background()
    slides=[
        ('BESARAN DAN SATUAN','Fisika Kelas X — Kurikulum Merdeka',['Materi ajar untuk memahami pengukuran, satuan SI, dimensi, angka penting, dan konversi satuan.']),
        ('Tujuan Pembelajaran','Setelah pembelajaran, peserta didik mampu:', ['Menjelaskan besaran dan satuan','Membedakan besaran pokok dan turunan','Menentukan dimensi besaran fisis','Memeriksa homogenitas persamaan','Menerapkan angka penting','Menulis notasi ilmiah','Melakukan konversi satuan']),
        ('Apa Itu Besaran?','Konsep dasar pengukuran', ['Besaran adalah sesuatu yang dapat diukur, dinyatakan dengan angka, dan memiliki satuan.','Contoh: panjang, massa, waktu, suhu, gaya.','Bukan besaran: rajin, indah, sedih.']),
        ('Satuan Baku dan Tidak Baku','Mengapa standar penting?', ['Satuan baku: nilainya tetap dan diakui internasional, misalnya meter, kilogram, sekon.','Satuan tidak baku: nilainya berubah-ubah, misalnya jengkal, depa, langkah.']),
        ('7 Besaran Pokok SI','PaMaWa SuKu InJu', ['Panjang — meter — [L]','Massa — kilogram — [M]','Waktu — sekon — [T]','Suhu — kelvin — [theta]','Kuat arus — ampere — [I]','Intensitas cahaya — kandela — [J]','Jumlah zat — mol — [N]']),
        ('Besaran Turunan','Dibentuk dari besaran pokok', ['Luas = panjang × lebar → m2','Volume = panjang × lebar × tinggi → m3','Kecepatan = jarak/waktu → m/s','Gaya = massa × percepatan → newton']),
        ('Contoh Besaran Turunan','Rumus, satuan, dimensi', ['Kecepatan: [L][T]-1','Percepatan: [L][T]-2','Gaya: [M][L][T]-2','Energi: [M][L]2[T]-2','Tekanan: [M][L]-1[T]-2']),
        ('Sistem Satuan Internasional','SI sebagai bahasa universal fisika', ['Satuan SI bersifat tetap, mudah ditiru, dan berlaku internasional.','Contoh: m, kg, s, A, K, mol, cd.','Dengan SI, hasil pengukuran dapat dibandingkan secara global.']),
        ('Prefiks SI','Memudahkan angka sangat besar/kecil', ['kilo (k) = 10^3','mega (M) = 10^6','mili (m) = 10^-3','mikro (u) = 10^-6','nano (n) = 10^-9']),
        ('Dimensi','Bahasa struktur suatu besaran', ['Dimensi menyatakan besaran turunan dalam bentuk besaran pokok.','Contoh: kecepatan = [L][T]-1.','Dimensi tidak bergantung pada satuan yang dipakai.']),
        ('Analisis Dimensi','Memeriksa kebenaran rumus', ['Prinsip: dimensi ruas kiri harus sama dengan ruas kanan.','Jika tidak sama, persamaan pasti salah secara fisika.','Jika sama, persamaan mungkin benar tetapi masih perlu pembuktian eksperimen.']),
        ('Contoh Homogenitas','v2 = v0 2 + 2as', ['Ruas kiri: [v2] = [L]2[T]-2','v0 2 memiliki dimensi [L]2[T]-2','2as = [L][T]-2 × [L] = [L]2[T]-2','Jadi persamaan homogen.']),
        ('Angka Penting','Menunjukkan ketelitian pengukuran', ['Semua angka bukan nol adalah angka penting.','Nol di antara angka bukan nol adalah angka penting.','Nol di depan angka bukan nol bukan angka penting.','Nol di belakang koma setelah angka bukan nol adalah angka penting.']),
        ('Operasi Angka Penting','Aturan hasil akhir', ['Penjumlahan/pengurangan: ikuti jumlah desimal paling sedikit.','Perkalian/pembagian: ikuti jumlah angka penting paling sedikit.','Contoh: 2,5 × 3,21 = 8,0.']),
        ('Notasi Ilmiah','Bentuk a × 10^n', ['Digunakan untuk angka sangat besar atau sangat kecil.','Syarat: 1 <= a < 10.','Contoh: 150.000.000 = 1,5 × 10^8.','0,000072 = 7,2 × 10^-5.']),
        ('Konversi Satuan','Gunakan faktor konversi', ['72 km/jam = 72 × 1000/3600 m/s = 20 m/s.','km/jam ke m/s: bagi 3,6.','m/s ke km/jam: kali 3,6.']),
        ('Rangkuman','Inti pembelajaran', ['Besaran harus dapat diukur dan memiliki satuan.','Besaran pokok ada 7 dalam SI.','Besaran turunan dibentuk dari kombinasi besaran pokok.','Dimensi membantu memeriksa rumus.','Angka penting menjaga ketelitian hasil ukur.']),
        ('Terima Kasih','Physic Learn — SMAN 1 Singkep Selatan', ['Pertanyaan pemantik: Mengapa satuan baku sangat penting dalam sains dan teknologi?'])
    ]
    for idx,(title,sub,items) in enumerate(slides):
        sl=prs.slides.add_slide(blank)
        if idx in (0,len(slides)-1):
            bg(sl,'065A82'); add_title(sl,title,sub,True)
            card(sl,0.8,2.0,8.4,1.6,'Fokus Diskusi',items[0] if items else '', 'FFFFFF')
            txt(sl,0.8,4.9,8.4,0.3,'Bang Fatih / Physic Learn',10,False,'FFFFFF','center')
        else:
            add_title(sl,title,sub,False)
            # motif circles / atom-like visual
            sl.shapes.add_shape(MSO_SHAPE.OVAL, Inches(8.55), Inches(0.25), Inches(0.45), Inches(0.45)).fill.solid(); sl.shapes[-1].fill.fore_color.rgb=rgb('1C7293'); sl.shapes[-1].line.fill.background()
            sl.shapes.add_shape(MSO_SHAPE.OVAL, Inches(9.05), Inches(0.55), Inches(0.28), Inches(0.28)).fill.solid(); sl.shapes[-1].fill.fore_color.rgb=rgb('21295C'); sl.shapes[-1].line.fill.background()
            if idx in (4,5,6,8):
                cols=2; x0=0.7; y0=1.35
                for j,it in enumerate(items):
                    x=x0+(j%cols)*4.4; y=y0+(j//cols)*0.75
                    card(sl,x,y,4.0,0.55,str(j+1),it,'E8F4FA')
            else:
                bullets(sl,0.8,1.35,5.9,3.7,items,13)
                card(sl,7.0,1.55,2.3,2.9,'Catatan Guru','Gunakan contoh pengukuran nyata di kelas agar konsep lebih kontekstual.','E8F4FA')
            txt(sl,0.55,5.18,8.9,0.25,'Physic Learn — SMAN 1 Singkep Selatan',8,False,'777777','center')
        notes=sl.notes_slide.notes_text_frame; notes.text=f'Catatan penyaji: Jelaskan slide {idx+1} dengan contoh sederhana dan ajak siswa berdiskusi.'
    path=OUT/'Presentasi_Besaran_dan_Satuan_Kelas_X.pptx'; prs.save(path); return path

if __name__ == '__main__':
    made=[build_soal_pdf(), build_lkpd_pdf(), build_ppt()]
    for f in made:
        print(f, 'OK', f.exists(), f.stat().st_size)
    for f in [OUT/'Materi_Ajar_Besaran_dan_Satuan_Kelas_X.pdf', OUT/'Soal_Latihan_Besaran_dan_Satuan_Kelas_X.pdf', OUT/'LKPD_Besaran_dan_Satuan_Kelas_X.pdf']:
        if f.exists(): print('PAGES', f.name, len(PdfReader(str(f)).pages))
    print('PPT created:', (OUT/'Presentasi_Besaran_dan_Satuan_Kelas_X.pptx').exists())
