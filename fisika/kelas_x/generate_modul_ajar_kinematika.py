#!/usr/bin/env python3
"""
Modul Ajar Fisika Kelas X Semester 2
Topik: Kinematika Gerak Lurus
Kurikulum Merdeka
"""

from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
)
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.lib import colors

# =====================
# Metadata
# =====================
SEKOLAH = "SMA Negeri 1 Selayar"
GURU_MAPEL = "Indah Resty Norwita, S.Pd"
NIP_GURU = "199301132019032003"
KEPSEK = "Joshua Ginting, S.Pd"
NIP_KEPSEK = "197004071993011002"
TAHUN_PELAJARAN = "2024/2025"

OUTPUT_PATH = Path('/home/ubuntu/materi_fisika/kelas_x/Modul_Ajar_Kinematika_Kelas_X_Semester_2.pdf')
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# =====================
# Colors
# =====================
DARK = HexColor('#12324A')
MID = HexColor('#2D5B7A')
BLUE = HexColor('#4C86B8')
LIGHT = HexColor('#EAF3F8')
LIGHTER = HexColor('#F7FBFE')
YELLOW = HexColor('#FFF4CC')
GREEN = HexColor('#E4F5E9')
ORANGE = HexColor('#FDE9D9')
TEXT = HexColor('#243238')
GRAY = HexColor('#666666')

# =====================
# Page layout
# =====================
PAGE_W, PAGE_H = A4
LM = 1.9 * cm
RM = 1.9 * cm
TM = 2.0 * cm
BM = 1.8 * cm

# =====================
# Styles
# =====================

def make_styles():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle(
            'title', parent=ss['Title'], fontName='Helvetica-Bold', fontSize=22,
            leading=26, alignment=TA_CENTER, textColor=DARK, spaceAfter=8
        ),
        'subtitle': ParagraphStyle(
            'subtitle', parent=ss['Normal'], fontName='Helvetica-Bold', fontSize=12,
            leading=15, alignment=TA_CENTER, textColor=MID, spaceAfter=6
        ),
        'h1': ParagraphStyle(
            'h1', parent=ss['Heading1'], fontName='Helvetica-Bold', fontSize=13,
            leading=16, alignment=TA_LEFT, textColor=white, backColor=DARK,
            spaceBefore=10, spaceAfter=6, borderPadding=(5, 7, 5, 7)
        ),
        'h2': ParagraphStyle(
            'h2', parent=ss['Heading2'], fontName='Helvetica-Bold', fontSize=11.5,
            leading=14, alignment=TA_LEFT, textColor=MID, spaceBefore=7, spaceAfter=4
        ),
        'body': ParagraphStyle(
            'body', parent=ss['Normal'], fontName='Helvetica', fontSize=9.8,
            leading=14, alignment=TA_JUSTIFY, textColor=TEXT, spaceAfter=4
        ),
        'bullet': ParagraphStyle(
            'bullet', parent=ss['Normal'], fontName='Helvetica', fontSize=9.6,
            leading=13.5, leftIndent=14, firstLineIndent=-10, bulletIndent=8,
            alignment=TA_JUSTIFY, textColor=TEXT, spaceAfter=3
        ),
        'small': ParagraphStyle(
            'small', parent=ss['Normal'], fontName='Helvetica', fontSize=8.8,
            leading=11.5, textColor=GRAY, alignment=TA_JUSTIFY, spaceAfter=2
        ),
        'center': ParagraphStyle(
            'center', parent=ss['Normal'], fontName='Helvetica', fontSize=9.5,
            leading=12.5, textColor=TEXT, alignment=TA_CENTER, spaceAfter=3
        ),
        'table_head': ParagraphStyle(
            'table_head', parent=ss['Normal'], fontName='Helvetica-Bold', fontSize=9,
            leading=11, textColor=white, alignment=TA_CENTER
        ),
        'table_cell': ParagraphStyle(
            'table_cell', parent=ss['Normal'], fontName='Helvetica', fontSize=8.8,
            leading=11.5, textColor=TEXT, alignment=TA_JUSTIFY
        ),
        'table_cell_c': ParagraphStyle(
            'table_cell_c', parent=ss['Normal'], fontName='Helvetica', fontSize=8.8,
            leading=11.5, textColor=TEXT, alignment=TA_CENTER
        ),
    }

