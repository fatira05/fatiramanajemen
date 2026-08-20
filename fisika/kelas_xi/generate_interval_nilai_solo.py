#!/usr/bin/env python3
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.page import PageMargins
from pathlib import Path

out=Path('/home/ubuntu/materi_fisika/kelas_xi/Interval_Nilai_SOLO_Hukum_II_Newton.xlsx')
out.parent.mkdir(parents=True,exist_ok=True)
wb=Workbook()

DARK='12324A'; MID='2D5B7A'; TEAL='4C86B8'; LIGHT='EAF3F8'; YELLOW='FFF4CC'; GREEN='E4F5E9'; PURPLE='EDE7F6'
WHITE='FFFFFF'; GRAY='666666'
thin=Side(style='thin',color='9BBFD4'); all_t=Border(left=thin,right=thin,top=thin,bottom=thin)

def C(ws,r,c,val,fc='243238',bg=None,sz=9.5,bl=False,h='left',va='center'):
    cl=ws.cell(r,c,str(val))
    cl.font=Font(name='Arial',bold=bl,size=sz,color=fc)
    if bg: cl.fill=PatternFill('solid',fgColor=bg)
    cl.alignment=Alignment(horizontal=h,vertical=va,wrap_text=True)
    cl.border=all_t

def M(ws,r1,c1,r2,c2,val,fc='243238',bg=None,sz=9.5,bl=False,h='center',va='center'):
    ws.merge_cells(start_row=r1,start_column=c1,end_row=r2,end_column=c2)
    C(ws,r1,c1,val,fc,bg,sz,bl,h,va)

#===== SHEET 1 =====
s1=wb.active; s1.title='Panduan'
s1.sheet_view.showGridLines=False; s1.page_setup.paperSize=s1.PAPERSIZE_A4
s1.page_margins=PageMargins(left=0.5,right=0.5,top=0.5,bottom=0.5)
s1.print_options.horizontalCentered=True
M(s1,1,1,1,7,'SISTEM INTERVAL NILAI TAKSONOMI SOLO',WHITE,DARK,14,True)
M(s1,2,1,2,7,'HUKUM II NEWTON — KELAS XI',WHITE,MID,10,True)
for i,(k,v) in enumerate([('Prinsip','Setiap level punya rentang. Nilai berdasarkan level tertinggi.'),
    ('Nilai 100','Dicapai saat Relasional (Cakap).'),
    ('Nilai Bonus','Extended Abstract (Mahir) = bonus +20 maks.'),
    ('Rentang','MB:0-55 | Layak:56-79 | Cakap:80-100 | Mahir:100+bonus')],4):
    C(s1,i,1,k,WHITE,TEAL,10,True)
    M(s1,i,2,i,7,v,'243238',LIGHT,9.5,False,'left')
for ci,h in enumerate(['Tahap SOLO','Level','Rentang Skor','Nilai Akhir','Keterangan'],1): C(s1,9,ci,h,WHITE,DARK,9,True,'center','center')
for i,(a,b,c,d,e) in enumerate([('Unistruktural','Mulai Berkembang','0-55','0-55','Menyebutkan 1-2 fakta'),
    ('Multistruktural','Layak','56-79','56-79','Menjelaskan beberapa konsep'),
    ('Relasional','Cakap','80-100','80-100','Menghubungkan & menganalisis'),
    ('Extended Abstract','Mahir','80-100','100+bonus','Transfer ke konteks baru')],10):
    bg=[GREEN,LIGHT,YELLOW,PURPLE][i-10]
    for j,val in enumerate([a,b,c,d,e]): C(s1,i,j+1,val,'000000',bg,9,bl=(j in [0,3]),h='center' if j!=4 else 'left')
M(s1,15,1,15,7,'SISTEM BONUS',WHITE,TEAL,10,True)
for i,v in enumerate(['Setiap soal Mahir benar bonus +4 (maks +20).','Nilai akhir maks = 120.',\
    'Rumus: Nilai = Nilai Relasional + (soal Mahir benar x 4)','Contoh: Relasional 90, 3 soal Mahir benar = 90+12 = 102'],16):
    bg=YELLOW if i%2==0 else LIGHT
    M(s1,i,1,i,7,v,'5D4E00' if i%2==0 else '243238',bg,9,False,'left')

