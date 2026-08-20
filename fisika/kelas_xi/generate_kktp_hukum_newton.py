#!/usr/bin/env python3
"""Generate KKTP Hukum Newton Kelas XI dengan rubrik Taksonomi SOLO"""
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.page import PageMargins
from pathlib import Path

out = Path('/home/ubuntu/materi_fisika/kelas_xi/KKTP_Hukum_Newton_Kelas_XI.xlsx')
out.parent.mkdir(parents=True, exist_ok=True)
wb = Workbook()

DARK = '12324A'; MID = '2D5B7A'; TEAL = '4C86B8'; LIGHT = 'EAF3F8'
LIGHT2 = 'F7FBFE'; YELLOW = 'FFF4CC'; GREEN = 'E4F5E9'; PURPLE = 'EDE7F6'
WHITE = 'FFFFFF'; GRAY = '666666'

thin = Side(style='thin', color='9BBFD4'); all_t = Border(left=thin, right=thin, top=thin, bottom=thin)

def merge_style(ws, r1,c1,r2,c2,text='',bg=None,font_color='243238',bold=False,size=9.5,align_h='center',align_v='center'):
    ws.merge_cells(start_row=r1,start_column=c1,end_row=r2,end_column=c2)
    c=ws.cell(r1,c1); c.value=text; c.font=Font(name='Arial',bold=bold,size=size,color=font_color)
    c.alignment=Alignment(horizontal=align_h,vertical=align_v,wrap_text=True)
    if bg: c.fill=PatternFill('solid',fgColor=bg)
    c.border=all_t
    return c

# ---- COVER ----
cv=wb.active; cv.title='Sampul'
cv.sheet_view.showGridLines=False; cv.page_setup.paperSize=cv.PAPERSIZE_A4
cv.page_margins=PageMargins(left=0.5,right=0.5,top=0.6,bottom=0.6)
merge_style(cv,1,1,1,7,'KRITERIA KETERCAPAIAN TUJUAN PEMBELAJARAN (KKTP)',DARK,WHITE,True,14)
cv.row_dimensions[1].height=28
merge_style(cv,2,1,2,7,'Hukum Newton — Kelas XI Semester 1',MID,WHITE,False,11)
cv.row_dimensions[2].height=20
info=[('Mata Pelajaran','Fisika'),('Kelas/Semester','XI/1'),('Topik/ATP','Hukum Newton'),('Pendekatan','Taksonomi SOLO'),('Jumlah TP','3'),('Sekolah','SMA Negeri 1 Selayar'),('Tahun','2024/2025')]
for i,(k,v) in enumerate(info,4):
    ws=cv.cell(i,1,k); ws.font=Font(name='Arial',bold=True,size=10,color='243238')
    ws.fill=PatternFill('solid',fgColor=LIGHT); ws.alignment=Alignment(horizontal='left',vertical='center'); ws.border=all_t
    merge_style(cv,i,2,i,7,v,bg=LIGHT2,size=10,align_h='left')
    cv.row_dimensions[i].height=18
cv.column_dimensions['A'].width=20
for c in 'BCDEFG': cv.column_dimensions[c].width=12

# ---- Helper: build TP sheet ----
SOLO_LV=[('Unistruktural','Mulai Berkembang',YELLOW),('Multistruktural','Layak',GREEN),('Relasional','Cakap',LIGHT),('Extended Abstract','Mahir',PURPLE)]