S = make_styles()

# =====================
# Helpers
# =====================

def page_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(MID)
    canvas.setLineWidth(0.6)
    canvas.line(LM, BM + 0.9*cm, PAGE_W - RM, BM + 0.9*cm)
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(GRAY)
    canvas.drawString(LM, BM + 0.35*cm, f'{SEKOLAH} — Modul Ajar Kinematika')
    canvas.drawRightString(PAGE_W - RM, BM + 0.35*cm, f'Halaman {doc.page}')
    canvas.restoreState()


def section(title):
    return Paragraph(title, S['h1'])


def subsection(title):
    return Paragraph(title, S['h2'])


def p(text, style='body'):
    return Paragraph(text, S[style])


def bullet(text):
    return Paragraph(f'• {text}', S['bullet'])


def info_box(title, lines, fill=YELLOW, border=HexColor('#D5B64B')):
    elems = [Paragraph(f'<b>{title}</b>', S['body'])]
    elems += [Paragraph(x, S['small']) for x in lines]
    t = Table([[elems]], colWidths=[PAGE_W - LM - RM - 0.5*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), fill),
        ('BOX', (0,0), (-1,-1), 0.8, border),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    return t


def table(data, widths, header_bg=MID, alt1=LIGHTER, alt2=LIGHT):
    t = Table(data, colWidths=widths, repeatRows=1)
    style = [
        ('BACKGROUND', (0,0), (-1,0), header_bg),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 9),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.45, HexColor('#A8C0D0')),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]
    for r in range(1, len(data)):
        style.append(('BACKGROUND', (0,r), (-1,r), alt1 if r % 2 else alt2))
    t.setStyle(TableStyle(style))
    return t


def two_col_table(items, left_w=5.2*cm, right_w=None):
    if right_w is None:
        right_w = PAGE_W - LM - RM - left_w
    data = [[Paragraph(f'<b>{k}</b>', S['table_cell']), Paragraph(v, S['table_cell'])] for k, v in items]
    return table([[Paragraph('<b>Komponen</b>', S['table_head']), Paragraph('<b>Isi</b>', S['table_head'])]] + data, [left_w, right_w])

# =====================
# Content builders
# =====================

def cover(story):
    story.append(Spacer(1, 2.8*cm))
    story.append(p('MODUL AJAR FISIKA', 'title'))
    story.append(p('KINEMATIKA GERAK LURUS', 'subtitle'))
    story.append(p('KELAS X SEMESTER 2', 'subtitle'))
    story.append(Spacer(1, 1.0*cm))

    cover_tbl = Table([
        [Paragraph('<b>IDENTITAS PENYUSUN</b>', S['table_head'])],
        [Paragraph(f'<b>Nama Guru Mapel</b><br/>{GURU_MAPEL}', S['body'])],
        [Paragraph(f'<b>NIP</b><br/>{NIP_GURU}', S['body'])],
        [Paragraph(f'<b>Nama Kepala Sekolah</b><br/>{KEPSEK}', S['body'])],
        [Paragraph(f'<b>NIP</b><br/>{NIP_KEPSEK}', S['body'])],
        [Paragraph(f'<b>Sekolah</b><br/>{SEKOLAH}', S['body'])],
        [Paragraph(f'<b>Tahun Pelajaran</b><br/>{TAHUN_PELAJARAN}', S['body'])],
    ], colWidths=[PAGE_W - LM - RM])
    cover_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DARK),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('BOX', (0,0), (-1,-1), 1, HexColor('#9BBFD4')),
        ('GRID', (0,0), (-1,-1), 0.5, HexColor('#B7CBD8')),
        ('BACKGROUND', (0,1), (-1,-1), LIGHTER),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(cover_tbl)
    story.append(Spacer(1, 1.0*cm))

    sign_tbl = Table([
        [Paragraph('<b>Disusun oleh</b>', S['center']), Paragraph('<b>Diperiksa oleh</b>', S['center'])],
        [Paragraph('__________________________', S['center']), Paragraph('__________________________', S['center'])],
        [Paragraph(f'{GURU_MAPEL}', S['center']), Paragraph(f'{KEPSEK}', S['center'])],
        [Paragraph(f'NIP. {NIP_GURU}', S['center']), Paragraph(f'NIP. {NIP_KEPSEK}', S['center'])],
    ], colWidths=[(PAGE_W - LM - RM)/2.0, (PAGE_W - LM - RM)/2.0])
    sign_tbl.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 0.7, HexColor('#9BBFD4')),
        ('GRID', (0,0), (-1,-1), 0.4, HexColor('#D5E2EA')),
        ('BACKGROUND', (0,0), (-1,0), LIGHT),
        ('BACKGROUND', (0,2), (-1,2), LIGHTER),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(sign_tbl)
    story.append(PageBreak())


