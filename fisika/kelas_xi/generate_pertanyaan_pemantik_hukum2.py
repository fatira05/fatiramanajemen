#!/usr/bin/env python3
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

DARK=HexColor('#12324A'); MID=HexColor('#2D5B7A'); TEAL=HexColor('#4C86B8'); LIGHT=HexColor('#EAF3F8')
YELLOW=HexColor('#FFF4CC'); GREEN=HexColor('#E4F5E9'); PURPLE=HexColor('#EDE7F6'); GRAY=HexColor('#666666')

OUT=Path('/home/ubuntu/materi_fisika/kelas_xi/Pertanyaan_Pemantik_Hukum_II_Newton.pdf')
OUT.parent.mkdir(parents=True, exist_ok=True)
LM=1.8*cm; RM=1.8*cm; TM=1.6*cm; BM=1.6*cm; PW,PH=A4; UW=PW-LM-RM

def SS():
    s=getSampleStyleSheet()
    return {'t':ParagraphStyle('t',s['Title'],fontName='Helvetica-Bold',fontSize=16,leading=20,alignment=TA_CENTER,textColor=DARK,spaceAfter=10),
            'h1':ParagraphStyle('h1',s['Heading1'],fontName='Helvetica-Bold',fontSize=12,leading=15,textColor=white,backColor=DARK,spaceBefore=8,spaceAfter=6,borderPadding=(5,7,5,7)),
            'h2':ParagraphStyle('h2',s['Heading2'],fontName='Helvetica-Bold',fontSize=10.5,leading=13,textColor=DARK,spaceBefore=4,spaceAfter=3),
            'q':ParagraphStyle('q',s['Normal'],fontName='Helvetica',fontSize=9.5,leading=13,textColor=HexColor('243238'),spaceAfter=3,leftIndent=6)}
ST=SS()
def footer(cv,doc):
    cv.saveState()
    cv.setStrokeColor(MID); cv.setLineWidth(0.4)
    cv.line(LM,BM+0.6*cm,PW-RM,BM+0.6*cm)
    cv.setFont('Helvetica',7.5); cv.setFillColor(GRAY)
    cv.drawString(LM,BM+0.15*cm,'SMA Negeri 1 Selayar — Pertanyaan Pemantik Hukum II Newton')
    cv.drawRightString(PW-RM,BM+0.15*cm,f'Halaman {doc.page}')
    cv.restoreState()

def section(t): return Paragraph(t,ST['h1'])
def soalb(lv_s,soal,bg):
    rows=[[Paragraph(f'<b>Level: {lv_s}</b>',ST['h2'])]]+[[Paragraph(f'{j}. {q}',ST['q'])] for j,q in enumerate(soal,1)]
    t=Table(rows,colWidths=[UW])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),bg),('BOX',(0,0),(-1,-1),0.5,MID),('PADDING',(0,0),(-1,-1),6),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return t

# ========== DATA ==========
LV=[('Unistruktural (Mulai Berkembang)',GREEN),('Multistruktural (Layak)',LIGHT),('Relasional (Cakap)',YELLOW),('Extended Abstract (Mahir)',PURPLE)]

TP1=[
    ['Apa satuan SI dari gaya?','Apa satuan SI dari massa?','Apa satuan SI dari percepatan?','Sebutkan satu alat untuk mengukur gaya!','Apakah massa dan berat itu sama?'],
    ['Sebutkan rumus Hukum II Newton!','Sebutkan tiga besaran dalam Hukum II Newton!','Apa simbol untuk gaya? massa? percepatan?','Identifikasi arah gaya pada benda ditarik ke kanan!','Apa dimensi dari gaya?'],
    ['Mengapa gaya termasuk besaran vektor?','Jika dua gaya berlawanan arah, bagaimana resultannya?','Apa yang dimaksud dengan gaya total (Sigma F)?','Mengapa massa benda mempengaruhi percepatan?','Bagaimana hubungan antara F dan a?'],
    ['Identifikasi gaya-gaya pada roket saat lepas landas!','Apa perbedaan gaya aksi pada Hk 3 dengan F pada Hk 2?','Cari contoh Hk 2 Newton di rumahmu!','Prediksi gerak benda jika gaya berubah terhadap waktu!','Mengapa berat astronot di bulan lebih kecil dari di bumi?']
]