def build_tp(ws,tp,verb,desc,indikators,soals,kktps):
    ws.sheet_view.showGridLines=False; ws.page_setup.paperSize=ws.PAPERSIZE_A4
    ws.page_setup.orientation='landscape'; ws.page_margins=PageMargins(left=0.3,right=0.3,top=0.4,bottom=0.4)
    ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToWidth=1
    ws.print_options.horizontalCentered=True
    ws.oddFooter.center.text='SMA Negeri 1 Selayar — KKTP Hukum Newton Kelas XI'
    ws.oddFooter.right.text='Halaman &[Page]'
    merge_style(ws,1,1,1,11,'KRITERIA KETERCAPAIAN TUJUAN PEMBELAJARAN (KKTP)',DARK,WHITE,True,13)
    ws.row_dimensions[1].height=22
    merge_style(ws,2,1,2,11,'ATP: Hukum Newton — Fisika Kelas XI',MID,WHITE,False,10)
    ws.row_dimensions[2].height=16
    merge_style(ws,3,1,3,11,f'{tp} | Kata Kerja: {verb}',TEAL,WHITE,True,11)
    ws.row_dimensions[3].height=18
    merge_style(ws,4,1,4,11,f'Deskripsi: {desc}',bg=LIGHT2,size=9.5,align_h='left',align_v='center')
    ws.row_dimensions[4].height=16
    hd=['No','Tahap SOLO','Level','Deskripsi KKTP','Indikator/Bukti Belajar','Contoh Soal','Catatan Guru','MB','L','C','M']
    wd=[4,16,14,28,30,30,22,5,5,5,5]
    for ci,(h,w) in enumerate(zip(hd,wd),1):
        c=ws.cell(5,ci,h); c.font=Font(name='Arial',bold=True,size=9,color=WHITE)
        c.fill=PatternFill('solid',fgColor=DARK)
        c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); c.border=all_t
        ws.column_dimensions[get_column_letter(ci)].width=w
    ws.row_dimensions[5].height=28; ws.freeze_panes='A6'
    merge_style(ws,5,8,5,11,'Centang Level',DARK,WHITE,True,8)
    for ri,((sn,ln,bg),ind,soal,kktp) in enumerate(zip(SOLO_LV,indikators,soals,kktps),6):
        ws.cell(ri,1,ri-5).font=Font(name='Arial',bold=True,size=10); ws.cell(ri,1).fill=PatternFill('solid',fgColor=bg)
        ws.cell(ri,1).alignment=Alignment(horizontal='center',vertical='center'); ws.cell(ri,1).border=all_t
        for ci,v in [(2,sn),(3,ln)]:
            c=ws.cell(ri,ci,v); c.font=Font(name='Arial',bold=True,size=9.5,color='12324A')
            c.fill=PatternFill('solid',fgColor=bg); c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); c.border=all_t
        c=ws.cell(ri,4,kktp); c.font=Font(name='Arial',size=9,color='243238')
        c.fill=PatternFill('solid',fgColor=bg); c.alignment=Alignment(horizontal='left',vertical='top',wrap_text=True); c.border=all_t
        c=ws.cell(ri,5,'\n'.join('• '+x for x in ind)); c.font=Font(name='Arial',size=9,color='243238')
        c.fill=PatternFill('solid',fgColor=bg); c.alignment=Alignment(horizontal='left',vertical='top',wrap_text=True); c.border=all_t
        c=ws.cell(ri,6,soal); c.font=Font(name='Arial',size=9,color='243238')
        c.fill=PatternFill('solid',fgColor=bg); c.alignment=Alignment(horizontal='left',vertical='top',wrap_text=True); c.border=all_t
        c=ws.cell(ri,7,''); c.fill=PatternFill('solid',fgColor=WHITE); c.border=all_t
        c.alignment=Alignment(horizontal='left',vertical='top',wrap_text=True)
        for ti in range(8,12):
            ct=ws.cell(ri,ti,'☐'); ct.font=Font(name='Arial',size=12,color='2D5B7A')
            ct.fill=PatternFill('solid',fgColor=WHITE); ct.alignment=Alignment(horizontal='center',vertical='center'); ct.border=all_t
        ws.row_dimensions[ri].height=85
    sr=10; merge_style(ws,sr,1,sr,11,'MB=Mulai Berkembang, L=Layak, C=Cakap, M=Mahir. Beri tanda ☑ pada kolom sesuai level capaian.',LIGHT2,GRAY,False,8.5,'left','center')
    ws.row_dimensions[sr].height=20

# TP 1
build_tp(wb.create_sheet('TP1 Identifikasi'),'TP 1','Mengidentifikasi',
    'Siswa mampu mengidentifikasi Hukum 1, 2, dan 3 Newton.',
    [['Menyebutkan bunyi salah satu Hukum Newton.','Menunjuk contoh sederhana satu hukum.'],
     ['Menyebutkan bunyi Hk 1,2,3 Newton secara terpisah.','Memberi satu contoh tiap hukum.'],
     ['Membedakan ketiga hukum berdasarkan kondisi gerak.','Mengidentifikasi hukum pada situasi tertentu.'],
     ['Mengidentifikasi lebih dari satu hukum pada satu fenomena.','Memberi contoh baru di luar contoh guru.']],
    ['Sebutkan bunyi Hukum 1 Newton!','Sebutkan bunyi Hukum 1,2,3 dan contoh masing-masing.',
     'Buku diam di atas meja. Hukum mana yang berlaku?','Pada peristiwa astronaut mendorong satelit, hukum apa saja yang terlibat?'],
    ['Menyebutkan minimal satu bunyi Hk Newton.','Menyebutkan bunyi ketiga Hk Newton.',
     'Mengidentifikasi hukum pada suatu situasi dengan alasan.','Mengidentifikasi beberapa hukum pada satu fenomena dan memberi contoh baru.'])