def informasi_umum(story):
    story.append(section('INFORMASI UMUM'))
    story.append(subsection('A. Identitas Modul'))
    data = [
        ('Nama Sekolah', SEKOLAH),
        ('Mata Pelajaran', 'Fisika'),
        ('Kelas/Semester', 'X / 2'),
        ('Topik', 'Kinematika Gerak Lurus'),
        ('Alokasi Waktu', '6 JP (3 pertemuan)'),
        ('Fase', 'E'),
        ('Tahun Pelajaran', TAHUN_PELAJARAN),
    ]
    story.append(two_col_table(data))
    story.append(Spacer(1, 0.2*cm))

    story.append(subsection('B. Karakteristik Peserta Didik'))
    story.append(p('Peserta didik reguler/tipikal. Modul dirancang untuk membantu siswa memahami konsep gerak secara bertahap melalui aktivitas observasi, diskusi, dan pemecahan masalah kontekstual.'))

    story.append(subsection('C. Profil Lulusan'))
    profil_lulusan = [
        'Beriman, bertakwa kepada Tuhan Yang Maha Esa, dan berakhlak mulia.',
        'Bernalar kritis dalam menganalisis fenomena fisika.',
        'Kreatif dalam memecahkan masalah dan menyajikan hasil kerja.',
        'Mandiri dalam belajar dan menyelesaikan tugas.',
        'Berkolaborasi dengan baik dalam diskusi dan praktikum.',
    ]
    for item in profil_lulusan:
        story.append(bullet(item))

    story.append(subsection('D. Sarana, Prasarana, dan Sumber Belajar'))
    items = [
        ('Sarana', 'Laptop, LCD proyektor, papan tulis, spidol.'),
        ('Prasarana', 'Ruang kelas, halaman sekolah, laboratorium, koneksi internet.'),
        ('Sumber Belajar', 'Buku paket Fisika Kelas X, simulasi PhET, video pembelajaran, LKPD.'),
    ]
    story.append(two_col_table(items, left_w=4.6*cm))

    story.append(subsection('E. Pendekatan Pembelajaran'))
    story.append(p('Pembelajaran dirancang dengan prinsip:'))
    story.append(bullet('<b>Mindfulness</b> — siswa fokus, tenang, dan sadar pada proses belajar.'))
    story.append(bullet('<b>Joyful</b> — suasana belajar menyenangkan, interaktif, dan tidak menegangkan.'))
    story.append(bullet('<b>Meaningful</b> — konsep dikaitkan dengan fenomena nyata di sekitar siswa.'))

    story.append(subsection('F. Model dan Metode'))
    story.append(p('Model pembelajaran: <b>Discovery Learning</b>. Metode: diskusi, tanya jawab, demonstrasi, praktikum sederhana, dan penugasan.'))
    story.append(PageBreak())