#===== SHEET 2 =====
s2=wb.create_sheet('Contoh Hitung')
s2.sheet_view.showGridLines=False; s2.page_setup.paperSize=s2.PAPERSIZE_A4
s2.page_margins=PageMargins(left=0.4,right=0.4,top=0.5,bottom=0.5)
s2.print_options.horizontalCentered=True
M(s2,1,1,1,8,'CONTOH PERHITUNGAN NILAI SISWA',WHITE,DARK,13,True)
M(s2,2,1,2,8,'Hukum II Newton — Berbasis Taksonomi SOLO',WHITE,MID,10,True)
for ci,h in enumerate(['No','Nama','Unistruktural(5)','Multistruktural(5)','Relasional(5)','Extended(5)','Bonus(x4)','Nilai Akhir'],1):
    C(s2,4,ci,h,WHITE,DARK,9,True,'center','center')
s2.freeze_panes='A5'
for i,r in enumerate([(1,'Alya','5/5(55)','5/5(79)','4/5(92)','2/5','2x4=8','100'),
    (2,'Bima','5/5(55)','4/5(70)','3/5(85)','4/5','4x4=16','101'),
    (3,'Citra','5/5(55)','5/5(79)','5/5(100)','5/5','5x4=20','120'),
    (4,'Dedi','4/5(44)','3/5(58)','2/5(50)','0/5','0','58'),
    (5,'Eka','5/5(55)','5/5(79)','5/5(100)','3/5','3x4=12','112')],5):
    bg=GREEN if i==5 else LIGHT
    for j,val in enumerate(r):
        c='2D5B7A' if j==6 else '000000'
        b=True if j in [0,6,7] else False
        C(s2,i,j+1,val,c,bg,9,b,'center')
M(s2,11,1,11,8,'Nilai Relasional proporsional 80-100. Bonus: +4/soal Mahir. Maks 120.',WHITE,LIGHT,9,False,'left')

#===== SHEET 3 =====
s3=wb.create_sheet('Rubrik Cetak')
s3.sheet_view.showGridLines=False; s3.page_setup.paperSize=s3.PAPERSIZE_A4
s3.page_setup.orientation='landscape'; s3.page_margins=PageMargins(left=0.3,right=0.3,top=0.4,bottom=0.4)
s3.sheet_properties.pageSetUpPr.fitToPage=True; s3.page_setup.fitToWidth=1
s3.print_options.horizontalCentered=True
s3.oddFooter.center.text='SMA Negeri 1 Selayar'; s3.oddFooter.right.text='Halaman &[Page]'
M(s3,1,1,1,9,'RUBRIK PENILAIAN — HUKUM II NEWTON',WHITE,DARK,13,True)
M(s3,2,1,2,9,'Nilai 100 = Relasional | Bonus Mahir maks +20',WHITE,MID,10,True)
for ci,(h,w) in enumerate(zip(['Tahap SOLO','Level','Rentang','Nilai Akhir','Jml Soal','Nilai/S','Kriteria','Contoh Kemampuan','Centang'],[14,14,10,10,8,8,16,16,6]),1):
    C(s3,4,ci,h,WHITE,DARK,9,True,'center','center')
    s3.column_dimensions[get_column_letter(ci)].width=w
s3.freeze_panes='A5'
for i,r in enumerate([('Unistruktural','Mulai Berkembang','0-55','0-55','5','11','Menyebut fakta','Satuan,symbol,bunyi'),
    ('Multistruktural','Layak','56-79','56-79','5','~4.8','Menjelaskan konsep','Hubungan F,m,a'),
    ('Relasional','Cakap','80-100','80-100','5','4','Analisis','GLBB,katrol,gerak'),
    ('Extended Abstract','Mahir','80-100','100+bonus','5','+4','Transfer','Evaluasi,rancangan')],5):
    bg=[GREEN,LIGHT,YELLOW,PURPLE][i-5]
    for j,val in enumerate(r):
        C(s3,i,j+1,val,'000000',bg,9,bl=(j==0),h='center' if j in [0,1,2,3,4,5,8] else 'left')
    C(s3,i,9,'☐','2D5B7A',bg,12,False,'center')
M(s3,10,1,10,9,'Rumus: Relasional=80+(soal benarx4). Bonus=soal Mahir benarx4. Maks 120.',WHITE,LIGHT,9,False,'left')

wb.save(out)
print('OK:', out)
print('sheets:',[x.title for x in wb.worksheets])