# TP 2
build_tp(wb.create_sheet('TP2 Menjelaskan'),'TP 2','Menjelaskan',
    'Siswa mampu menjelaskan Hukum 1, 2, dan 3 Newton.',
    [['Menjelaskan Hk 1 Newton (kelembaman).','Memberi contoh benda diam/bergerak GLB.'],
     ['Menjelaskan Hk 1,2,3 Newton secara terpisah.','Menyebut rumus F=ma.','Menjelaskan aksi-reaksi.'],
     ['Menjelaskan hubungan gaya, massa, percepatan.','Menjelaskan aksi=reaksi namun arah berlawanan.'],
     ['Menjelaskan ketiga hukum terintegrasi pada satu fenomena.','Menyajikan penjelasan dengan contoh kontekstual orisinal.']],
    ['Jelaskan kelembaman pada Hk 1 Newton!','Jelaskan Hk 2 dan tulis rumusnya. Apa itu aksi-reaksi?',
     'Mengapa gaya aksi=reaksi tapi arah berlawanan?','Jelaskan peluncuran roket menggunakan 3 Hukum Newton!'],
    ['Menjelaskan minimal satu Hk Newton dengan benar.','Menjelaskan ketiga Hk Newton secara terpisah.',
     'Menjelaskan hubungan antar konsep Hk Newton.','Menjelaskan ketiga Hk Newton terintegrasi pada satu fenomena.'])

# TP 3
build_tp(wb.create_sheet('TP3 Menganalisis'),'TP 3','Menganalisis',
    'Siswa mampu menganalisis penerapan Hukum Newton secara kualitatif dan kuantitatif.',
    [['Menganalisis satu situasi dengan satu Hk Newton.','Menentukan gerak berdasarkan gaya.'],
     ['Menganalisis beberapa situasi dengan Hk Newton.','Menghitung F, m, atau a.','Menentukan pasangan aksi-reaksi.'],
     ['Menganalisis sistem benda dengan beberapa gaya.','Menerapkan Hk Newton pada katrol/bidang miring.'],
     ['Merancang analisis mandiri pada fenomena kompleks.','Mengevaluasi pernyataan dan memberi argumen.','Menyajikan diagram gaya lengkap.']],
    ['Benda 5 kg diam. Hukum mana yang berlaku?','Benda 10 kg didorong 50 N. Hitung a!',
     'Dua benda dihubungkan tali pada bidang licin ditarik 30 N. Analisis!','Rancang analisis gaya pada mobil berakselerasi. Sertakan diagram dan hitungan!'],
    ['Menganalisis satu situasi sederhana dengan satu hukum.','Menganalisis beberapa situasi dan menghitung besaran.',
     'Menganalisis sistem benda kompleks secara logis.','Merancang analisis mandiri, diagram gaya, dan argumen ilmiah.'])

# ---- SHEET RUBRIK ----
rb=wb.create_sheet('Rubrik Cetak')
rb.sheet_view.showGridLines=False; rb.page_setup.paperSize=rb.PAPERSIZE_A4
rb.page_setup.orientation='landscape'; rb.page_margins=PageMargins(left=0.3,right=0.3,top=0.5,bottom=0.5)
rb.sheet_properties.pageSetUpPr.fitToPage=True; rb.page_setup.fitToWidth=1
rb.print_options.horizontalCentered=True
rb.oddFooter.center.text='SMA Negeri 1 Selayar — Rubrik KKTP Hukum Newton'
rb.oddFooter.right.text='Halaman &[Page]'

merge_style(rb,1,1,1,10,'RUBRIK PENILAIAN KKTP — HUKUM NEWTON KELAS XI',DARK,WHITE,True,13)
rb.row_dimensions[1].height=22
merge_style(rb,2,1,2,10,'Fisika Kelas XI | ATP: Hukum Newton | SMA Negeri 1 Selayar',MID,WHITE,False,10)
rb.row_dimensions[2].height=16
hd2=['TP','Tahap SOLO','Level','Kriteria Ketercapaian','Bukti Belajar','Contoh Soal/Tugas','MB☐','L☐','C☐','M☐']
wd2=[10,16,14,30,30,28,6,6,6,6]
for ci,(h,w) in enumerate(zip(hd2,wd2),1):
    c=rb.cell(3,ci,h); c.font=Font(name='Arial',bold=True,size=9,color=WHITE)
    c.fill=PatternFill('solid',fgColor=DARK)
    c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); c.border=all_t
    rb.column_dimensions[get_column_letter(ci)].width=w