def cp_tp_atp_solo(story):
    story.append(section('CP, TP, DAN ATP BERBASIS TAKSONOMI SOLO'))
    story.append(subsection('A. Capaian Pembelajaran (CP)'))
    story.append(p('Peserta didik mampu mengamati, menyelidiki, dan menjelaskan fenomena gerak lurus dalam kehidupan sehari-hari. Peserta didik juga mampu menganalisis hubungan antara jarak, perpindahan, kelajuan, kecepatan, percepatan, serta menerapkan konsep GLB, GLBB, gerak jatuh bebas, dan gerak vertikal untuk menyelesaikan masalah secara kuantitatif.'))

    story.append(subsection('B. Tujuan Pembelajaran (TP)'))
    tp = [
        'Mengidentifikasi ciri-ciri gerak, jarak, perpindahan, kelajuan, kecepatan, dan percepatan.',
        'Membedakan besaran skalar dan vektor pada konteks gerak lurus.',
        'Menentukan besaran fisis dan menyelesaikan soal GLB, GLBB, gerak jatuh bebas, dan gerak vertikal.',
        'Menganalisis grafik gerak lurus dan menarik kesimpulan secara logis.',
        'Menerapkan konsep kinematika pada peristiwa nyata di sekitar siswa.',
    ]
    for item in tp:
        story.append(bullet(item))

    story.append(subsection('C. Alur Tujuan Pembelajaran (ATP) berdasarkan SOLO'))
    atp_rows = [
        ['Tahap SOLO', 'Fokus Kompetensi', 'Indikator Keberhasilan'],
        ['Unistruktural', 'Mulai Berkembang', 'Mengenali satu konsep dasar, misalnya jarak atau kecepatan.'],
        ['Multistruktural', 'Layak', 'Menjelaskan beberapa konsep dasar secara terpisah.'],
        ['Relasional', 'Cakap', 'Menghubungkan beberapa konsep dan memilih rumus yang tepat.'],
        ['Extended Abstract', 'Mahir', 'Menerapkan konsep pada konteks baru dan menyusun solusi alternatif.'],
    ]
    story.append(table(atp_rows, [4*cm, 4.1*cm, PAGE_W - LM - RM - 8.1*cm]))
    story.append(Spacer(1, 0.2*cm))
    story.append(info_box('Pemaknaan SOLO dalam modul ini', [
        'Mulai Berkembang: siswa baru mengenali satu ide inti.',
        'Layak: siswa memahami beberapa fakta atau konsep secara terpisah.',
        'Cakap: siswa mulai menghubungkan konsep dan menjelaskan hubungan.',
        'Mahir: siswa mampu transfer ke konteks baru dan memberi solusi lebih dari satu cara.',
    ], fill=YELLOW, border=HexColor('#D9B84C')))
    story.append(PageBreak())


