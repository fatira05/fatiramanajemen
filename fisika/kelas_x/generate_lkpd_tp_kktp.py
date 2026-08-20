#!/usr/bin/env python3
"""
LKPD Besaran dan Satuan — Berbasis TP & KKTP
Disusun untuk SMAN 1 SINGKEP SELATAN
Guru: Sofian Charistia, S.Pd
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import cm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
    TableStyle, PageBreak, ListFlowable, ListItem, KeepTogether)
from pathlib import Path

DARK = HexColor('#12324A'); MID = HexColor('#2D5B7A'); TEAL = HexColor('#4C86B8')
LIGHT = HexColor('#EAF3F8'); WHITE = white; GRAY = HexColor('#666666')
GREEN = HexColor('#E4F5E9'); YELLOW_BG = HexColor('#FFF9E6'); PURPLE_BG = HexColor('#F3E5F5')
LIME = HexColor('#F0F9E8'); PINK_BG = HexColor('#FDEDEC'); SKY_BG = HexColor('#EAF6FF')
OUT = Path('/home/ubuntu/materi_fisika/kelas_x/LKPD_Besaran_Satuan_CP2025.pdf')

W = 460  # usable width pt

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
        'instruksi': ParagraphStyle('ins', ss['Normal'], fontName='Helvetica-Oblique', fontSize=9, leading=12, textColor=HexColor('#1A5276'), leftIndent=0.3*cm, rightIndent=0.3*cm, backColor=SKY_BG, borderPadding=(4,6,4,6), spaceBefore=0.2*cm, spaceAfter=0.2*cm),
        'soal': ParagraphStyle('soal', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=HexColor('#243238'), leftIndent=0.4*cm, spaceAfter=0.15*cm),
        'label_box': ParagraphStyle('lb', ss['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=white, alignment=1),
        'tabel_h': ParagraphStyle('th', ss['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=white, alignment=1),
        'tabel_b': ParagraphStyle('tb', ss['Normal'], fontName='Helvetica', fontSize=8.5, leading=11, textColor=HexColor('#243238'), alignment=0),
        'tabel_b_c': ParagraphStyle('tbc', ss['Normal'], fontName='Helvetica', fontSize=8.5, leading=11, textColor=HexColor('#243238'), alignment=1),
        'footer': ParagraphStyle('ft', ss['Normal'], fontName='Helvetica-Oblique', fontSize=7.5, leading=10, textColor=GRAY),
        'siswa_info': ParagraphStyle('si', ss['Normal'], fontName='Helvetica', fontSize=9, leading=12, textColor=HexColor('#243238')),
        'catatan': ParagraphStyle('cat', ss['Normal'], fontName='Helvetica', fontSize=9, leading=12, textColor=HexColor('#243238'), backColor=YELLOW_BG, borderPadding=(3,5,3,5), spaceBefore=0.15*cm, spaceAfter=0.15*cm),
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
    canvas.drawString(doc.leftMargin, doc.bottomMargin+0.15*cm, 'SMAN 1 SINGKEP SELATAN — LKPD Besaran & Satuan')
    canvas.drawRightString(doc.width+doc.leftMargin, doc.bottomMargin+0.15*cm, f'Halaman {doc.page}')
    canvas.restoreState()

# ── helper: kotak label warna ──
def label(text, bg=DARK):
    t = Table([[p(text, 'label_box')]], colWidths=[W])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg),('PADDING',(0,0),(-1,-1),3),('ALIGN',(0,0),(-1,-1),'CENTER')]))
    return t

# ── helper: baris identitas siswa ──
def identitas_siswa():
    data = [
        [p('<b>Nama</b> : _________________________', 'siswa_info'),
         p('<b>Kelas</b> : ________', 'siswa_info'),
         p('<b>Tanggal</b> : _______________', 'siswa_info')],
    ]
    t = Table(data, colWidths=[W*0.45, W*0.2, W*0.35])
    t.setStyle(TableStyle([
        ('GRID',(0,0),(-1,-1),0.4,MID), ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('PADDING',(0,0),(-1,-1),5), ('BACKGROUND',(0,0),(-1,-1),LIGHT),
    ]))
    return t

# ── helper: kotak soal dengan nomor ──
def soal_box(nomor, teks_soal, lebar_kolom=W):
    rows = [[p(f'<b>{nomor}.</b> {teks_soal}', 'soal')]]
    t = Table(rows, colWidths=[lebar_kolom])
    t.setStyle(TableStyle([
        ('VALIGN',(0,0),(-1,-1),'TOP'), ('PADDING',(0,0),(-1,-1),4),
        ('BOX',(0,0),(-1,-1),0.25,MID),
        ('TOPPADDING',(0,0),(-1,-1),3), ('BOTTOMPADDING',(0,0),(-1,-1),3),
    ]))
    return t

# ── helper: baris isian kosong ──
def isian(teks, jumlah_baris=1):
    data = []
    for _ in range(jumlah_baris):
        data.append([p(teks, 'soal'), p('_________________________________________'*1, 'soal')])
    t = Table(data, colWidths=[W*0.45, W*0.55])
    t.setStyle(TableStyle([
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),3),
        ('GRID',(0,0),(-1,-1),0.15,GRAY),
    ]))
    return t

# ── helper: tabel isian kosong ──
def tabel_isian(headers, rows_count, col_widths=None):
    if col_widths is None:
        n = len(headers)
        col_widths = [W/n]*n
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

# ── helper: ruang jawaban ──
def ruang_jawaban(judul="Ruang Jawaban", tinggi=3):
    rows = [[p(f'<b>{judul}</b>', 'tabel_b')]]
    for _ in range(tinggi):
        rows.append([p('_______________________________________________________________', 'soal')])
    t = Table(rows, colWidths=[W])
    t.setStyle(TableStyle([
        ('BOX',(0,0),(-1,-1),0.4,MID),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('PADDING',(0,0),(-1,-1),4),
        ('BACKGROUND',(0,0),(0,0),LIGHT),
    ]))
    return t

def build_lkpd():
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=1.5*cm, rightMargin=1.5*cm, topMargin=2*cm, bottomMargin=2*cm)
    story = []

    # ═══════════════════════════════════
    # COVER LKPD
    # ═══════════════════════════════════
    story.append(p('<b>LEMBAR KERJA PESERTA DIDIK (LKPD)</b>', 'title'))
    story.append(p('<b>BESARAN DAN SATUAN</b>', 'title', fontSize=22))
    story.append(p('Fisika Kelas X — SMAN 1 SINGKEP SELATAN', 'subtitle'))
    story.append(Spacer(1, 1*cm))
    story.append(identitas_siswa())
    story.append(Spacer(1, 1*cm))
    
    # Petunjuk
    story.append(p('<b>PETUNJUK PENGISIAN</b>', 'h2'))
    story.append(ListFlowable([
        p('• Kerjakan secara berurutan: LKPD 1 → LKPD 2 → LKPD 3.', 'body'),
        p('• Bacakan setiap instruksi dengan saksama sebelum mengerjakan.', 'body'),
        p('• Gunakan pensil untuk bagian yang mungkin perlu dikoreksi.', 'body'),
        p('• Perlihatkan cara kerja (pembuktian) pada setiap soal analisis.', 'body'),
    ]))
    story.append(Spacer(1, 0.3*cm))
    
    # Rincian LKPD
    rincian = [
        [p('<b>LKPD</b>','tabel_h'), p('<b>Topik</b>','tabel_h'), p('<b>TP / KKTP</b>','tabel_h'), p('<b>Alokasi</b>','tabel_h')],
        [p('1','tabel_b_c'), p('Besaran Pokok & Turunan','tabel_b'), p('TP1 / KKTP 1.1 — 1.2','tabel_b'), p('30 menit','tabel_b_c')],
        [p('2','tabel_b_c'), p('Angka Penting, Notasi Ilmiah, Dimensi','tabel_b'), p('TP2 / KKTP 2.1 — 2.4','tabel_b'), p('45 menit','tabel_b_c')],
        [p('3','tabel_b_c'), p('Pengukuran & Analisis Data','tabel_b'), p('TP3 / KKTP 3.1 — 3.3','tabel_b'), p('45 menit','tabel_b')],
    ]
    t_rincian = Table(rincian, colWidths=[W*0.1, W*0.35, W*0.3, W*0.15])
    t_rincian.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),5),
        ('BOTTOMPADDING',(0,0),(-1,-1),5), ('TOPPADDING',(0,0),(-1,-1),5),
    ]))
    story.append(t_rincian)
    story.append(PageBreak())

    # ═══════════════════════════════════
    # LKPD 1 — BESARAN POKOK & TURUNAN (TP1)
    # ═══════════════════════════════════
    story.append(label('LKPD 1: BESARAN POKOK & TURUNAN', TEAL))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('<b>TP1:</b> Peserta didik dapat mengidentifikasi besaran pokok dan turunan, simbol, dimensi, serta satuan SI.', 'body', fontName='Helvetica-Bold'))
    story.append(Spacer(1, 0.2*cm))

    # ── Eksplorasi Awal ──
    story.append(p('<b>A. EKSPLORASI AWAL</b>', 'h2'))
    story.append(p('<b>KKTP 1.1 — Menyebutkan 7 besaran pokok beserta satuan SI dan simbolnya.</b>', 'instruksi'))
    story.append(Spacer(1,0.1*cm))

    story.append(p('<b>Soal 1.</b>  Lengkapi tabel berikut mengenai besaran pokok dalam Sistem Internasional (SI)!', 'soal'))
    story.append(Spacer(1,0.1*cm))
    
    t_s1 = [
        [p('<b>Besaran Pokok</b>','tabel_h'), p('<b>Simbol</b>','tabel_h'), p('<b>Satuan SI</b>','tabel_h'), p('<b>Dimensi</b>','tabel_h')],
        [p('Panjang','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('','tabel_b_c')],
        [p('','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('[M]','tabel_b_c')],
        [p('Waktu','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('','tabel_b_c')],
        [p('','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('[I]','tabel_b_c')],
        [p('','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('','tabel_b_c')],
        [p('Intensitas Cahaya','tabel_b'), p('','tabel_b_c'), p('kandela','tabel_b'), p('','tabel_b_c')],
        [p('','tabel_b'), p('','tabel_b_c'), p('','tabel_b'), p('[J]','tabel_b_c')],
    ]
    t_s1_t = Table(t_s1, colWidths=[W*0.28, W*0.12, W*0.25, W*0.15])
    t_s1_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),4),
        ('BOTTOMPADDING',(0,0),(-1,-1),8), ('TOPPADDING',(0,0),(-1,-1),8),
    ]))
    story.append(t_s1_t)
    story.append(Spacer(1,0.3*cm))

    story.append(p('<b>Soal 2.</b>  Isilah pernyataan berikut dengan tepat:', 'soal'))
    story.append(isian('a. Yang dimaksud besaran pokok adalah', 1))
    story.append(isian('b. Yang dimaksud besaran turunan adalah', 1))
    story.append(isian('c. Berat BUKAN besaran pokok karena', 1))
    story.append(Spacer(1,0.3*cm))

    story.append(p('<b>Soal 3.</b>  Sebutkan 5 contoh besaran di sekitarmu dan tentukan apakah termasuk besaran pokok atau turunan! Isilah tabel berikut!', 'soal'))
    story.append(Spacer(1,0.1*cm))
    t_s3 = [
        [p('<b>No</b>','tabel_h'), p('<b>Benda / Kondisi</b>','tabel_h'), p('<b>Besaran</b>','tabel_h'), p('<b>Jenis</b>','tabel_h'), p('<b>Satuan</b>','tabel_h')],
        [p('1','tabel_b_c'), p('','tabel_b'), p('','tabel_b'), p('','tabel_b'), p('','tabel_b')],
        [p('2','tabel_b_c'), p('','tabel_b'), p('','tabel_b'), p('','tabel_b'), p('','tabel_b')],
        [p('3','tabel_b_c'), p('','tabel_b'), p('','tabel_b'), p('','tabel_b'), p('','tabel_b')],
        [p('4','tabel_b_c'), p('','tabel_b'), p('','tabel_b'), p('','tabel_b'), p('','tabel_b')],
        [p('5','tabel_b_c'), p('','tabel_b'), p('','tabel_b'), p('','tabel_b'), p('','tabel_b')],
    ]
    t_s3_t = Table(t_s3, colWidths=[W*0.06, W*0.22, W*0.22, W*0.18, W*0.18])
    t_s3_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),4),
        ('BOTTOMPADDING',(0,0),(-1,-1),12), ('TOPPADDING',(0,0),(-1,-1),12),
    ]))
    story.append(t_s3_t)
    story.append(Spacer(1,0.3*cm))

    # ── Pengembangan ──
    story.append(p('<b>B. PENGEMBANGAN</b>', 'h2'))
    story.append(p('<b>KKTP 1.2 — Mengklasifikasikan minimal 5 contoh besaran turunan beserta satuan SI dan dimensinya.</b>', 'instruksi'))
    story.append(Spacer(1,0.1*cm))

    story.append(p('<b>Soal 4.</b>  Lengkapi tabel berikut!', 'soal'))
    story.append(Spacer(1,0.1*cm))
    t_s4 = [
        [p('<b>Besaran Turunan</b>','tabel_h'), p('<b>Rumus</b>','tabel_h'), p('<b>Satuan SI</b>','tabel_h'), p('<b>Dimensi</b>','tabel_h')],
        [p('Kecepatan','tabel_b'), p('','tabel_b'), p('','tabel_b'), p('','tabel_b')],
        [p('Percepatan','tabel_b'), p('','tabel_b'), p('','tabel_b'), p('','tabel_b')],
        [p('Gaya','tabel_b'), p('','tabel_b'), p('','tabel_b'), p('[M][L][T]⁻²','tabel_b_c')],
        [p('','tabel_b'), p('Gaya × Perpindahan','tabel_b'), p('','tabel_b'), p('','tabel_b')],
        [p('Tekanan','tabel_b'), p('','tabel_b'), p('N/m²','tabel_b_c'), p('','tabel_b')],
    ]
    t_s4_t = Table(t_s4, colWidths=[W*0.2, W*0.25, W*0.25, W*0.25])
    t_s4_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),4),
        ('BOTTOMPADDING',(0,0),(-1,-1),10), ('TOPPADDING',(0,0),(-1,-1),10),
    ]))
    story.append(t_s4_t)
    story.append(Spacer(1,0.3*cm))

    story.append(p('<b>Soal 5.</b>  Jelaskan dengan kalimat sendiri mengapa "berat" termasuk besaran turunan, bukan besaran pokok!', 'soal'))
    story.append(ruang_jawaban("Jawaban:", 3))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>Soal 6.</b>  Tentukan besaran pokok penyusun "Tekanan". Tuliskan langkah penurunan dimensinya!', 'soal'))
    story.append(ruang_jawaban("Jawaban:", 4))
    story.append(PageBreak())

    # ═══════════════════════════════════
    # LKPD 2 — ANGKA PENTING, NOTASI, PREFIKS, DIMENSI (TP2)
    # ═══════════════════════════════════
    story.append(label('LKPD 2: ANGKA PENTING, NOTASI ILMIAH, PREFIKS & DIMENSI', MID))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('<b>TP2:</b> Peserta didik dapat menjelaskan hubungan dimensi, aturan angka penting, notasi ilmiah, dan prefiks SI.', 'body', fontName='Helvetica-Bold'))
    story.append(Spacer(1, 0.2*cm))

    # ── A. Angka Penting ──
    story.append(p('<b>A. ANGKA PENTING</b>', 'h2'))
    story.append(p('<b>KKTP 2.1 — Menjelaskan aturan angka penting dan menerapkannya pada operasi hitung.</b>', 'instruksi'))
    story.append(Spacer(1,0.1*cm))

    story.append(p('<b>Soal 1.</b>  Tentukan jumlah angka penting (AP) pada bilangan berikut!', 'soal'))
    t_s1a = [
        [p('<b>Bilangan</b>','tabel_h'), p('<b>Jumlah AP</b>','tabel_h'), p('<b>Alasan</b>','tabel_h')],
        [p('12,30','tabel_b'), p('','tabel_b_c'), p('','tabel_b')],
        [p('0,0050','tabel_b'), p('','tabel_b_c'), p('','tabel_b')],
        [p('1001','tabel_b'), p('','tabel_b_c'), p('','tabel_b')],
        [p('2,500','tabel_b'), p('','tabel_b_c'), p('','tabel_b')],
        [p('0,0025','tabel_b'), p('','tabel_b_c'), p('','tabel_b')],
    ]
    t_s1a_t = Table(t_s1a, colWidths=[W*0.2, W*0.15, W*0.55])
    t_s1a_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),4),
        ('BOTTOMPADDING',(0,0),(-1,-1),12), ('TOPPADDING',(0,0),(-1,-1),12),
    ]))
    story.append(t_s1a_t)
    story.append(Spacer(1,0.3*cm))

    story.append(p('<b>Soal 2.</b>  Hitung dengan memperhatikan aturan angka penting! Tuliskan cara kerjamu!', 'soal'))
    story.append(isian('a. 12,3 cm + 5,25 cm =', 1))
    story.append(isian('b. 4,56 m × 1,4 m =', 1))
    story.append(isian('c. 25,00 g ÷ 10,0 cm² =', 1))
    story.append(Spacer(1,0.3*cm))

    # ── B. Notasi Ilmiah ──
    story.append(p('<b>B. NOTASI ILMIAH</b>', 'h2'))
    story.append(p('<b>KKTP 2.2 — Menjelaskan konsep notasi ilmiah dan menggunakannya untuk mengubah bilangan.</b>', 'instruksi'))
    story.append(Spacer(1,0.1*cm))

    story.append(p('<b>Soal 3.</b>  Ubahlah bilangan berikut ke notasi ilmiah!', 'soal'))
    t_s3a = [
        [p('<b>Bilangan</b>','tabel_h'), p('<b>Notasi Ilmiah</b>','tabel_h')],
        [p('150.000.000 km','tabel_b'), p('','tabel_b_c')],
        [p('5.970.000.000.000.000.000.000.000 kg','tabel_b'), p('','tabel_b_c')],
        [p('0,0000000001 m','tabel_b'), p('','tabel_b_c')],
    ]
    t_s3a_t = Table(t_s3a, colWidths=[W*0.5, W*0.45])
    t_s3a_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),4),
        ('BOTTOMPADDING',(0,0),(-1,-1),10), ('TOPPADDING',(0,0),(-1,-1),10),
    ]))
    story.append(t_s3a_t)
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>Soal 4.</b>  Ubah ke notasi biasa!', 'soal'))
    story.append(isian('a. 3,4 × 10⁻⁷ m =', 1))
    story.append(isian('b. 6,02 × 10²³ mol⁻¹ =', 1))
    story.append(Spacer(1,0.3*cm))

    # ── C. Prefiks SI & Konversi ──
    story.append(p('<b>C. PREFIKS SI DAN KONVERSI SATUAN</b>', 'h2'))
    story.append(p('<b>KKTP 2.3 — Menjelaskan fungsi prefiks SI dan melakukan konversi satuan antar prefiks.</b>', 'instruksi'))
    story.append(Spacer(1,0.1*cm))

    story.append(p('<b>Soal 5.</b>  Isilah tabel berikut!', 'soal'))
    t_s5 = [
        [p('<b>Prefiks</b>','tabel_h'), p('<b>Simbol</b>','tabel_h'), p('<b>Faktor</b>','tabel_h')],
        [p('Mega','tabel_b'), p('','tabel_b_c'), p('','tabel_b_c')],
        [p('','tabel_b'), p('k','tabel_b_c'), p('','tabel_b_c')],
        [p('Centi','tabel_b'), p('','tabel_b_c'), p('','tabel_b_c')],
        [p('','tabel_b'), p('m','tabel_b_c'), p('','tabel_b_c')],
        [p('Mikro','tabel_b'), p('','tabel_b_c'), p('','tabel_b_c')],
        [p('','tabel_b'), p('n','tabel_b_c'), p('','tabel_b_c')],
    ]
    t_s5_t = Table(t_s5, colWidths=[W*0.25, W*0.15, W*0.25])
    t_s5_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),4),
        ('BOTTOMPADDING',(0,0),(-1,-1),10), ('TOPPADDING',(0,0),(-1,-1),10),
    ]))
    story.append(t_s5_t)
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>Soal 6.</b>  Lakukan konversi berikut! Tuliskan cara kerja lengkap!', 'soal'))
    story.append(isian('a. 2,5 mm = ... m', 1))
    story.append(isian('b. 3,6 km/jam = ... m/s', 1))
    story.append(isian('c. 250 GW = ... MW', 1))
    story.append(isian('d. 500 MW = ... GW', 1))
    story.append(PageBreak())

    # ── D. Homogenitas Dimensi ──
    story.append(p('<b>D. PRINSIP HOMOGENITAS DIMENSI</b>', 'h2'))
    story.append(p('<b>KKTP 2.4 — Menjelaskan prinsip homogenitas dimensi dalam suatu persamaan fisika.</b>', 'instruksi'))
    story.append(Spacer(1,0.1*cm))

    story.append(p('<b>Soal 7.</b>  Periksa konsistensi dimensi pada rumus-rumus berikut! Tuliskan cara pembuktiannya!', 'soal'))
    story.append(Spacer(1,0.1*cm))

    story.append(p('<b>a. F = m · a</b> (Gaya = Massa × Percepatan)', 'soal'))
    story.append(isian('Dimensi ruas kiri:', 1))
    story.append(isian('Dimensi ruas kanan:', 1))
    story.append(isian('Kesimpulan (konsisten / tidak):', 1))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>b. s = v₀ t + ½ a t²</b> (Persamaan Gerak Lurus Beraturan Berubah)', 'soal'))
    story.append(isian('Dimensi s:', 1))
    story.append(isian('Dimensi v₀ t:', 1))
    story.append(isian('Dimensi ½ a t²:', 1))
    story.append(isian('Kesimpulan (konsisten / tidak):', 1))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>c. E<sub>k</sub> = ½ m v²</b> (Energi Kinetik)', 'soal'))
    story.append(ruang_jawaban("Pembuktian:", 4))
    story.append(Spacer(1,0.2*cm))

    story.append(p('<b>Soal 8.</b>  Suatu besaran memiliki dimensi [M][L][T]⁻².  Tentukan: (a) satuan SI-nya; (b) berikan nama besaran fisika yang memiliki dimensi tersebut!', 'soal'))
    story.append(ruang_jawaban("Jawaban:", 3))
    story.append(PageBreak())

    # ═══════════════════════════════════
    # LKPD 3 — PENGUKURAN & ANALISIS DATA (TP3)
    # ═══════════════════════════════════
    story.append(label('LKPD 3: PENGUKURAN, PENGOLAHAN DATA & ANALISIS DIMENSI', DARK))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('<b>TP3:</b> Peserta didik dapat merancang & melakukan pengukuran sederhana, mengolah data, dan menganalisis konsistensi dimensi.', 'body', fontName='Helvetica-Bold'))
    story.append(Spacer(1, 0.2*cm))

    # ── A. Alat Ukur & Ketidakpastian ──
    story.append(p('<b>A. ALAT UKUR DAN KETIDAKPASTIAN</b>', 'h2'))
    story.append(p('<b>KKTP 3.1 — Merancang dan melakukan percobaan pengukuran, termasuk menentukan ketidakpastian pengukuran.</b>', 'instruksi'))
    story.append(Spacer(1,0.1*cm))

    story.append(p('<b>Soal 1.</b>  Isilah tabel berikut mengenai alat ukur yang tersedia di lab!', 'soal'))
    t_s1b = [
        [p('<b>Alat Ukur</b>','tabel_h'), p('<b>Digunakan untuk Mengukur</b>','tabel_h'), p('<b>Skala Terkecil</b>','tabel_h'), p('<b>Ketidakpastian Mutlak</b>','tabel_h')],
        [p('Penggaris','tabel_b'), p('','tabel_b'), p('1 mm','tabel_b_c'), p('','tabel_b_c')],
        [p('','tabel_b'), p('','tabel_b'), p('0,1 mm','tabel_b_c'), p('','tabel_b_c')],
        [p('','tabel_b'), p('','tabel_b'), p('0,01 mm','tabel_b_c'), p('','tabel_b_c')],
        [p('Stopwatch','tabel_b'), p('','tabel_b'), p('','tabel_b_c'), p('','tabel_b_c')],
    ]
    t_s1b_t = Table(t_s1b, colWidths=[W*0.2, W*0.3, W*0.2, W*0.25])
    t_s1b_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),4),
        ('BOTTOMPADDING',(0,0),(-1,-1),10), ('TOPPADDING',(0,0),(-1,-1),10),
    ]))
    story.append(t_s1b_t)
    story.append(Spacer(1,0.3*cm))

    story.append(p('<b>Soal 2.</b>  Jika skala terkecil mikrometer sekrup adalah 0,01 mm, berapa ketidakpastian mutlak pengukuran dengan mikrometer sekrup? Tuliskan alasannya!', 'soal'))
    story.append(ruang_jawaban("Jawaban:", 2))
    story.append(Spacer(1,0.3*cm))

    # ── B. Pengolahan Data ──
    story.append(p('<b>B. PENGOLAHAN DATA PENGUKURAN</b>', 'h2'))
    story.append(p('<b>KKTP 3.2 — Mengolah data hasil pengukuran (rata-rata, ketidakpastian relatif).</b>', 'instruksi'))
    story.append(Spacer(1,0.1*cm))

    story.append(p('<b>Soal 3.</b>  Suatu benda diukur 5 kali menggunakan penggaris. Hasil pengukuran: 12,3 cm; 12,5 cm; 12,4 cm; 12,3 cm; 12,5 cm.', 'soal'))
    story.append(Spacer(1,0.1*cm))
    story.append(isian('a. Rata-rata panjang (x̄) = ...', 1))
    story.append(isian('b. Ketidakpastian mutlak (Δx) = ...', 1))
    story.append(isian('c. Ketidakpastian relatif = ... %', 1))
    story.append(isian('d. Tuliskan hasil pengukuran dengan benar: x = ( ... ± ... ) cm', 1))
    story.append(Spacer(1,0.3*cm))

    story.append(p('<b>Soal 4.</b>  Data pengukuran massa: 20,4 gram; 20,2 gram; 20,5 gram; 20,3 gram.', 'soal'))
    story.append(Spacer(1,0.1*cm))
    story.append(isian('a. Rata-rata massa = ...', 1))
    story.append(isian('b. Ketidakpastian mutlak = ...', 1))
    story.append(isian('c. Ketidakpastian relatif = ... %', 1))
    story.append(isian('d. Hasil pengukuran: m = ( ... ± ... ) g', 1))
    story.append(Spacer(1,0.3*cm))

    story.append(p('<b>Soal 5.</b>  Mengapa penting untuk melakukan pengukuran lebih dari satu kali?', 'soal'))
    story.append(ruang_jawaban("Jawaban:", 3))
    story.append(PageBreak())

    # ── C. Analisis Dimensi dalam Pemecahan Masalah ──
    story.append(p('<b>C. ANALISIS DIMENSI DALAM PEMECAHAN MASALAH</b>', 'h2'))
    story.append(p('<b>KKTP 3.3 — Menggunakan analisis dimensi untuk memverifikasi rumus dan menyelesaikan soal aplikasi.</b>', 'instruksi'))
    story.append(Spacer(1,0.1*cm))

    story.append(p('<b>Soal 6.</b>  Rumus F = k · x, dengan F = gaya (N) dan x = panjang (m).', 'soal'))
    story.append(isian('a. Tuliskan dimensi F:', 1))
    story.append(isian('b. Tuliskan dimensi x:', 1))
    story.append(isian('c. Tentukan dimensi k:', 1))
    story.append(isian('d. Tentukan satuan SI dari k:', 1))
    story.append(isian('e. Berikan nama besaran yang mewakili k:', 1))
    story.append(Spacer(1,0.3*cm))

    story.append(p('<b>Soal 7.</b>  Rumus periode bandul: T = 2π √(L/g), dengan T = periode (s), L = panjang tali (m), g = percepatan gravitasi (m/s²).', 'soal'))
    story.append(p('Buktikan bahwa rumus ini konsisten secara dimensi! Tuliskan langkah pembuktiannya!', 'soal'))
    story.append(ruang_jawaban("Pembuktian:", 5))
    story.append(Spacer(1,0.3*cm))

    story.append(p('<b>Soal 8. (Tantangan / Extended Abstract)</b>  Rumus energi potensial pegas: E<sub>p</sub> = ½ k x², dengan E<sub>p</sub> = energi (J) dan x = perpindahan (m).', 'soal'))
    story.append(isian('a. Tuliskan dimensi E_p:', 1))
    story.append(isian('b. Tuliskan dimensi x²:', 1))
    story.append(isian('c. Tentukan dimensi k:', 1))
    story.append(isian('d. Jika k = 500 N/m, tentukan E_p jika x = 0,020 m. Gunakan AP yang benar!', 1))
    story.append(Spacer(1,0.3*cm))

    # ── D. Refleksi Diri ──
    story.append(p('<b>D. REFLEKSI DIRI</b>', 'h2'))
    story.append(p('Isilah refleksi berikut dengan jujur!', 'body'))
    story.append(Spacer(1,0.1*cm))

    t_refl = [
        [p('<b>Pertanyaan Refleksi</b>','tabel_h'), p('<b>Jawabanmu</b>','tabel_h')],
        [p('Konsep mana yang sudah benar-benar kamu pahami?','tabel_b'), p('','tabel_b')],
        [p('Bagian mana yang masih sulit dipahami?','tabel_b'), p('','tabel_b')],
        [p('Apa yang akan kamu lakukan untuk memahami bagian yang sulit?','tabel_b'), p('','tabel_b')],
        [p('Kapan sehari-hari kamu bisa mengaplikasikan besaran & satuan?','tabel_b'), p('','tabel_b')],
    ]
    t_refl_t = Table(t_refl, colWidths=[W*0.45, W*0.55])
    t_refl_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK), ('GRID',(0,0),(-1,-1),0.5,MID), ('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('PADDING',(0,0),(-1,-1),5),
        ('BOTTOMPADDING',(0,0),(-1,-1),20), ('TOPPADDING',(0,0),(-1,-1),10),
    ]))
    story.append(t_refl_t)

    doc.build(story, onFirstPage=footer, onLaterPages=footer)

build_lkpd()