TP2=[
    ['Jelaskan secara singkat apa itu gaya!','Jelaskan apa yang dimaksud dengan massa!','Jelaskan arti percepatan!','Jelaskan Hukum II Newton dengan katamu sendiri!','Jelaskan hubungan antara gaya dan gerak!'],
    ['Jelaskan hubungan F, m, dan a menggunakan rumus!','Jelaskan kenapa massa besar menghasilkan a kecil!','Jelaskan kenapa arah a sama dengan arah F!','Jelaskan kenapa satuan gaya kg m/s^2!','Jelaskan perbedaan massa dan berat!'],
    ['Jelaskan Hk II Newton dengan konsep kelembaman!','Jelaskan kenapa benda berat sulit dipercepat!','Jelaskan peran massa mempertahankan keadaan gerak!','Jelaskan kenapa Sigma F=0 pada benda diam!','Hubungkan Hk II Newton dengan Hk I Newton!'],
    ['Jelaskan roket meluncur dengan Hk II Newton!','Jelaskan penumpang terdorong ke belakang saat mobil digas!','Jelaskan Hk II pada kecelakaan lalu lintas!','Jelaskan Hk II pada sistem katrol!','Jelaskan Sigma F=0 dengan GLB!']
]

TP3=[
    ['Benda 2 kg dikenai F=10 N. Hitung a!','Benda 10 kg, a=2 m/s^2. Hitung F!','F=50 N, a=5 m/s^2. Hitung m!','Benda diam, Sigma F=0. Berapa a?','Benda v konstan. Berapa Sigma F?'],
    ['Dua F=10 N kanan, 4 N kiri pada benda 2 kg. Hitung a!','Benda 5 kg di bidang licin ditarik 20 N. Hitung a!','Benda 8 kg, a=3 m/s^2. Hitung F total!','Bandingkan a benda 2 kg dan 4 kg jika F=12 N!','Benda 6 kg, vt=20 m/s dari diam dalam 4 s. Hitung F!'],
    ['Dua benda m1=4 kg, m2=6 kg melalui katrol. Hitung a sistem!','Balok 5 kg di bidang miring 30 derajat licin. Hitung a!','m1=2 kg, m2=3 kg diikat tali di bidang licin ditarik 15 N. Hitung tegangan tali!','Orang 60 kg di lift dipercepat ke atas 2 m/s^2. Hitung gaya normal!','Benda 4 kg di timbangan di lift dipercepat ke bawah 2 m/s^2. Analisis!'],
    ['Rancang diagram gaya mobil 1000 kg dg gaya mesin 5000 N dan gesekan 1000 N!','Analisis roket 5000 kg dg gaya dorong 60000 N!','Evaluasi: Massa lebih besar pasti butuh F lebih besar untuk a sama?','Benda 2 kg dikenai F(t)=4t. Analisis gerak t=0 hingga t=5!','Rancang soal analisis Hk II dengan sistem dua benda dan gesekan!']
]

TP_LABEL=['TP1: MENGIDENTIFIKASI HUKUM II NEWTON','TP2: MENJELASKAN HUKUM II NEWTON','TP3: MENGANALISIS HUKUM II NEWTON']
TP_DATA=[TP1,TP2,TP3]

doc=SimpleDocTemplate(str(OUT),pagesize=A4,leftMargin=LM,rightMargin=RM,topMargin=TM,bottomMargin=BM)
story=[]

story.append(Paragraph('<b>KUMPULAN PERTANYAAN PEMANTIK</b>',ST['t']))
story.append(Paragraph('<b>HUKUM II NEWTON — KELAS XI SEMESTER 1</b>',ST['t']))
story.append(Spacer(1,0.5*cm))

# identity
info=Table([
    [Paragraph('<b>Sekolah:</b> SMA Negeri 1 Selayar',ST['q']),Paragraph('<b>Mata Pelajaran:</b> Fisika',ST['q'])],
    [Paragraph('<b>Total:</b> 60 soal (20/TP)',ST['q']),Paragraph('<b>Level:</b> Unistruktural hingga Extended Abstract',ST['q'])],
],colWidths=[UW/2,UW/2])
info.setStyle(TableStyle([('BOX',(0,0),(-1,-1),0.5,MID),('GRID',(0,0),(-1,-1),0.3,MID),('BACKGROUND',(0,0),(-1,-1),LIGHT),('PADDING',(0,0),(-1,-1),6)]))
story.append(info)
story.append(PageBreak())

for tp_lbl, tp_q in zip(TP_LABEL,TP_DATA):
    story.append(section(tp_lbl))
    story.append(Spacer(1,0.2*cm))
    for (lv_name,lv_bg), soal in zip(LV,tp_q):
        story.append(soalb(lv_name,soal,lv_bg))
        story.append(Spacer(1,0.15*cm))
    story.append(PageBreak())

doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(f'PDF generated: {OUT}')