def tujuan_dan_materi(story):
    story.append(section('MATERI PEMBELAJARAN'))

    # Each major point on separate page
    # 1
    story.append(subsection('1. Pengertian Gerak, Jarak, dan Perpindahan'))
    story.append(p('<b>Gerak</b> adalah perubahan posisi suatu benda terhadap titik acuan dalam selang waktu tertentu.'))
    story.append(p('<b>Jarak</b> adalah panjang lintasan total yang ditempuh benda tanpa memperhatikan arah.'))
    story.append(p('<b>Perpindahan</b> adalah perubahan posisi dari titik awal ke titik akhir dengan memperhatikan arah.'))
    story.append(info_box('Inti Konsep', [
        'Jarak = skalar, selalu bernilai positif.',
        'Perpindahan = vektor, bisa positif, negatif, atau nol.',
        'Gerak bersifat relatif terhadap titik acuan.',
    ], fill=GREEN, border=HexColor('#77B36A')))
    story.append(PageBreak())

    # 2
    story.append(subsection('2. Kelajuan dan Kecepatan'))
    story.append(p('<b>Kelajuan</b> adalah jarak tiap satuan waktu.'))
    story.append(p('<b>Kecepatan</b> adalah perpindahan tiap satuan waktu.'))
    story.append(p('Rumus:'))
    story.append(p('<b>Kelajuan rata-rata</b> = jarak / waktu'))
    story.append(p('<b>Kecepatan rata-rata</b> = perpindahan / waktu'))
    story.append(info_box('Contoh cepat', [
        'Jika siswa berjalan 10 m ke depan lalu 10 m kembali, jarak = 20 m, tetapi perpindahan = 0 m.',
    ], fill=LIGHT, border=HexColor('#9BBFD4')))
    story.append(PageBreak())

    # 3
    story.append(subsection('3. Percepatan'))
    story.append(p('<b>Percepatan</b> adalah perubahan kecepatan tiap satuan waktu.'))
    story.append(p('Rumus: <b>a = Δv / Δt = (v<sub>t</sub> - v<sub>0</sub>) / t</b>'))
    story.append(info_box('Catatan penting', [
        'Percepatan bertanda positif jika kecepatan bertambah.',
        'Percepatan bertanda negatif jika kecepatan berkurang (perlambatan).',
    ], fill=YELLOW, border=HexColor('#D5B64B')))
    story.append(PageBreak())

    # 4
    story.append(subsection('4. Gerak Lurus Beraturan (GLB)'))
    story.append(p('GLB adalah gerak lurus dengan kecepatan konstan dan percepatan nol.'))
    story.append(p('<b>Rumus GLB:</b> s = v × t'))
    story.append(info_box('Grafik GLB', [
        'Grafik s-t berupa garis lurus miring.',
        'Grafik v-t berupa garis lurus horizontal.',
    ], fill=LIGHTER, border=HexColor('#9BBFD4')))
    story.append(PageBreak())

    # 5
    story.append(subsection('5. Gerak Lurus Berubah Beraturan (GLBB)'))
    story.append(p('GLBB adalah gerak lurus dengan percepatan konstan.'))
    story.append(p('<b>Rumus-rumus GLBB:</b>'))
    story.append(p('v<sub>t</sub> = v<sub>0</sub> + a × t'))
    story.append(p('s = v<sub>0</sub> × t + 1/2 × a × t<super>2</super>'))
    story.append(p('v<sub>t</sub><super>2</super> = v<sub>0</sub><super>2</super> + 2 × a × s'))
    story.append(info_box('Hubungan rumus', [
        'Gunakan persamaan pertama jika diketahui v0, a, dan t.',
        'Gunakan persamaan kedua untuk mencari perpindahan/jarak pada GLBB.',
        'Gunakan persamaan ketiga jika tidak diketahui waktu.',
    ], fill=GREEN, border=HexColor('#77B36A')))
    story.append(PageBreak())

    # 6
    story.append(subsection('6. Gerak Jatuh Bebas dan Gerak Vertikal'))
    story.append(p('Gerak jatuh bebas adalah gerak benda yang dijatuhkan tanpa kecepatan awal dan tanpa hambatan udara.'))
    story.append(p('Gerak vertikal adalah gerak benda yang dilempar ke atas atau ke bawah secara vertikal.'))
    story.append(p('<b>Rumus jatuh bebas:</b> v = g × t; h = 1/2 × g × t<super>2</super>; v<super>2</super> = 2 × g × h'))
    story.append(p('<b>Rumus gerak vertikal:</b> gunakan rumus GLBB dengan a = ±g sesuai arah gerak.'))
    story.append(info_box('Ingat!', [
        'Jika ke atas, percepatan gravitasi bernilai negatif.',
        'Jika ke bawah, percepatan gravitasi bernilai positif.',
    ], fill=ORANGE, border=HexColor('#D58B5A')))
    story.append(PageBreak())