rb.row_dimensions[3].height=24; rb.freeze_panes='A4'

rows=[
    ('TP1\nIdentifikasi','Unistruktural','Mulai Berkembang',YELLOW,'Menyebutkan minimal satu bunyi Hk Newton.','Menyebutkan bunyi salah satu hukum.','Sebutkan bunyi Hukum 1 Newton!'),
    ('','Multistruktural','Layak',GREEN,'Menyebutkan bunyi ketiga Hk Newton.','Menyebutkan ketiga hukum dan satu contoh.','Sebutkan bunyi Hukum 1,2,3 Newton!'),
    ('','Relasional','Cakap',LIGHT,'Mengidentifikasi hukum pada situasi tertentu.','Menentukan hukum dan memberi alasan.','Buku diam di atas meja, hukum mana?'),
    ('','Extended Abstract','Mahir',PURPLE,'Mengidentifikasi beberapa hukum sekali gus.','Memberi contoh baru di luar contoh guru.','Astronaut mendorong satelit, hukum apa yang terlibat?'),
    ('TP2\nMenjelaskan','Unistruktural','Mulai Berkembang',YELLOW,'Menjelaskan minimal satu Hk Newton dengan benar.','Menjelaskan satu hukum dengan kalimat sendiri.','Jelaskan apa itu kelembaman!'),
    ('','Multistruktural','Layak',GREEN,'Menjelaskan ketiga Hk Newton terpisah.','Menjelaskan ketiga hukum dan rumusnya.','Jelaskan Hk 1,2,3 Newton!'),
    ('','Relasional','Cakap',LIGHT,'Menjelaskan hubungan antar konsep.','Menjelaskan kaitan F,m,a.','Mengapa aksi=reaksi tapi arah berlawanan?'),
    ('','Extended Abstract','Mahir',PURPLE,'Menjelaskan ketiga hukum terintegrasi.','Penjelasan menyeluruh dan kontekstual.','Jelaskan roket menggunakan 3 Hk Newton!'),
    ('TP3\nMenganalisis','Unistruktural','Mulai Berkembang',YELLOW,'Menganalisis satu situasi sederhana.','Menentukan kondisi gerak sederhana.','Benda 5 kg diam. Apa yang menyebabkan diam?'),
    ('','Multistruktural','Layak',GREEN,'Menganalisis beberapa situasi.','Menghitung F,m,a.','Benda 10 kg didorong 50 N. Hitung a!'),
    ('','Relasional','Cakap',LIGHT,'Menganalisis sistem benda kompleks.','Sistem dua benda/bidang miring.','Analisis percepatan 2 benda dihubungkan tali!'),
    ('','Extended Abstract','Mahir',PURPLE,'Merancang analisis mandiri + diagram.','Diagram gaya + argumen ilmiah.','Rancang analisis mobil berakselerasi!'),
]
for ri,row in enumerate(rows,4):
    tp,solo,level,bg,kktp,bukti,soal=row
    c=rb.cell(ri,1,tp); c.font=Font(name='Arial',bold=True,size=9,color='243238')
    c.fill=PatternFill('solid',fgColor=YELLOW if tp else LIGHT2); c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); c.border=all_t
    for ci,v in [(2,solo),(3,level)]:
        c=rb.cell(ri,ci,v); c.font=Font(name='Arial',bold=True,size=9,color='12324A')
        c.fill=PatternFill('solid',fgColor=bg); c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); c.border=all_t
    for ci,v in [(4,kktp),(5,bukti),(6,soal)]:
        c=rb.cell(ri,ci,v); c.font=Font(name='Arial',size=8.5,color='243238')
        c.fill=PatternFill('solid',fgColor=bg); c.alignment=Alignment(horizontal='left',vertical='top',wrap_text=True); c.border=all_t
    for ci in range(7,11):
        c=rb.cell(ri,ci,'☐'); c.font=Font(name='Arial',size=12,color='2D5B7A')
        c.fill=PatternFill('solid',fgColor=WHITE); c.alignment=Alignment(horizontal='center',vertical='center'); c.border=all_t
    rb.row_dimensions[ri].height=42

wb.save(out)
print({'saved':str(out),'size':out.stat().st_size,'sheets':[s.title for s in wb.worksheets]})
