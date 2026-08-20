#!/usr/bin/env python3
"""
Generate comprehensive PDF: Materi Ajar Besaran dan Satuan Kelas X
Physics Grade 10 - Quantities and Units (Indonesian)
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, Frame, PageTemplate, BaseDocTemplate
)
from reportlab.platypus.doctemplate import PageTemplate, BaseDocTemplate
from reportlab.platypus.frames import Frame
from reportlab.lib import colors
import os

# ─── Colors ───
DARK_BLUE = HexColor('#1a3c6e')
MEDIUM_BLUE = HexColor('#2b5ea7')
LIGHT_BLUE = HexColor('#dce9f5')
VERY_LIGHT_BLUE = HexColor('#eef4fb')
LIGHT_YELLOW = HexColor('#fff9e6')
YELLOW_BORDER = HexColor('#e6d280')
ROW_ALT_1 = HexColor('#ffffff')
ROW_ALT_2 = HexColor('#e8f0fa')
DARK_GRAY = HexColor('#333333')
GREEN_TIP = HexColor('#e8f5e9')
GREEN_BORDER = HexColor('#4caf50')

OUTPUT_PATH = '/home/ubuntu/materi_fisika/kelas_x/Materi_Ajar_Besaran_dan_Satuan_Kelas_X.pdf'

# ─── Page dimensions ───
PAGE_W, PAGE_H = A4
MARGIN_LEFT = 2.0 * cm
MARGIN_RIGHT = 2.0 * cm
MARGIN_TOP = 2.5 * cm
MARGIN_BOTTOM = 2.5 * cm


def header_footer(canvas, doc):
    """Draw header line and footer on every page."""
    canvas.saveState()
    # Header line
    canvas.setStrokeColor(DARK_BLUE)
    canvas.setLineWidth(1.5)
    canvas.line(MARGIN_LEFT, PAGE_H - MARGIN_TOP + 8, PAGE_W - MARGIN_RIGHT, PAGE_H - MARGIN_TOP + 8)

    # Footer
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(DARK_GRAY)
    footer_y = MARGIN_BOTTOM - 20
    canvas.drawString(MARGIN_LEFT, footer_y, 'Physic Learn \u2014 SMAN 1 Singkep Selatan')
    canvas.drawRightString(PAGE_W - MARGIN_RIGHT, footer_y, f'Halaman {doc.page}')

    # Footer line
    canvas.setStrokeColor(DARK_BLUE)
    canvas.setLineWidth(0.75)
    canvas.line(MARGIN_LEFT, footer_y + 12, PAGE_W - MARGIN_RIGHT, footer_y + 12)
    canvas.restoreState()


def first_page_header(canvas, doc):
    """Draw the title header on the first page."""
    canvas.saveState()

    # Blue header rectangle
    rect_h = 3.2 * cm
    rect_y = PAGE_H - rect_h - 0.5 * cm
    canvas.setFillColor(DARK_BLUE)
    canvas.roundRect(MARGIN_LEFT, rect_y, PAGE_W - MARGIN_LEFT - MARGIN_RIGHT, rect_h, 8, fill=1, stroke=0)

    # Title text
    canvas.setFillColor(white)
    canvas.setFont('Helvetica-Bold', 22)
    canvas.drawCentredString(PAGE_W / 2, rect_y + rect_h - 1.1 * cm, 'MATERI AJAR FISIKA KELAS X')

    canvas.setFont('Helvetica', 15)
    canvas.drawCentredString(PAGE_W / 2, rect_y + rect_h - 2.0 * cm, 'Besaran dan Satuan')

    canvas.setFont('Helvetica-Oblique', 10)
    canvas.drawCentredString(PAGE_W / 2, rect_y + rect_h - 2.7 * cm, 'Physic Learn \u2014 SMAN 1 Singkep Selatan')

    # Footer same as other pages
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(DARK_GRAY)
    footer_y = MARGIN_BOTTOM - 20
    canvas.drawString(MARGIN_LEFT, footer_y, 'Physic Learn \u2014 SMAN 1 Singkep Selatan')
    canvas.drawRightString(PAGE_W - MARGIN_RIGHT, footer_y, f'Halaman {doc.page}')
    canvas.setStrokeColor(DARK_BLUE)
    canvas.setLineWidth(0.75)
    canvas.line(MARGIN_LEFT, footer_y + 12, PAGE_W - MARGIN_RIGHT, footer_y + 12)

    canvas.restoreState()


def build_styles():
    """Create all paragraph styles."""
    ss = getSampleStyleSheet()

    styles = {}

    styles['title'] = ParagraphStyle(
        'CustomTitle', parent=ss['Title'],
        fontSize=20, textColor=DARK_BLUE, alignment=TA_CENTER,
        spaceAfter=6, spaceBefore=6, fontName='Helvetica-Bold'
    )

    styles['section'] = ParagraphStyle(
        'SectionHead', parent=ss['Heading1'],
        fontSize=14, textColor=white, fontName='Helvetica-Bold',
        spaceBefore=14, spaceAfter=8, alignment=TA_LEFT,
        leftIndent=0, backColor=DARK_BLUE,
        borderPadding=(6, 10, 6, 10), borderRadius=4,
    )

    styles['subsection'] = ParagraphStyle(
        'SubSectionHead', parent=ss['Heading2'],
        fontSize=12, textColor=DARK_BLUE, fontName='Helvetica-Bold',
        spaceBefore=10, spaceAfter=6, leftIndent=0,
        borderColor=DARK_BLUE, borderWidth=0, borderPadding=0,
    )

    styles['body'] = ParagraphStyle(
        'BodyCustom', parent=ss['Normal'],
        fontSize=10, leading=15, textColor=DARK_GRAY,
        alignment=TA_JUSTIFY, spaceAfter=4, spaceBefore=2,
        fontName='Helvetica'
    )

    styles['body_indent'] = ParagraphStyle(
        'BodyIndent', parent=styles['body'],
        leftIndent=20, spaceAfter=3
    )

    styles['bullet'] = ParagraphStyle(
        'BulletCustom', parent=styles['body'],
        leftIndent=25, firstLineIndent=-12, spaceAfter=3,
        bulletIndent=12
    )

    styles['table_header'] = ParagraphStyle(
        'TableHeader', parent=ss['Normal'],
        fontSize=9, textColor=white, fontName='Helvetica-Bold',
        alignment=TA_CENTER, leading=12
    )

    styles['table_cell'] = ParagraphStyle(
        'TableCell', parent=ss['Normal'],
        fontSize=9, textColor=DARK_GRAY, fontName='Helvetica',
        alignment=TA_CENTER, leading=12
    )

    styles['table_cell_left'] = ParagraphStyle(
        'TableCellLeft', parent=styles['table_cell'],
        alignment=TA_LEFT
    )

    styles['tip_text'] = ParagraphStyle(
        'TipText', parent=styles['body'],
        fontSize=9.5, leading=14, leftIndent=5, rightIndent=5,
        textColor=HexColor('#5d4e00')
    )

    styles['tip_title'] = ParagraphStyle(
        'TipTitle', parent=styles['body'],
        fontSize=10, fontName='Helvetica-Bold',
        textColor=HexColor('#7a6400'), spaceAfter=3
    )

    styles['example_text'] = ParagraphStyle(
        'ExampleText', parent=styles['body'],
        fontSize=9.5, leading=14, leftIndent=5, rightIndent=5,
        textColor=HexColor('#1a5c1a')
    )

    styles['example_title'] = ParagraphStyle(
        'ExampleTitle', parent=styles['body'],
        fontSize=10, fontName='Helvetica-Bold',
        textColor=HexColor('#2e7d32'), spaceAfter=3
    )

    styles['center'] = ParagraphStyle(
        'CenterText', parent=styles['body'],
        alignment=TA_CENTER
    )

    styles['footer_text'] = ParagraphStyle(
        'FooterText', parent=ss['Normal'],
        fontSize=8, textColor=DARK_GRAY, alignment=TA_CENTER
    )

    styles['ref'] = ParagraphStyle(
        'RefText', parent=styles['body'],
        fontSize=9, leading=13, leftIndent=30, firstLineIndent=-30,
        spaceAfter=4
    )

    return styles


def make_section_header(text, styles):
    """Create a section header with blue background."""
    return Paragraph(text, styles['section'])


def make_tip_box(title, content_lines, styles):
    """Create a tip/info box with yellow background."""
    data = []
    elements = []
    elements.append(Paragraph(f'\u2728 {title}', styles['tip_title']))
    for line in content_lines:
        elements.append(Paragraph(line, styles['tip_text']))

    t = Table([[elements]], colWidths=[PAGE_W - MARGIN_LEFT - MARGIN_RIGHT - 20])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), LIGHT_YELLOW),
        ('BOX', (0, 0), (-1, -1), 1, YELLOW_BORDER),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    return t


def make_example_box(title, content_lines, styles):
    """Create an example box with green background."""
    elements = []
    elements.append(Paragraph(f'\u270d {title}', styles['example_title']))
    for line in content_lines:
        elements.append(Paragraph(line, styles['example_text']))

    t = Table([[elements]], colWidths=[PAGE_W - MARGIN_LEFT - MARGIN_RIGHT - 20])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), GREEN_TIP),
        ('BOX', (0, 0), (-1, -1), 1, GREEN_BORDER),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    return t


def make_table(headers, rows, col_widths=None):
    """Create a styled table with alternating row colors."""
    style_cmds = [
        ('BACKGROUND', (0, 0), (-1, 0), DARK_BLUE),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#b0b0b0')),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]

    for i in range(1, len(rows) + 1):
        bg = ROW_ALT_1 if i % 2 == 1 else ROW_ALT_2
        style_cmds.append(('BACKGROUND', (0, i), (-1, i), bg))

    all_data = [headers] + rows
    t = Table(all_data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle(style_cmds))
    return t


def build_content(styles):
    """Build all document content."""
    S = styles
    elements = []
    usable_w = PAGE_W - MARGIN_LEFT - MARGIN_RIGHT

    # ════════════════════════════════════════
    # SPACER after title header on first page
    # ════════════════════════════════════════
    elements.append(Spacer(1, 3.5 * cm))

    # Kompetensi Dasar box
    elements.append(Paragraph('Kompetensi Dasar', S['subsection']))
    elements.append(Paragraph(
        '<b>3.2</b> Menerapkan prinsip-prinsip pengukuran besaran fisis, ketepatan, ketelitian, '
        'dan angka penting, serta notasi ilmiah.', S['body']
    ))
    elements.append(Paragraph(
        '<b>4.2</b> Menyajikan hasil pengukuran besaran fisis berikut ketelitiannya dengan '
        'menggunakan peralatan dan teknik yang tepat serta mengikuti kaidah angka penting.', S['body']
    ))
    elements.append(Spacer(1, 6))

    # Tujuan Pembelajaran
    elements.append(Paragraph('Tujuan Pembelajaran', S['subsection']))
    tujuan = [
        'Menjelaskan pengertian besaran dan satuan.',
        'Membedakan besaran pokok dan besaran turunan.',
        'Menerapkan analisis dimensi untuk memeriksa kebenaran suatu persamaan.',
        'Menerapkan aturan angka penting dalam pengukuran dan perhitungan.',
        'Menggunakan notasi ilmiah untuk menyatakan hasil pengukuran.',
        'Melakukan konversi satuan dengan benar.',
    ]
    for i, t in enumerate(tujuan, 1):
        elements.append(Paragraph(f'{i}. {t}', S['body_indent']))
    elements.append(Spacer(1, 10))

    # ════════════════════════════════════════════════════════
    # SECTION A: Pengertian Besaran dan Satuan
    # ════════════════════════════════════════════════════════
    elements.append(make_section_header('A. Pengertian Besaran dan Satuan', S))
    elements.append(Spacer(1, 6))

    elements.append(Paragraph(
        '<b>Besaran</b> adalah segala sesuatu yang dapat diukur dan dinyatakan dengan angka '
        '(nilai) serta memiliki satuan. Contoh: panjang, massa, waktu, suhu, dan kuat arus listrik.',
        S['body']
    ))
    elements.append(Spacer(1, 4))
    elements.append(Paragraph(
        '<b>Satuan</b> adalah pembanding dalam suatu pengukuran. Satuan digunakan untuk '
        'menyatakan ukuran suatu besaran. Satuan dibedakan menjadi dua:', S['body']
    ))
    elements.append(Spacer(1, 4))

    elements.append(Paragraph(
        '<b>1. Satuan Baku (Standar)</b>', S['body']
    ))
    elements.append(Paragraph(
        'Satuan baku adalah satuan yang telah disepakati secara internasional dan nilainya tetap '
        '(tidak berubah). Contoh: meter (m), kilogram (kg), sekon (s), ampere (A), kelvin (K), '
        'mol (mol), dan kandela (cd).', S['body_indent']
    ))
    elements.append(Spacer(1, 3))

    elements.append(Paragraph(
        '<b>2. Satuan Tidak Baku (Tidak Standar)</b>', S['body']
    ))
    elements.append(Paragraph(
        'Satuan tidak baku adalah satuan yang tidak diakui secara internasional dan nilainya '
        'dapat berbeda-beda untuk setiap orang. Contoh: jengkal, depa, hasta, langkah, dan tumbak.',
        S['body_indent']
    ))
    elements.append(Spacer(1, 6))

    elements.append(make_tip_box(
        'Mengapa Satuan Baku Diperlukan?',
        [
            'Satuan baku diperlukan agar hasil pengukuran dapat dimengerti dan diterima '
            'oleh semua orang di seluruh dunia. Dengan satuan baku, komunikasi ilmiah '
            'menjadi seragam dan tidak menimbulkan kesalahpahaman.'
        ], S
    ))
    elements.append(Spacer(1, 10))

    # ════════════════════════════════════════════════════════
    # SECTION B: Besaran Pokok dan Besaran Turunan
    # ════════════════════════════════════════════════════════
    elements.append(make_section_header('B. Besaran Pokok dan Besaran Turunan', S))
    elements.append(Spacer(1, 6))

    elements.append(Paragraph(
        '<b>Besaran Pokok</b> adalah besaran yang satuannya telah ditetapkan terlebih dahulu '
        'dan tidak diturunkan dari besaran lain. Terdapat <b>7 besaran pokok</b> dalam '
        'Sistem Internasional (SI):', S['body']
    ))
    elements.append(Spacer(1, 6))

    # Table: 7 Besaran Pokok
    bp_headers = [
        Paragraph('<b>No.</b>', S['table_header']),
        Paragraph('<b>Besaran Pokok</b>', S['table_header']),
        Paragraph('<b>Satuan SI</b>', S['table_header']),
        Paragraph('<b>Simbol Satuan</b>', S['table_header']),
        Paragraph('<b>Dimensi</b>', S['table_header']),
    ]
    bp_rows = [
        ['1', 'Panjang', 'meter', 'm', '[L]'],
        ['2', 'Massa', 'kilogram', 'kg', '[M]'],
        ['3', 'Waktu', 'sekon', 's', '[T]'],
        ['4', 'Suhu', 'kelvin', 'K', '[\u03b8]'],
        ['5', 'Kuat Arus Listrik', 'ampere', 'A', '[I]'],
        ['6', 'Intensitas Cahaya', 'kandela', 'cd', '[J]'],
        ['7', 'Jumlah Zat', 'mol', 'mol', '[N]'],
    ]
    bp_rows_p = [[Paragraph(c, S['table_cell']) for c in row] for row in bp_rows]
    elements.append(make_table(bp_headers, bp_rows_p,
                               col_widths=[0.07*usable_w, 0.25*usable_w, 0.22*usable_w, 0.2*usable_w, 0.15*usable_w]))
    elements.append(Spacer(1, 8))

    elements.append(make_tip_box(
        'Tips Menghafal 7 Besaran Pokok: PaMaWa SuKu InJu',
        [
            '<b>Pa</b> = Panjang &nbsp;&nbsp; <b>Ma</b> = Massa &nbsp;&nbsp; '
            '<b>Wa</b> = Waktu &nbsp;&nbsp; <b>Su</b> = Suhu',
            '<b>Ku</b> = Kuat arus listrik &nbsp;&nbsp; <b>In</b> = Intensitas cahaya '
            '&nbsp;&nbsp; <b>Ju</b> = Jumlah zat',
            'Ingat: <b>PaMaWa SuKu InJu</b> \u2014 tujuh besaran pokok mudah diingat!',
        ], S
    ))
    elements.append(Spacer(1, 10))

    # Besaran Turunan
    elements.append(Paragraph(
        '<b>Besaran Turunan</b> adalah besaran yang diturunkan dari satu atau lebih besaran pokok. '
        'Berikut beberapa contoh besaran turunan beserta dimensinya:', S['body']
    ))
    elements.append(Spacer(1, 6))

    bt_headers = [
        Paragraph('<b>No.</b>', S['table_header']),
        Paragraph('<b>Besaran Turunan</b>', S['table_header']),
        Paragraph('<b>Rumus</b>', S['table_header']),
        Paragraph('<b>Satuan SI</b>', S['table_header']),
        Paragraph('<b>Dimensi</b>', S['table_header']),
    ]
    bt_rows = [
        ['1', 'Luas', 'p \u00d7 l', Paragraph('m<super>2</super>', S['table_cell']), Paragraph('[L]<super>2</super>', S['table_cell'])],
        ['2', 'Volume', 'p \u00d7 l \u00d7 t', Paragraph('m<super>3</super>', S['table_cell']), Paragraph('[L]<super>3</super>', S['table_cell'])],
        ['3', 'Kecepatan', 's / t', 'm/s', Paragraph('[L][T]<super>\u22121</super>', S['table_cell'])],
        ['4', 'Percepatan', 'v / t', Paragraph('m/s<super>2</super>', S['table_cell']), Paragraph('[L][T]<super>\u22122</super>', S['table_cell'])],
        ['5', 'Gaya', 'F = m \u00d7 a', Paragraph('kg\u00b7m/s<super>2</super> (N)', S['table_cell']), Paragraph('[M][L][T]<super>\u22122</super>', S['table_cell'])],
        ['6', 'Usaha / Energi', 'W = F \u00d7 s', Paragraph('kg\u00b7m<super>2</super>/s<super>2</super> (J)', S['table_cell']), Paragraph('[M][L]<super>2</super>[T]<super>\u22122</super>', S['table_cell'])],
        ['7', 'Daya', 'P = W / t', Paragraph('kg\u00b7m<super>2</super>/s<super>3</super> (W)', S['table_cell']), Paragraph('[M][L]<super>2</super>[T]<super>\u22123</super>', S['table_cell'])],
        ['8', 'Tekanan', 'p = F / A', Paragraph('kg/(m\u00b7s<super>2</super>) (Pa)', S['table_cell']), Paragraph('[M][L]<super>\u22121</super>[T]<super>\u22122</super>', S['table_cell'])],
        ['9', 'Massa Jenis', '\u03c1 = m / V', Paragraph('kg/m<super>3</super>', S['table_cell']), Paragraph('[M][L]<super>\u22123</super>', S['table_cell'])],
        ['10', 'Momentum', 'p = m \u00d7 v', 'kg\u00b7m/s', Paragraph('[M][L][T]<super>\u22121</super>', S['table_cell'])],
    ]
    # Convert plain strings to Paragraphs
    bt_rows_p = []
    for row in bt_rows:
        new_row = []
        for c in row:
            if isinstance(c, str):
                new_row.append(Paragraph(c, S['table_cell']))
            else:
                new_row.append(c)
        bt_rows_p.append(new_row)

    elements.append(make_table(bt_headers, bt_rows_p,
                               col_widths=[0.07*usable_w, 0.2*usable_w, 0.17*usable_w, 0.28*usable_w, 0.28*usable_w]))
    elements.append(Spacer(1, 12))

    # ════════════════════════════════════════════════════════
    # SECTION C: Sistem Satuan Internasional (SI) + Prefiks
    # ════════════════════════════════════════════════════════
    elements.append(make_section_header('C. Sistem Satuan Internasional (SI) dan Prefiks', S))
    elements.append(Spacer(1, 6))

    elements.append(Paragraph(
        'Sistem Satuan Internasional (SI) adalah sistem satuan yang disepakati secara internasional '
        'dan digunakan dalam dunia ilmiah. SI ditetapkan pada Conf\u00e9rence G\u00e9n\u00e9rale des Poids '
        'et Mesures (CGPM) tahun 1960.', S['body']
    ))
    elements.append(Spacer(1, 4))
    elements.append(Paragraph(
        '<b>Prefiks SI</b> digunakan untuk menyatakan kelipatan atau pecahan dari satuan dasar. '
        'Berikut tabel prefiks SI:', S['body']
    ))
    elements.append(Spacer(1, 6))

    pref_headers = [
        Paragraph('<b>Prefiks</b>', S['table_header']),
        Paragraph('<b>Simbol</b>', S['table_header']),
        Paragraph('<b>Faktor</b>', S['table_header']),
        Paragraph('<b>Contoh</b>', S['table_header']),
    ]
    pref_rows = [
        ['tera', 'T', Paragraph('10<super>12</super>', S['table_cell']), '1 THz = 1.000.000.000.000 Hz'],
        ['giga', 'G', Paragraph('10<super>9</super>', S['table_cell']), '1 GHz = 1.000.000.000 Hz'],
        ['mega', 'M', Paragraph('10<super>6</super>', S['table_cell']), '1 MHz = 1.000.000 Hz'],
        ['kilo', 'k', Paragraph('10<super>3</super>', S['table_cell']), '1 km = 1.000 m'],
        ['hekto', 'h', Paragraph('10<super>2</super>', S['table_cell']), '1 hm = 100 m'],
        ['deka', 'da', Paragraph('10<super>1</super>', S['table_cell']), '1 dam = 10 m'],
        ['\u2014', '\u2014', Paragraph('10<super>0</super> = 1', S['table_cell']), 'satuan dasar (m, g, s)'],
        ['desi', 'd', Paragraph('10<super>\u22121</super>', S['table_cell']), '1 dm = 0,1 m'],
        ['senti', 'c', Paragraph('10<super>\u22122</super>', S['table_cell']), '1 cm = 0,01 m'],
        ['mili', 'm', Paragraph('10<super>\u22123</super>', S['table_cell']), '1 mm = 0,001 m'],
        ['mikro', '\u03bc', Paragraph('10<super>\u22126</super>', S['table_cell']), '1 \u03bcm = 0,000001 m'],
        ['nano', 'n', Paragraph('10<super>\u22129</super>', S['table_cell']), '1 nm = 0,000000001 m'],
        ['piko', 'p', Paragraph('10<super>\u221212</super>', S['table_cell']), '1 pm = 0,000000000001 m'],
    ]
    pref_rows_p = []
    for row in pref_rows:
        new_row = []
        for c in row:
            if isinstance(c, str):
                new_row.append(Paragraph(c, S['table_cell']))
            else:
                new_row.append(c)
        pref_rows_p.append(new_row)

    elements.append(make_table(pref_headers, pref_rows_p,
                               col_widths=[0.18*usable_w, 0.12*usable_w, 0.25*usable_w, 0.45*usable_w]))
    elements.append(Spacer(1, 12))

    # ════════════════════════════════════════════════════════
    # SECTION D: Dimensi + Analisis Dimensi
    # ════════════════════════════════════════════════════════
    elements.append(make_section_header('D. Dimensi dan Analisis Dimensi', S))
    elements.append(Spacer(1, 6))

    elements.append(Paragraph(
        '<b>Dimensi</b> adalah cara untuk menyatakan suatu besaran turunan dalam bentuk besaran-besaran '
        'pokok. Dimensi ditulis menggunakan lambang huruf kapital dalam tanda kurung siku.', S['body']
    ))
    elements.append(Spacer(1, 4))

    elements.append(Paragraph('<b>Lambang Dimensi Besaran Pokok:</b>', S['body']))
    dim_list = [
        'Panjang \u2192 [L] (Length)',
        'Massa \u2192 [M] (Mass)',
        'Waktu \u2192 [T] (Time)',
        'Suhu \u2192 [\u03b8] (Temperature)',
        'Kuat Arus Listrik \u2192 [I] (Intensity of current)',
        'Intensitas Cahaya \u2192 [J] (luminous intensity)',
        'Jumlah Zat \u2192 [N] (Number of substance)',
    ]
    for d in dim_list:
        elements.append(Paragraph(f'\u2022 {d}', S['body_indent']))
    elements.append(Spacer(1, 8))

    # Subsection: Analisis Dimensi
    elements.append(Paragraph('<b>Kegunaan Analisis Dimensi:</b>', S['subsection']))
    elements.append(Paragraph(
        '1. Menentukan dimensi suatu besaran turunan.', S['body_indent']
    ))
    elements.append(Paragraph(
        '2. Memeriksa kebenaran (homogenitas) suatu persamaan fisika.', S['body_indent']
    ))
    elements.append(Paragraph(
        '3. Menurunkan hubungan antara beberapa besaran fisika.', S['body_indent']
    ))
    elements.append(Spacer(1, 8))

    # Example 1: Menentukan dimensi gaya
    elements.append(make_example_box(
        'Contoh 1: Menentukan Dimensi Gaya',
        [
            'Gaya (F) = massa \u00d7 percepatan = m \u00d7 a',
            'Dimensi massa = [M]',
            Paragraph('Dimensi percepatan = [L][T]<super>\u22122</super>', S['example_text']).text,
            '',
            Paragraph('Dimensi gaya = [M] \u00d7 [L][T]<super>\u22122</super> = <b>[M][L][T]<super>\u22122</super></b>', S['example_text']).text,
        ], S
    ))
    elements.append(Spacer(1, 8))

    # Example 2: Homogenitas
    elements.append(make_example_box(
        'Contoh 2: Memeriksa Homogenitas Persamaan',
        [
            Paragraph('Periksa homogenitas persamaan: v<super>2</super> = v<sub>0</sub><super>2</super> + 2as', S['example_text']).text,
            '',
            '<b>Ruas kiri:</b>',
            Paragraph('v<super>2</super> = (m/s)<super>2</super> \u2192 [L]<super>2</super>[T]<super>\u22122</super>', S['example_text']).text,
            '',
            '<b>Ruas kanan:</b>',
            Paragraph('v<sub>0</sub><super>2</super> = [L]<super>2</super>[T]<super>\u22122</super>', S['example_text']).text,
            Paragraph('2as = [L][T]<super>\u22122</super> \u00d7 [L] = [L]<super>2</super>[T]<super>\u22122</super>', S['example_text']).text,
            '',
            'Dimensi ruas kiri = Dimensi ruas kanan \u2192 <b>Persamaan HOMOGEN (benar secara dimensi)</b>',
        ], S
    ))
    elements.append(Spacer(1, 8))

    # Example 3: Menurunkan rumus
    elements.append(make_example_box(
        'Contoh 3: Menurunkan Rumus dengan Analisis Dimensi',
        [
            Paragraph('Periode bandul (T) bergantung pada panjang tali (l) dan percepatan gravitasi (g). Tentukan rumus T!', S['example_text']).text,
            '',
            Paragraph('Misalkan T = k \u00b7 l<super>a</super> \u00b7 g<super>b</super>, maka:', S['example_text']).text,
            Paragraph('[T] = [L]<super>a</super> \u00b7 ([L][T]<super>\u22122</super>)<super>b</super>', S['example_text']).text,
            Paragraph('[T] = [L]<super>a+b</super> \u00b7 [T]<super>\u22122b</super>', S['example_text']).text,
            '',
            'Dari [L]: a + b = 0 \u2192 a = \u2212b',
            'Dari [T]: \u22122b = 1 \u2192 b = \u2212\u00bd, maka a = \u00bd',
            '',
            Paragraph('T = k \u00b7 l<super>\u00bd</super> \u00b7 g<super>\u2212\u00bd</super> = k\u221a(l/g)', S['example_text']).text,
            Paragraph('Ternyata: <b>T = 2\u03c0\u221a(l/g)</b>', S['example_text']).text,
        ], S
    ))
    elements.append(Spacer(1, 12))

    # ════════════════════════════════════════════════════════
    # SECTION E: Angka Penting
    # ════════════════════════════════════════════════════════
    elements.append(make_section_header('E. Angka Penting', S))
    elements.append(Spacer(1, 6))

    elements.append(Paragraph(
        '<b>Angka penting</b> adalah semua angka yang diperoleh dari hasil pengukuran, yang terdiri dari '
        'angka pasti dan satu angka terakhir yang ditaksir (diragukan).', S['body']
    ))
    elements.append(Spacer(1, 6))

    elements.append(Paragraph('<b>Aturan Angka Penting:</b>', S['subsection']))

    ap_rules = [
        ('1.', 'Semua angka bukan nol adalah angka penting.', 'Contoh: 2.345 memiliki 4 angka penting.'),
        ('2.', 'Angka nol yang terletak di antara angka bukan nol adalah angka penting.',
         'Contoh: 3.045 memiliki 4 angka penting.'),
        ('3.', 'Angka nol di sebelah kanan tanda desimal dan di sebelah kanan angka bukan nol adalah angka penting.',
         'Contoh: 2,50 memiliki 3 angka penting.'),
        ('4.', 'Angka nol di sebelah kiri angka bukan nol pertama bukan angka penting.',
         'Contoh: 0,0025 memiliki 2 angka penting.'),
        ('5.', 'Angka nol di sebelah kanan angka bukan nol terakhir tanpa tanda desimal bukan angka penting.',
         'Contoh: 2500 memiliki 2 angka penting (jika tanpa desimal).'),
    ]

    for num, rule, contoh in ap_rules:
        elements.append(Paragraph(f'<b>{num}</b> {rule}', S['body']))
        elements.append(Paragraph(f'&nbsp;&nbsp;&nbsp;&nbsp;<i>{contoh}</i>', S['body_indent']))
        elements.append(Spacer(1, 3))

    elements.append(Spacer(1, 8))

    # Operasi hitung angka penting
    elements.append(Paragraph('<b>Aturan Operasi Hitung Angka Penting:</b>', S['subsection']))
    elements.append(Spacer(1, 4))

    elements.append(Paragraph(
        '<b>Penjumlahan dan Pengurangan:</b>', S['body']
    ))
    elements.append(Paragraph(
        'Hasil dinyatakan dengan jumlah angka desimal paling sedikit dari bilangan-bilangan yang dijumlahkan.',
        S['body_indent']
    ))
    elements.append(Paragraph(
        '<i>Contoh: 12,53 + 1,2 = 13,73 \u2192 ditulis <b>13,7</b> (1 angka di belakang koma)</i>',
        S['body_indent']
    ))
    elements.append(Spacer(1, 4))

    elements.append(Paragraph(
        '<b>Perkalian dan Pembagian:</b>', S['body']
    ))
    elements.append(Paragraph(
        'Hasil dinyatakan dengan jumlah angka penting paling sedikit dari bilangan-bilangan yang dikalikan.',
        S['body_indent']
    ))
    elements.append(Paragraph(
        '<i>Contoh: 3,52 \u00d7 2,1 = 7,392 \u2192 ditulis <b>7,4</b> (2 angka penting)</i>',
        S['body_indent']
    ))
    elements.append(Spacer(1, 8))

    # Pembulatan
    elements.append(Paragraph('<b>Aturan Pembulatan:</b>', S['subsection']))
    pembulatan = [
        'Jika angka yang dibulatkan <b>lebih kecil dari 5</b>, angka di depannya <b>tetap</b>. Contoh: 3,24 \u2192 3,2',
        'Jika angka yang dibulatkan <b>lebih besar dari 5</b>, angka di depannya <b>ditambah 1</b>. Contoh: 3,26 \u2192 3,3',
        'Jika angka yang dibulatkan <b>tepat 5</b>, angka di depannya dibulatkan ke angka <b>genap terdekat</b>. Contoh: 3,25 \u2192 3,2 ; 3,35 \u2192 3,4',
    ]
    for i, p in enumerate(pembulatan, 1):
        elements.append(Paragraph(f'{i}. {p}', S['body_indent']))
    elements.append(Spacer(1, 12))

    # ════════════════════════════════════════════════════════
    # SECTION F: Notasi Ilmiah
    # ════════════════════════════════════════════════════════
    elements.append(make_section_header('F. Notasi Ilmiah (Scientific Notation)', S))
    elements.append(Spacer(1, 6))

    elements.append(Paragraph(
        '<b>Notasi ilmiah</b> adalah cara penulisan bilangan yang sangat besar atau sangat kecil '
        'dalam bentuk:', S['body']
    ))
    elements.append(Spacer(1, 4))
    elements.append(Paragraph(
        '<b>a \u00d7 10<super>n</super></b>, &nbsp;&nbsp;di mana 1 \u2264 a &lt; 10 dan n adalah bilangan bulat.',
        S['center']
    ))
    elements.append(Spacer(1, 6))

    elements.append(Paragraph('<b>Contoh Notasi Ilmiah:</b>', S['body']))
    notasi_examples = [
        ('Jarak Bumi\u2013Matahari', '150.000.000.000 m', Paragraph('1,5 \u00d7 10<super>11</super> m', S['table_cell'])),
        ('Massa elektron', '0,000000000000000000000000000000911 kg', Paragraph('9,11 \u00d7 10<super>\u221231</super> kg', S['table_cell'])),
        ('Kecepatan cahaya', '300.000.000 m/s', Paragraph('3 \u00d7 10<super>8</super> m/s', S['table_cell'])),
        ('Muatan elektron', '0,00000000000000000016 C', Paragraph('1,6 \u00d7 10<super>\u221219</super> C', S['table_cell'])),
    ]

    ni_headers = [
        Paragraph('<b>Besaran</b>', S['table_header']),
        Paragraph('<b>Nilai Biasa</b>', S['table_header']),
        Paragraph('<b>Notasi Ilmiah</b>', S['table_header']),
    ]
    ni_rows = []
    for name, val, sci in notasi_examples:
        ni_rows.append([
            Paragraph(name, S['table_cell_left']),
            Paragraph(val, S['table_cell']),
            sci
        ])
    elements.append(make_table(ni_headers, ni_rows,
                               col_widths=[0.25*usable_w, 0.45*usable_w, 0.30*usable_w]))
    elements.append(Spacer(1, 8))

    elements.append(make_tip_box(
        'Cara Mengubah ke Notasi Ilmiah',
        [
            '\u2022 <b>Bilangan besar</b>: geser koma desimal ke kiri hingga tersisa 1 angka di depan koma. '
            'Jumlah pergeseran = pangkat positif.',
            Paragraph('\u2022 Contoh: 150.000.000 \u2192 1,5 \u00d7 10<super>8</super> (koma bergeser 8 posisi ke kiri)', S['tip_text']).text,
            '',
            '\u2022 <b>Bilangan kecil</b>: geser koma desimal ke kanan hingga angka pertama bukan nol berada '
            'di depan koma. Jumlah pergeseran = pangkat negatif.',
            Paragraph('\u2022 Contoh: 0,00025 \u2192 2,5 \u00d7 10<super>\u22124</super> (koma bergeser 4 posisi ke kanan)', S['tip_text']).text,
        ], S
    ))
    elements.append(Spacer(1, 12))

    # ════════════════════════════════════════════════════════
    # SECTION G: Konversi Satuan
    # ════════════════════════════════════════════════════════
    elements.append(make_section_header('G. Konversi Satuan', S))
    elements.append(Spacer(1, 6))

    elements.append(Paragraph(
        '<b>Konversi satuan</b> adalah proses mengubah satuan suatu besaran dari satu sistem ke '
        'sistem lainnya. Berikut beberapa konversi yang sering digunakan:', S['body']
    ))
    elements.append(Spacer(1, 6))

    # Konversi Panjang
    elements.append(Paragraph('<b>1. Konversi Panjang</b>', S['subsection']))
    kp_data = [
        '1 km = 1.000 m',
        '1 m = 100 cm = 1.000 mm',
        '1 inch = 2,54 cm',
        '1 feet = 30,48 cm',
        '1 yard = 0,9144 m',
        '1 mile = 1,609 km',
    ]
    for k in kp_data:
        elements.append(Paragraph(f'\u2022 {k}', S['body_indent']))
    elements.append(Spacer(1, 6))

    # Konversi Massa
    elements.append(Paragraph('<b>2. Konversi Massa</b>', S['subsection']))
    km_data = [
        '1 kg = 1.000 g',
        '1 g = 1.000 mg',
        '1 ton = 1.000 kg',
        '1 kuintal = 100 kg',
        '1 pon = 0,5 kg = 500 g',
        '1 ons = 0,1 kg = 100 g',
    ]
    for k in km_data:
        elements.append(Paragraph(f'\u2022 {k}', S['body_indent']))
    elements.append(Spacer(1, 6))

    # Konversi Waktu
    elements.append(Paragraph('<b>3. Konversi Waktu</b>', S['subsection']))
    kw_data = [
        '1 jam = 60 menit = 3.600 sekon',
        '1 menit = 60 sekon',
        '1 hari = 24 jam = 86.400 sekon',
        '1 tahun = 365,25 hari',
    ]
    for k in kw_data:
        elements.append(Paragraph(f'\u2022 {k}', S['body_indent']))
    elements.append(Spacer(1, 8))

    # Konversi Satuan Turunan
    elements.append(Paragraph('<b>4. Konversi Satuan Turunan</b>', S['subsection']))
    elements.append(Spacer(1, 4))

    elements.append(make_example_box(
        'Contoh 1: Konversi Kecepatan',
        [
            'Ubahlah 72 km/jam ke m/s!',
            '',
            'Penyelesaian:',
            '72 km/jam = 72 \u00d7 (1.000 m) / (3.600 s)',
            '= 72.000 / 3.600 m/s',
            '= <b>20 m/s</b>',
            '',
            '<i>Tips: km/jam ke m/s \u2192 bagi 3,6</i>',
            '<i>Tips: m/s ke km/jam \u2192 kali 3,6</i>',
        ], S
    ))
    elements.append(Spacer(1, 6))

    elements.append(make_example_box(
        'Contoh 2: Konversi Massa Jenis',
        [
            Paragraph('Ubahlah massa jenis air 1 g/cm<super>3</super> ke kg/m<super>3</super>!', S['example_text']).text,
            '',
            'Penyelesaian:',
            Paragraph('1 g/cm<super>3</super> = (1 \u00d7 10<super>\u22123</super> kg) / (1 \u00d7 10<super>\u22122</super> m)<super>3</super>', S['example_text']).text,
            Paragraph('= 10<super>\u22123</super> / 10<super>\u22126</super> kg/m<super>3</super>', S['example_text']).text,
            Paragraph('= 10<super>3</super> kg/m<super>3</super>', S['example_text']).text,
            Paragraph('= <b>1.000 kg/m<super>3</super></b>', S['example_text']).text,
        ], S
    ))
    elements.append(Spacer(1, 6))

    elements.append(make_example_box(
        'Contoh 3: Konversi Gaya',
        [
            'Sebuah benda bermassa 500 g mengalami percepatan 200 cm/s\u00b2. Tentukan gayanya dalam satuan SI (Newton)!',
            '',
            'Penyelesaian:',
            Paragraph('m = 500 g = 0,5 kg', S['example_text']).text,
            Paragraph('a = 200 cm/s<super>2</super> = 2 m/s<super>2</super>', S['example_text']).text,
            Paragraph('F = m \u00d7 a = 0,5 \u00d7 2 = <b>1 N</b>', S['example_text']).text,
        ], S
    ))
    elements.append(Spacer(1, 12))

    # ════════════════════════════════════════════════════════
    # SECTION H: Rangkuman
    # ════════════════════════════════════════════════════════
    elements.append(make_section_header('H. Rangkuman', S))
    elements.append(Spacer(1, 6))

    rangkuman = [
        '<b>Besaran</b> adalah segala sesuatu yang dapat diukur dan dinyatakan dengan angka serta memiliki satuan.',
        '<b>Satuan</b> dibedakan menjadi satuan baku (standar, disepakati internasional) dan satuan tidak baku.',
        '<b>7 Besaran Pokok</b> (ingat: <b>PaMaWa SuKu InJu</b>): Panjang, Massa, Waktu, Suhu, Kuat Arus Listrik, Intensitas Cahaya, Jumlah Zat.',
        '<b>Besaran Turunan</b> diturunkan dari besaran pokok. Contoh: gaya, kecepatan, percepatan, energi.',
        '<b>Dimensi</b> menyatakan besaran turunan dalam bentuk besaran pokok. Lambang: [M], [L], [T], [\u03b8], [I], [J], [N].',
        '<b>Analisis dimensi</b> digunakan untuk: (1) menentukan dimensi besaran, (2) memeriksa homogenitas persamaan, (3) menurunkan rumus.',
        '<b>Angka penting</b> adalah angka hasil pengukuran yang terdiri dari angka pasti dan satu angka taksiran.',
        '<b>Notasi ilmiah</b>: a \u00d7 10<super>n</super>, di mana 1 \u2264 a &lt; 10.',
        '<b>Konversi satuan</b>: gunakan faktor konversi untuk mengubah satuan. Pastikan satuan yang dikonversi sesuai dimensinya.',
    ]
    for i, r in enumerate(rangkuman, 1):
        elements.append(Paragraph(f'{i}. {r}', S['body']))
        elements.append(Spacer(1, 3))

    elements.append(Spacer(1, 8))
    elements.append(make_tip_box(
        'Pesan untuk Siswa',
        [
            'Fisika bukan hanya tentang menghafal rumus, tetapi memahami konsep di baliknya. '
            'Latihan soal secara rutin akan membantu kalian menguasai materi ini. Semangat belajar! \U0001f4aa',
        ], S
    ))
    elements.append(Spacer(1, 12))

    # ════════════════════════════════════════════════════════
    # SECTION I: Daftar Pustaka
    # ════════════════════════════════════════════════════════
    elements.append(make_section_header('I. Daftar Pustaka', S))
    elements.append(Spacer(1, 6))

    refs = [
        'Giancoli, D.C. (2014). <i>Physics: Principles with Applications</i>, 7th Edition. Pearson Education.',
        'Halliday, D., Resnick, R., & Walker, J. (2013). <i>Fundamentals of Physics</i>, 10th Edition. John Wiley & Sons.',
        'Kanginan, M. (2016). <i>Fisika untuk SMA/MA Kelas X</i>. Erlangga.',
        'Kementerian Pendidikan dan Kebudayaan. (2017). <i>Fisika SMA/MA Kelas X</i>. Pusat Kurikulum dan Perbukuan, Balitbang, Kemendikbud.',
        'Serway, R.A. & Jewett, J.W. (2018). <i>Physics for Scientists and Engineers</i>, 10th Edition. Cengage Learning.',
        'Tipler, P.A. & Mosca, G. (2007). <i>Physics for Scientists and Engineers</i>, 6th Edition. W.H. Freeman.',
    ]
    for r in refs:
        elements.append(Paragraph(r, S['ref']))

    elements.append(Spacer(1, 20))

    # Final footer
    elements.append(Paragraph(
        '\u2014 <i>Dokumen ini disusun untuk keperluan pembelajaran Fisika Kelas X</i> \u2014',
        S['center']
    ))
    elements.append(Paragraph(
        '<b>Physic Learn \u2014 SMAN 1 Singkep Selatan</b>',
        S['center']
    ))

    return elements


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    doc = SimpleDocTemplate(
        OUTPUT_PATH,
        pagesize=A4,
        leftMargin=MARGIN_LEFT,
        rightMargin=MARGIN_RIGHT,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOTTOM,
        title='Materi Ajar Fisika Kelas X - Besaran dan Satuan',
        author='Physic Learn - SMAN 1 Singkep Selatan',
    )

    styles = build_styles()
    elements = build_content(styles)

    # Build with first page having special header
    doc.build(
        elements,
        onFirstPage=first_page_header,
        onLaterPages=header_footer
    )

    # Verify
    from reportlab.lib.utils import open_for_read
    file_size = os.path.getsize(OUTPUT_PATH)
    print(f"PDF generated successfully: {OUTPUT_PATH}")
    print(f"File size: {file_size:,} bytes ({file_size/1024:.1f} KB)")

    # Count pages
    try:
        from reportlab.pdfbase.pdfmetrics import stringWidth
        import re
        with open(OUTPUT_PATH, 'rb') as f:
            content = f.read()
        pages = len(re.findall(b'/Type\\s*/Page[^s]', content))
        print(f"Number of pages: {pages}")
    except Exception as e:
        print(f"(Could not count pages: {e})")


if __name__ == '__main__':
    main()