def kegiatan_pembelajaran(story):
    story.append(section('KEGIATAN PEMBELAJARAN'))

    # Pertemuan 1
    story.append(subsection('Pertemuan 1 — Gerak, Jarak, Perpindahan, Kelajuan, Kecepatan, Percepatan'))
    story.append(Paragraph('<b>Kegiatan Guru</b>', S['h2']))
    guru = [
        'Membuka pembelajaran dengan salam, doa, dan pemeriksaan kesiapan belajar.',
        'Mengajukan pertanyaan pemantik untuk membangun mindfulness siswa.',
        'Menjelaskan tujuan pembelajaran dan mengaitkannya dengan kehidupan nyata.',
        'Mengarahkan diskusi dan memberi umpan balik saat siswa bekerja kelompok.',
    ]
    for item in guru:
        story.append(bullet(item))
    story.append(Paragraph('<b>Kegiatan Siswa</b>', S['h2']))
    siswa = [
        'Menjawab pertanyaan pemantik secara lisan.',
        'Mengamati video/ilustrasi gerak lurus.',
        'Mencatat perbedaan jarak dan perpindahan pada LKPD.',
        'Berdiskusi dan menyajikan hasil temuan kelompok.',
    ]
    for item in siswa:
        story.append(bullet(item))
    story.append(PageBreak())

    # Pertemuan 2
    story.append(subsection('Pertemuan 2 — GLB dan GLBB'))
    story.append(Paragraph('<b>Kegiatan Guru</b>', S['h2']))
    guru = [
        'Menampilkan simulasi atau demonstrasi gerak lurus beraturan dan berubah beraturan.',
        'Memfasilitasi penurunan rumus bersama siswa.',
        'Membimbing siswa menganalisis grafik s-t, v-t, dan a-t.',
        'Memberikan latihan bertahap dari soal sederhana ke soal kontekstual.',
    ]
    for item in guru:
        story.append(bullet(item))
    story.append(Paragraph('<b>Kegiatan Siswa</b>', S['h2']))
    siswa = [
        'Mengamati simulasi dengan fokus dan penuh perhatian.',
        'Menuliskan hasil pengamatan pada LKPD.',
        'Menentukan rumus yang tepat untuk menyelesaikan soal GLB dan GLBB.',
        'Membandingkan jawaban dalam kelompok kecil.',
    ]
    for item in siswa:
        story.append(bullet(item))
    story.append(PageBreak())

    # Pertemuan 3
    story.append(subsection('Pertemuan 3 — Gerak Jatuh Bebas dan Gerak Vertikal'))
    story.append(Paragraph('<b>Kegiatan Guru</b>', S['h2']))
    guru = [
        'Mendemonstrasikan percobaan sederhana jatuh bebas.',
        'Menjelaskan penggunaan percepatan gravitasi g dalam rumus.',
        'Mengarahkan siswa pada analisis data praktikum.',
        'Menutup pembelajaran dengan refleksi dan umpan balik.',
    ]
    for item in guru:
        story.append(bullet(item))
    story.append(Paragraph('<b>Kegiatan Siswa</b>', S['h2']))
    siswa = [
        'Melakukan pengamatan/percobaan sederhana.',
        'Mencatat data dan mengolahnya pada LKPD yang menarik.',
        'Menyimpulkan hubungan antara waktu, ketinggian, dan kecepatan.',
        'Menuliskan refleksi belajar dan tindak lanjut pribadi.',
    ]
    for item in siswa:
        story.append(bullet(item))
    story.append(PageBreak())


def asesmen_refleksi(story):
    story.append(section('ASESMEN, REFLEKSI, DAN TINDAK LANJUT'))
    story.append(subsection('A. Asesmen Diagnostik'))
    story.append(p('Dilakukan sebelum pembelajaran untuk mengetahui pengetahuan awal siswa tentang gerak.'))
    story.append(subsection('B. Asesmen Formatif'))
    form = [
        'Observasi saat diskusi dan praktikum.',
        'Kuis singkat di akhir setiap pertemuan.',
        'Penilaian LKPD dan hasil presentasi kelompok.',
        'Refleksi diri siswa.',
    ]
    for item in form:
        story.append(bullet(item))
    story.append(subsection('C. Asesmen Sumatif'))
    story.append(p('Tes tertulis akhir bab berupa pilihan ganda dan uraian yang memuat konsep gerak, grafik, GLB, GLBB, gerak jatuh bebas, dan gerak vertikal.'))
    story.append(subsection('D. Refleksi Guru'))
    refs = [
        'Apakah siswa sudah mencapai level SOLO yang ditargetkan?',
        'Bagian mana yang masih perlu penguatan?',
        'Strategi apa yang paling efektif untuk pertemuan berikutnya?',
    ]
    for item in refs:
        story.append(bullet(item))
    story.append(subsection('E. Refleksi Siswa'))
    refs2 = [
        'Apa konsep yang paling mudah dipahami?',
        'Apa konsep yang masih sulit?',
        'Bagaimana cara kamu meningkatkan pemahaman?',
    ]
    for item in refs2:
        story.append(bullet(item))
    story.append(PageBreak())


