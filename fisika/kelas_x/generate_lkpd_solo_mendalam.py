#!/usr/bin/env python3
"""
LKPD Besaran dan Satuan — Berbasis TP & KKTP
Disusun untuk SMAN 1 SINGKEP SELATAN
Guru: Sofian Charistia, S.Pd
Dirancang sesuai standar LKPD mendalam berbasis Taksonomi SOLO
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import cm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
    TableStyle, PageBreak, ListFlowable, ListItem, KeepTogether, HRFlowable)
from pathlib import Path

DARK = HexColor('#12324A'); MID = HexColor('#2D5B7A'); TEAL = HexColor('#4C86B8')
LIGHT = HexColor('#EAF3F8'); WHITE = white; GRAY = HexColor('#666666')
GREEN_LIGHT = HexColor('#E4F5E9'); YELLOW_LIGHT = HexColor('#FFF4CC'); PURPLE_LIGHT = HexColor('#EDE7F6')
BLUE_LIGHT = HexColor('#EAF6FF')
OUT = Path('/home/ubuntu/materi_fisika/kelas_x/LKPD_Besaran_Satuan_SOLO_Mendalam.pdf')

def get_st():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t', ss['Title'], fontName='Helvetica-Bold', fontSize=16, textColor=DARK, alignment=1, spaceAfter=0.3*cm),
        'subtitle': ParagraphStyle('st', ss['Normal'], fontName='Helvetica-Bold', fontSize=11, textColor=MID, alignment=1, spaceAfter=0.6*cm),
        'h1': ParagraphStyle('h1', ss['Heading1'], fontName='Helvetica-Bold', fontSize=13, textColor=DARK, spaceBefore=0.7*cm, spaceAfter=0.3*cm),
        'h2': ParagraphStyle('h2', ss['Heading2'], fontName='Helvetica-Bold', fontSize=11, textColor=TEAL, spaceBefore=0.5*cm, spaceAfter=0.2*cm),
        'h3': ParagraphStyle('h3', ss['Heading3'], fontName='Helvetica-Bold', fontSize=10, textColor=DARK, spaceBefore=0.4*cm, spaceAfter=0.15*cm),
        'body': ParagraphStyle('b', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=HexColor('#243238'), spaceAfter=0.15*cm),
        'bold_body': ParagraphStyle('bb', ss['Normal'], fontName='Helvetica-Bold', fontSize=9.5, leading=13, textColor=HexColor('#243238'), spaceAfter=0.15*cm),
        'instruksi': ParagraphStyle('ins', ss['Normal'], fontName='Helvetica-Oblique', fontSize=9, leading=12, textColor=HexColor('#1A5276'), leftIndent=0.3*cm, rightIndent=0.3*cm, backColor=BLUE_LIGHT, borderPadding=(4,6,4,6), spaceBefore=0.2*cm, spaceAfter=0.2*cm),
        'soal': ParagraphStyle('soal', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=HexColor('#243238'), leftIndent=0.4*cm, spaceAfter=0.15*cm),
        'label_box': ParagraphStyle('lb', ss['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=white, alignment=1),
        'tabel_h': ParagraphStyle('th', ss['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=white, alignment=1),
        'tabel_b': ParagraphStyle('tb', ss['Normal'], fontName='Helvetica', fontSize=8.5, leading=11, textColor=HexColor('#243238'), alignment=0),
        'tabel_b_c': ParagraphStyle('tbc', ss['Normal'], fontName='Helvetica', fontSize=8.5, leading=11, textColor=HexColor('#243238'), alignment=1),
        'footer': ParagraphStyle('ft', ss['Normal'], fontName='Helvetica-Oblique', fontSize=7.5, leading=10, textColor=GRAY),
        'siswa_info': ParagraphStyle('si', ss['Normal'], fontName='Helvetica', fontSize=9, leading=12, textColor=HexColor('#243238')),
        'catatan': ParagraphStyle('cat', ss['Normal'], fontName='Helvetica', fontSize=9, leading=12, textColor=HexColor('#243238'), backColor=YELLOW_LIGHT, borderPadding=(3,5,3,5), spaceBefore=0.15*cm, spaceAfter=0.15*cm),
        'solo_level_header': ParagraphStyle('slh', ss['Normal'], fontName='Helvetica-Bold', fontSize=10, leading=13, textColor=DARK, spaceBefore=0.3*cm, spaceAfter=0.1*cm, alignment=0),
        'solo_question': ParagraphStyle('slq', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=HexColor('#243238'), spaceAfter=3, leftIndent=6),
    }
ST = get_st()

def p(text, style_name='body', **kwargs):
    style = ParagraphStyle(name=style_name, parent=ST[style_name])
    for k, v in kwargs.items(): setattr(style, k, v)
    return Paragraph(text, style)

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(MID); canvas.setLineWidth(0.4)
    canvas.line(doc.leftMargin, doc.bottomMargin+0.6*cm, doc.width+doc.leftMargin, doc.bottomMargin+0.6*cm)
    canvas.setFont('Helvetica', 7.5); canvas.setFillColor(GRAY)
    canvas.drawString(doc.leftMargin, doc.bottomMargin+0.15*cm, 'SMAN 1 SINGKEP SELATAN — LKPD Besaran & Satuan (SOLO Mendalam)')
    canvas.drawRightString(doc.width+doc.leftMargin, doc.bottomMargin+0.15*cm, f'Halaman {doc.page}')
    canvas.restoreState()

def level_box(level_label, bg_color, current_W):
    rows = []
    rows.append([p(f'<b>{level_label}</b>', 'solo_level_header', backColor=bg_color, borderPadding=(3,5,3,5), spaceBefore=0, spaceAfter=0)])
    t = Table(rows, colWidths=[current_W])
    t.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 0.5, MID),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('TOPPADDING', (0,0), (-1,-1), 5),
    ]))
    return t

def identitas_siswa(current_W):
    data = [
        [p('<b>Nama</b> : _________________________', 'siswa_info'),
         p('<b>Kelas</b> : ________', 'siswa_info'),
         p('<b>Tanggal</b> : _______________', 'siswa_info')],
    ]
    t = Table(data, colWidths=[current_W*0.45, current_W*0.2, current_W*0.35])
    t.setStyle(TableStyle([
        ('GRID',(0,0),(-1,-1),0.4,MID), ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('PADDING',(0,0),(-1,-1),5), ('BACKGROUND',(0,0),(-1,-1),LIGHT),
    ]))
    return t

def soal_box_simple(nomor, teks_soal, current_W):
    rows = [[p(f'<b>{nomor}.</b> {teks_soal}', 'soal')]]
    t = Table(rows, colWidths=[current_W])
    t.setStyle(TableStyle([
        ('VALIGN',(0,0),(-1,-1),'TOP'), ('PADDING',(0,0),(-1,-1),4),
        ('BOX',(0,0),(-1,-1),0.25,MID),
        ('TOPPADDING',(0,0),(-1,-1),3), ('BOTTOMPADDING',(0,0),(-1,-1),3),
    ]))
    return t

def isian(teks, jumlah_baris=1, current_W=1.0):
    data = []
    for _ in range(int(jumlah_baris)):
        data.append([p(teks, 'soal'), p('_________________________________________'*1, 'soal')])
    t = Table(data, colWidths=[current_W*0.45, current_W*0.55])
    t.setStyle(TableStyle([
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),3),
        ('GRID',(0,0),(-1,-1),0.15,GRAY),
    ]))
    return t

def tabel_isian(headers, rows_count, current_W, col_widths=None):
    if col_widths is None:
        n = len(headers)
        col_widths = [current_W/n]*n
    data_h = [p(h, 'tabel_h') for h in headers]
    data = [data_h]
    for _ in range(rows_count):
        row = [p('', 'tabel_b')]*len(headers)
        data.append(row)
    t = Table(data, colWidths=col_widths)
    ts = [('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID),
          ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('ALIGN',(0,0),(-1,0),'CENTER'),
          ('BOTTOMPADDING',(0,0),(-1,-1),8), ('TOPPADDING',(0,0),(-1,-1),8),
          ('MINROWHEIGHT',(1,0),(-1,-1),28)]
    t.setStyle(TableStyle(ts))
    return t

def ruang_jawaban(tinggi=3, current_W=460.0, judul="Ruang Jawaban"):
    rows = [[p(f'<b>{judul}</b>', 'tabel_b')]]
    for _ in range(int(tinggi)):
        rows.append([p('_______________________________________________________________', 'soal')])
    t = Table(rows, colWidths=[current_W])
    t.setStyle(TableStyle([
        ('BOX',(0,0),(-1,-1),0.4,MID),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('PADDING',(0,0),(-1,-1),4),
        ('BACKGROUND',(0,0),(0,0),LIGHT),
    ]))
    return t

def label(text, bg, current_W):
    t = Table([[p(text, 'label_box')]], colWidths=[current_W])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg),('PADDING',(0,0),(-1,-1),3),('ALIGN',(0,0),(-1,-1),'CENTER')]))
    return t

def build_lkpd_solo():
    LM = 1.5*cm; RM = 1.5*cm; TM = 2*cm; BM = 2*cm
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM)
    W = A4[0] - LM - RM # Usable width (float)
    story = []
    
    # ═══════════════════════════════════
    # COVER LKPD
    # ═══════════════════════════════════
    story.append(p('<b>LEMBAR KERJA PESERTA DIDIK (LKPD)</b>', 'title'))
    story.append(p('<b>BESARAN DAN SATUAN</b>', 'title', fontSize=22))
    story.append(p('Fisika Kelas X — SMAN 1 SINGKEP SELATAN', 'subtitle'))
    story.append(Spacer(1, 1*cm))
    story.append(identitas_siswa(W))
    story.append(Spacer(1, 1*cm))
    
    # Petunjuk
    story.append(p('<b>PETUNJUK PENGISIAN</b>', 'h2'))
    story.append(ListFlowable([
        ListItem(p('• Kerjakan setiap bagian LKPD secara berurutan.', 'body')),
        ListItem(p('• Baca instruksi dan pertanyaan dengan saksama.', 'body')),
        ListItem(p('• Gunakan pemahamanmu tentang materi untuk menjawab setiap pertanyaan.', 'body')),
        ListItem(p('• Tuliskan jawabanmu pada tempat yang telah disediakan. Untuk analisis atau pembuktian, tunjukkan langkah-langkahnya.', 'body')),
    ]))
    story.append(Spacer(1, 0.3*cm))
    
    story.append(p('<b>Tujuan LKPD ini:</b> Membimbingmu mencapai Capaian Pembelajaran (CP) Besaran dan Satuan secara bertahap, mulai dari pemahaman dasar hingga kemampuan analisis dan aplikasi di dunia nyata. Kamu akan melewati berbagai "tantangan" sesuai level Taksonomi SOLO.', 'catatan', backColor=GREEN_LIGHT))
    story.append(PageBreak())

    # ═══════════════════════════════════
    # LKPD 1 — BESARAN POKOK & TURUNAN (TP1)
    # ═══════════════════════════════════
    story.append(label('LKPD 1: BESARAN POKOK & TURUNAN', TEAL, W))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('<b>TP1:</b> Peserta didik dapat mengidentifikasi besaran pokok dan turunan, simbol, dimensi, serta satuan SI.', 'bold_body'))
    story.append(Spacer(1, 0.2*cm))
    
    story.append(p('<b>KKTP 1.1:</b> Menyebutkan 7 besaran pokok beserta satuan SI dan simbolnya.', 'instruksi'))
    story.append(p('<b>KKTP 1.2:</b> Mengklasifikasikan minimal 5 contoh besaran turunan beserta satuan SI dan dimensinya.', 'instruksi'))
    story.append(Spacer(1, 0.3*cm))

    # SOLO Level: Unistruktural
    story.append(level_box('Level SOLO: Unistruktural (Mulai Berkembang)', GREEN_LIGHT, W))
    story.append(p('Pada level ini, kamu diharapkan dapat mengidentifikasi satu aspek atau informasi sederhana.', 'body'))
    story.append(Spacer(1,0.1*cm))

    story.append(soal_box_simple(1, 'Sebutkan 3 besaran pokok yang kamu ketahui beserta satuan SI-nya!', W))
    story.append(ruang_jawaban(2, W))
    story.append(soal_box_simple(2, 'Apakah massa termasuk besaran pokok atau turunan? Berikan alasannya!', W))
    story.append(ruang_jawaban(2, W))
    story.append(soal_box_simple(3, 'Tuliskan dimensi untuk besaran Waktu!', W))
    story.append(ruang_jawaban(1, W))
    story.append(Spacer(1,0.3*cm))

    # SOLO Level: Multistruktural
    story.append(level_box('Level SOLO: Multistruktural (Layak)', LIGHT, W))
    story.append(p('Pada level ini, kamu diharapkan dapat mengidentifikasi beberapa aspek atau informasi terpisah.', 'body'))
    story.append(Spacer(1,0.1*cm))

    story.append(soal_box_simple(4, 'Lengkapi tabel berikut mengenai 7 besaran pokok!', W))
    t_s4 = [
        [p('<b>Besaran Pokok</b>','tabel_h'), p('<b>Simbol</b>','tabel_h'), p('<b>Satuan SI</b>','tabel_h'), p('<b>Dimensi</b>','tabel_h')],
        [p('Panjang','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('','tabel_b_c')],
        [p('Massa','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('','tabel_b_c')],
        [p('Waktu','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('','tabel_b_c')],
        [p('Suhu Termodinamika','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('','tabel_b_c')],
        [p('Kuat Arus Listrik','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('','tabel_b_c')],
        [p('Jumlah Zat','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('','tabel_b_c')],
        [p('Intensitas Cahaya','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('','tabel_b_c')],
    ]
    t_s4_t = Table(t_s4, colWidths=[W*0.28, W*0.12, W*0.25, W*0.15])
    t_s4_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),4),
        ('BOTTOMPADDING',(0,0),(-1,-1),8), ('TOPPADDING',(0,0),(-1,-1),8),
    ]))
    story.append(t_s4_t)
    story.append(Spacer(1,0.3*cm))

    story.append(soal_box_simple(5, 'Klasifikasikan 5 besaran turunan berikut ke dalam tabel! (Kecepatan, Volume, Gaya, Tekanan, Usaha)', W))
    t_s5 = [
        [p('<b>Besaran Turunan</b>','tabel_h'), p('<b>Satuan SI</b>','tabel_h'), p('<b>Dimensi</b>','tabel_h')],
        [p('','tabel_b'), p('','tabel_b'), p('','tabel_b')],
        [p('','tabel_b'), p('','tabel_b'), p('','tabel_b')],
        [p('','tabel_b'), p('','tabel_b'), p('','tabel_b')],
        [p('','tabel_b'), p('','tabel_b'), p('','tabel_b')],
        [p('','tabel_b'), p('','tabel_b'), p('','tabel_b')],
    ]
    t_s5_t = Table(t_s5, colWidths=[W*0.35, W*0.3, W*0.25])
    t_s5_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),4),
        ('BOTTOMPADDING',(0,0),(-1,-1),12), ('TOPPADDING',(0,0),(-1,-1),12),
    ]))
    story.append(t_s5_t)
    story.append(Spacer(1,0.3*cm))

    # SOLO Level: Relasional
    story.append(level_box('Level SOLO: Relasional (Cakap)', YELLOW_LIGHT, W))
    story.append(p('Pada level ini, kamu diharapkan dapat menghubungkan beberapa konsep dan menunjukkan pemahaman hubungan sebab-akibat.', 'body'))
    story.append(Spacer(1,0.1*cm))

    story.append(soal_box_simple(6, 'Gaya adalah besaran turunan yang didefinisikan sebagai hasil kali massa dengan percepatan.', W))
    story.append(p('a.  Tentukan satuan SI dari Gaya dengan menurunkan dari satuan besaran pokok!', 'soal'))
    story.append(ruang_jawaban(2, W))
    story.append(p('b.  Tentukan dimensi dari Gaya dengan menurunkan dari dimensi besaran pokok!', 'soal'))
    story.append(ruang_jawaban(2, W))
    story.append(Spacer(1,0.3*cm))

    story.append(soal_box_simple(7, 'Usaha (W) didefinisikan sebagai hasil kali Gaya (F) dan Perpindahan (s).', W))
    story.append(p('a.  Tentukan satuan SI dari Usaha (Joule) dengan menurunkan dari satuan besaran pokok!', 'soal'))
    story.append(ruang_jawaban(2, W))
    story.append(p('b.  Tentukan dimensi dari Usaha!', 'soal'))
    story.append(ruang_jawaban(2, W))
    story.append(PageBreak())

    # SOLO Level: Extended Abstract
    story.append(level_box('Level SOLO: Extended Abstract (Mahir)', PURPLE_LIGHT, W))
    story.append(p('Pada level ini, kamu diharapkan dapat menerapkan konsep pada situasi baru, mengevaluasi, atau menganalisis secara kompleks.', 'body'))
    story.append(Spacer(1,0.1*cm))

    story.append(soal_box_simple(8, 'Suatu besaran fisika X memiliki dimensi [M][L]²[T]⁻³. Berdasarkan dimensi ini, tentukan:', W))
    story.append(p('a.  Satuan SI dari besaran X!', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(p('b.  Berikan satu contoh besaran fisika yang memiliki dimensi tersebut!', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(p('c.  Jelaskan bagaimana besaran tersebut diturunkan dari besaran pokok!', 'soal'))
    story.append(ruang_jawaban(3, W))
    story.append(Spacer(1,0.3*cm))

    story.append(soal_box_simple(9, 'Mengapa penting bagi seluruh ilmuwan di dunia menggunakan Sistem Internasional (SI) sebagai standar satuan? Apa konsekuensi (dampak) jika setiap negara atau ilmuwan menggunakan sistem satuannya sendiri? Berikan contoh!', W))
    story.append(ruang_jawaban(5, W))
    story.append(PageBreak())

    # ═══════════════════════════════════
    # LKPD 2 — ANGKA PENTING, NOTASI, PREFIKS, DIMENSI (TP2)
    # ═══════════════════════════════════
    story.append(label('LKPD Pertemuan 2: ANGKA PENTING, NOTASI ILMIAH, PREFIKS & DIMENSI', MID, W))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('<b>TP2:</b> Peserta didik dapat menjelaskan hubungan dimensi, aturan angka penting, notasi ilmiah, dan prefiks SI.', 'bold_body'))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('<b>KKTP 2.1:</b> Menjelaskan aturan angka penting dan menerapkannya pada operasi hitung.', 'instruksi'))
    story.append(p('<b>KKTP 2.2:</b> Menjelaskan konsep notasi ilmiah dan menggunakannya untuk mengubah bilangan.', 'instruksi'))
    story.append(p('<b>KKTP 2.3:</b> Menjelaskan fungsi prefiks SI dan melakukan konversi satuan antar prefiks.', 'instruksi'))
    story.append(p('<b>KKTP 2.4:</b> Menjelaskan prinsip homogenitas dimensi dalam suatu persamaan fisika.', 'instruksi'))
    story.append(Spacer(1, 0.3*cm))

    # SOLO Level: Unistruktural
    story.append(level_box('Level SOLO: Unistruktural (Mulai Berkembang)', GREEN_LIGHT, W))
    story.append(p('Pada level ini, kamu diharapkan dapat mengidentifikasi satu aturan atau fakta sederhana.', 'body'))
    story.append(Spacer(1,0.1*cm))

    story.append(soal_box_simple(1, 'Berapa jumlah angka penting (AP) pada bilangan 0,0050?', W))
    story.append(ruang_jawaban(1, W))
    story.append(soal_box_simple(2, 'Tuliskan bilangan 150.000.000 km dalam notasi ilmiah!', W))
    story.append(ruang_jawaban(1, W))
    story.append(soal_box_simple(3, 'Ubah 5 km menjadi meter!', W))
    story.append(ruang_jawaban(1, W))
    story.append(soal_box_simple(4, 'Apa satuan dasar (tanpa prefiks) untuk massa?', W))
    story.append(ruang_jawaban(1, W))
    story.append(Spacer(1,0.3*cm))

    # SOLO Level: Multistruktural
    story.append(level_box('Level SOLO: Multistruktural (Layak)', LIGHT, W))
    story.append(p('Pada level ini, kamu diharapkan dapat menerapkan beberapa aturan atau fakta terpisah.', 'body'))
    story.append(Spacer(1,0.1*cm))

    story.append(soal_box_simple(5, 'Hitunglah hasil operasi berikut dengan aturan angka penting! Tunjukkan langkah kerjamu!', W))
    story.append(p('a. 12,3 cm + 5,25 cm =', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(p('b. 4,56 m × 1,4 m =', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(Spacer(1,0.2*cm))

    story.append(soal_box_simple(6, 'Ubah bilangan berikut!', W))
    story.append(p('a. 3,4 × 10⁻⁷ m menjadi notasi biasa!', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(p('b. 6,02 × 10²³ mol⁻¹ menjadi notasi biasa!', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(Spacer(1,0.2*cm))

    story.append(soal_box_simple(7, 'Lakukan konversi satuan berikut! Tunjukkan langkah kerjamu!', W))
    story.append(p('a. 250 GW = ... MW', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(p('b. 3,6 km/jam = ... m/s', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(PageBreak())

    # SOLO Level: Relasional
    story.append(level_box('Level SOLO: Relasional (Cakap)', YELLOW_LIGHT, W))
    story.append(p('Pada level ini, kamu diharapkan dapat menghubungkan beberapa konsep (AP, Notasi, Konversi, Dimensi) dan menunjukkan pemahaman hubungan sebab-akibat.', 'body'))
    story.append(Spacer(1,0.1*cm))

    story.append(soal_box_simple(8, 'Sebuah pelat logam memiliki panjang (12,5 ± 0,1) cm dan lebar (4,0 ± 0,1) cm.', W))
    story.append(p('a.  Hitung luas pelat logam dengan aturan angka penting yang benar!', 'soal'))
    story.append(ruang_jawaban(2, W))
    story.append(p('b.  Tuliskan hasil pengukuran luas tersebut dalam notasi ilmiah!', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(Spacer(1,0.3*cm))

    story.append(soal_box_simple(9, 'Buktikan bahwa rumus Energi Kinetik ($E_k = \\frac{1}{2}mv^2$) konsisten secara dimensi!', W))
    story.append(ruang_jawaban(3, W))
    story.append(soal_box_simple(10, 'Suatu besaran fisika X memiliki dimensi [M][L]⁻¹[T]⁻². Tentukan:', W))
    story.append(p('a.  Satuan SI dari besaran X!', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(p('b.  Berikan contoh besaran fisika yang memiliki dimensi tersebut!', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(PageBreak())

    # SOLO Level: Extended Abstract
    story.append(level_box('Level SOLO: Extended Abstract (Mahir)', PURPLE_LIGHT, W))
    story.append(p('Pada level ini, kamu diharapkan dapat menerapkan konsep pada situasi baru, mengevaluasi, merancang, atau menganalisis secara kompleks.', 'body'))
    story.append(Spacer(1,0.1*cm))

    story.append(soal_box_simple(11, 'Massa elektron adalah 9,11 × 10⁻³¹ kg dan massa proton adalah 1,6726 × 10⁻²⁷ kg.', W))
    story.append(p('a.  Tentukan selisih massa keduanya dalam kg dengan aturan angka penting yang benar dan nyatakan dalam notasi ilmiah!', 'soal'))
    story.append(ruang_jawaban(3, W))
    story.append(p('b.  Jelaskan mengapa dalam fisika partikel, penggunaan notasi ilmiah dan angka penting sangat krusial!', 'soal'))
    story.append(ruang_jawaban(3, W))
    story.append(Spacer(1,0.3*cm))

    story.append(soal_box_simple(12, 'Rancang sebuah permasalahan kontekstual di kehidupan sehari-hari (misal: terkait pengukuran jarak antarbintang, atau ukuran virus) yang memerlukan penerapan sekaligus:', W))
    story.append(ListFlowable([
        ListItem(p('• Notasi ilmiah', 'body')),
        ListItem(p('• Aturan angka penting', 'body')),
        ListItem(p('• Konversi satuan', 'body')),
    ]))
    story.append(p('Jelaskan mengapa ketiga konsep itu penting dalam permasalahan yang kamu buat!', 'soal'))
    story.append(ruang_jawaban(6, W))
    story.append(PageBreak())

    # ═══════════════════════════════════
    # LKPD 3 — PENGUKURAN & ANALISIS DATA (TP3)
    # ═══════════════════════════════════
    story.append(label('LKPD Pertemuan 3: PENGUKURAN, PENGOLAHAN DATA & ANALISIS DIMENSI', DARK, W))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('<b>TP3:</b> Peserta didik dapat merancang & melakukan pengukuran sederhana, mengolah data, dan menganalisis konsistensi dimensi.', 'bold_body'))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('<b>KKTP 3.1:</b> Merancang dan melakukan percobaan pengukuran, termasuk menentukan ketidakpastian pengukuran.', 'instruksi'))
    story.append(p('<b>KKTP 3.2:</b> Mengolah data hasil pengukuran (rata-rata, ketidakpastian relatif).', 'instruksi'))
    story.append(p('<b>KKTP 3.3:</b> Menggunakan analisis dimensi untuk memverifikasi rumus dan menyelesaikan soal aplikasi.', 'instruksi'))
    story.append(Spacer(1, 0.3*cm))

    # SOLO Level: Unistruktural
    story.append(level_box('Level SOLO: Unistruktural (Mulai Berkembang)', GREEN_LIGHT, W))
    story.append(p('Pada level ini, kamu diharapkan dapat mengidentifikasi alat ukur atau fakta dasar tentang pengukuran.', 'body'))
    story.append(Spacer(1,0.1*cm))

    story.append(soal_box_simple(1, 'Sebutkan alat ukur yang tepat untuk mengukur:', W))
    story.append(p('a. Panjang meja:', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(p('b. Diameter luar kelereng:', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(p('c. Tebal kertas:', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(Spacer(1,0.3*cm))

    story.append(soal_box_simple(2, 'Berapakah ketidakpastian mutlak pengukuran jika menggunakan penggaris dengan skala terkecil 1 mm?', W))
    story.append(ruang_jawaban(1, W))
    story.append(Spacer(1,0.3*cm))

    # SOLO Level: Multistruktural
    story.append(level_box('Level SOLO: Multistruktural (Layak)', LIGHT, W))
    story.append(p('Pada level ini, kamu diharapkan dapat menjelaskan prosedur pengukuran atau mengolah data sederhana.', 'body'))
    story.append(Spacer(1,0.1*cm))

    story.append(soal_box_simple(3, 'Jelaskan langkah-langkah singkat (minimal 3 langkah) menggunakan jangka sorong untuk mengukur diameter koin!', W))
    story.append(ruang_jawaban(3, W))
    story.append(Spacer(1,0.3*cm))

    story.append(soal_box_simple(4, 'Sebuah benda diukur 3 kali panjangnya: 12,3 cm; 12,5 cm; 12,4 cm.', W))
    story.append(p('a.  Hitung rata-rata panjang benda tersebut!', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(p('b.  Apa tujuan dari mengulang pengukuran beberapa kali?', 'soal'))
    story.append(ruang_jawaban(2, W))
    story.append(Spacer(1,0.3*cm))

    story.append(soal_box_simple(5, 'Mengapa setiap hasil pengukuran harus selalu mencantumkan satuan?', W))
    story.append(ruang_jawaban(2, W))
    story.append(PageBreak())

    # SOLO Level: Relasional
    story.append(level_box('Level SOLO: Relasional (Cakap)', YELLOW_LIGHT, W))
    story.append(p('Pada level ini, kamu diharapkan dapat mengolah data pengukuran secara lengkap, dan menganalisis konsistensi dimensi rumus.', 'body'))
    story.append(Spacer(1,0.1*cm))

    story.append(soal_box_simple(6, 'Data pengukuran massa suatu benda adalah 20,4 g; 20,2 g; 20,5 g.', W))
    story.append(p('a.  Hitung rata-rata massa (x̄)!', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(p('b.  Tentukan ketidakpastian mutlak (Δx)!', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(p('c.  Tentukan ketidakpastian relatif dalam persentase!', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(p('d.  Tuliskan hasil pengukuran massa tersebut dengan benar!', 'soal'))
    story.append(ruang_jawaban(1, W))
    story.append(Spacer(1,0.3*cm))

    story.append(soal_box_simple(7, 'Rumus periode bandul: $T = 2\\pi \\sqrt{\\frac{L}{g}}$. Dengan $T$ = periode (s), $L$ = panjang tali (m), $g$ = percepatan gravitasi (m/s²).', W))
    story.append(p('Buktikan bahwa rumus ini konsisten secara dimensi! Tuliskan langkah pembuktiannya!', 'soal'))
    story.append(ruang_jawaban(5, W))
    story.append(Spacer(1,0.3*cm))

    # SOLO Level: Extended Abstract
    story.append(level_box('Level SOLO: Extended Abstract (Mahir)', PURPLE_LIGHT, W))
    story.append(p('Pada level ini, kamu diharapkan dapat merancang eksperimen, mengevaluasi hasil, atau menganalisis secara kritis konsep pengukuran.', 'body'))
    story.append(Spacer(1,0.1*cm))

    story.append(soal_box_simple(8, 'Seorang siswa melakukan percobaan untuk menentukan konstanta pegas $k$. Rumus yang digunakan adalah $T = 2\\pi \\sqrt{\\frac{m}{k}}$, di mana $T$ adalah periode dan $m$ adalah massa.', W))
    story.append(p('Siswa tersebut mendapatkan hasil pengukuran $T = (1,25 \\pm 0,05)$ s dan $m = (0,500 \\pm 0,001)$ kg.', 'soal'))
    story.append(p('a.  Tentukan nilai konstanta $k$ beserta ketidakpastiannya! Tuliskan hasil akhir dengan angka penting yang benar!', 'soal'))
    story.append(ruang_jawaban(5, W))
    story.append(p('b.  Identifikasi dan jelaskan minimal 2 sumber ketidakpastian yang mungkin terjadi dalam percobaan ini, serta cara menguranginya!', 'soal'))
    story.append(ruang_jawaban(4, W))
    story.append(Spacer(1,0.3*cm))

    story.append(soal_box_simple(9, 'Rancang sebuah protokol eksperimen sederhana untuk mengukur percepatan gravitasi bumi ($g$) menggunakan bandul sederhana. Dalam rancanganmu, jelaskan:', W))
    story.append(ListFlowable([
        ListItem(p('a.  Alat dan bahan yang dibutuhkan.', 'body')),
        ListItem(p('b.  Prosedur langkah demi langkah (termasuk cara mengambil data).', 'body')),
        ListItem(p('c.  Bagaimana cara mengolah data untuk mendapatkan nilai $g$ dan ketidakpastiannya.', 'body')),
        ListItem(p('d.  Sumber-sumber kesalahan yang mungkin terjadi dan bagaimana meminimalkannya.', 'body')),
    ]))
    story.append(ruang_jawaban(10, W))
    story.append(PageBreak())

    # ═══════════════════════════════════
    # REFLEKSI DIRI
    # ═══════════════════════════════════
    story.append(p('<b>REFLEKSI DIRI</b>', 'h1'))
    story.append(p('Setelah menyelesaikan semua LKPD ini, jawablah pertanyaan-pertanyaan refleksi berikut:', 'body'))
    story.append(Spacer(1, 0.3*cm))

    t_refl = [
        [p('<b>No.</b>','tabel_h'), p('<b>Pertanyaan Refleksi</b>','tabel_h'), p('<b>Jawabanmu</b>','tabel_h')],
        [p('1','tabel_b_c'), p('Konsep apa yang paling menantang bagimu dari keseluruhan materi Besaran dan Satuan ini? Mengapa?','tabel_b'), p('','tabel_b')],
        [p('2','tabel_b_c'), p('Sebutkan minimal 3 hal baru yang kamu pelajari dari LKPD ini yang sebelumnya belum kamu ketahui atau pahami dengan baik!','tabel_b'), p('','tabel_b')],
        [p('3','tabel_b_c'), p('Bagaimana materi Besaran dan Satuan ini dapat kamu aplikasikan dalam kehidupan sehari-hari atau di mata pelajaran lain? Berikan contoh konkret!','tabel_b'), p('','tabel_b')],
        [p('4','tabel_b_c'), p('Jika kamu menjadi guru, bagaimana kamu akan menjelaskan konsep "Analisis Dimensi" agar mudah dipahami siswa?','tabel_b'), p('','tabel_b')],
        [p('5','tabel_b_c'), p('Satu pertanyaan yang masih ada di benak saya setelah mengerjakan LKPD ini adalah...','tabel_b'), p('','tabel_b')],
    ]
    t_refl_t = Table(t_refl, colWidths=[W*0.05, W*0.45, W*0.5])
    t_refl_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'TOP'), ('PADDING',(0,0),(-1,-1),5),
        ('BOTTOMPADDING',(0,0),(-1,-1),20), ('TOPPADDING',(0,0),(-1,-1),10),
        ('MINROWHEIGHT',(1,1),(-1,-1),40),
    ]))
    story.append(t_refl_t)
    story.append(Spacer(1,0.5*cm))
    story.append(p('<i>Terima kasih telah berpartisipasi aktif dalam pembelajaran ini! Keep exploring, keep questioning!</i>', 'body', alignment=1, fontName='Helvetica-Bold', textColor=TEAL))

    doc.build(story, onFirstPage=footer, onLaterPages=footer)

build_lkpd_solo()