def lkpd_lampiran(story):
    story.append(section('LAMPIRAN: LKPD YANG MENARIK UNTUK PESERTA DIDIK'))
    story.append(subsection('A. Desain LKPD'))
    story.append(p('LKPD dibuat dengan tampilan kontekstual, warna lembut, ruang jawaban yang cukup, dan aktivitas yang dekat dengan kehidupan siswa.'))
    story.append(subsection('B. Contoh Struktur LKPD'))
    lkpd = [
        'Identitas peserta didik (nama, kelas, kelompok, tanggal).',
        'Tujuan kegiatan yang ditulis dengan bahasa sederhana.',
        'Pertanyaan pemantik bergambar atau berbasis fenomena nyata.',
        'Tabel pengamatan dan ruang untuk menulis hasil.',
        'Refleksi pribadi dan tantangan mini.',
    ]
    for item in lkpd:
        story.append(bullet(item))
    story.append(info_box('Agar lebih menarik', [
        'Gunakan ikon/piktogram sederhana.',
        'Sisipkan kotak warna untuk "Tips", "Ayo Coba", dan "Ingat".',
        'Tambahkan ruang jawaban yang cukup luas.',
        'Beri aktivitas yang bervariasi: mencocokkan, mengurutkan, menganalisis, dan menyimpulkan.',
    ], fill=GREEN, border=HexColor('#77B36A')))
    story.append(subsection('C. Bahan Bacaan Singkat untuk Siswa'))
    story.append(p('Gerak di sekitar kita dapat diamati setiap hari: kendaraan di jalan, bola yang dilempar, dan benda yang jatuh. Dengan memahami kinematika, siswa belajar membaca perubahan posisi secara ilmiah.'))
    story.append(subsection('D. Tugas Mini/Mindful Challenge'))
    story.append(p('Amati satu benda bergerak di sekitar rumah/sekolah. Catat jaraknya, waktu, lalu simpulkan apakah geraknya cenderung GLB atau GLBB.'))
    story.append(PageBreak())


def daftar_pustaka(story):
    story.append(section('DAFTAR PUSTAKA'))
    refs = [
        'Kemendikbudristek. (2022). Buku Panduan Guru Fisika SMA Kelas X.',
        'Kanginan, M. (2016). Fisika untuk SMA/MA Kelas X. Erlangga.',
        'Giancoli, D. C. (2014). Physics: Principles with Applications. Pearson.',
        'Serway, R. A., & Jewett, J. W. (2018). Physics for Scientists and Engineers. Cengage.',
    ]
    for r in refs:
        story.append(bullet(r))
    story.append(Spacer(1, 0.5*cm))
    story.append(info_box('Catatan final', [
        'Dokumen ini disusun dalam format A4.',
        'Informasi umum disajikan ringkas dalam 1 halaman.',
        'Setiap poin besar dipisahkan agar mudah dibaca dan dicetak.',
    ], fill=LIGHT, border=HexColor('#9BBFD4')))


# =====================
# Build PDF
# =====================

def build_pdf():
    doc = SimpleDocTemplate(
        str(OUTPUT_PATH),
        pagesize=A4,
        leftMargin=LM,
        rightMargin=RM,
        topMargin=TM,
        bottomMargin=BM,
    )
    story = []
    cover(story)
    informasi_umum(story)
    cp_tp_atp_solo(story)
    tujuan_dan_materi(story)
    kegiatan_pembelajaran(story)
    asesmen_refleksi(story)
    lkpd_lampiran(story)
    daftar_pustaka(story)
    doc.build(story, onFirstPage=page_footer, onLaterPages=page_footer)


if __name__ == '__main__':
    build_pdf()
    print(f'PDF generated: {OUTPUT_PATH}')
