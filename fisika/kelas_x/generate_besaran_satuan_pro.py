#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from pathlib import Path

# Styles & Constants
DARK = HexColor('#12324A'); MID = HexColor('#2D5B7A'); TEAL = HexColor('#4C86B8'); LIGHT = HexColor('#EAF3F8')
OUT = Path('/home/ubuntu/materi_fisika/kelas_x/Materi_Ajar_Besaran_dan_Satuan_Pro.pdf')

def get_st():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t', ss['Title'], fontName='Helvetica-Bold', fontSize=18, textColor=DARK),
        'h1': ParagraphStyle('h1', ss['Heading1'], fontName='Helvetica-Bold', fontSize=14, textColor=DARK, spaceBefore=10),
        'body': ParagraphStyle('b', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14),
        'table_h': ParagraphStyle('th', ss['Normal'], fontName='Helvetica-Bold', fontSize=9, textColor=white, alignment=1),
        'table_b': ParagraphStyle('tb', ss['Normal'], fontName='Helvetica', fontSize=9, alignment=0)
    }
ST = get_st()

def p(text, style='body'): return Paragraph(text, ST[style])

def build_pdf():
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=1.5*cm, rightMargin=1.5*cm)
    story = []
    
    # Cover
    story.append(p('MATERI AJAR: BESARAN DAN SATUAN', 'title'))
    story.append(p('Fisika Kelas X — SMA Negeri 1 Selayar', 'body'))
    story.append(Spacer(1, 1*cm))
    story.append(p('Disusun Oleh: Indah Resty Norwita, S.Pd (NIP. 199301132019032003)', 'body'))
    story.append(p('Kepala Sekolah: Joshua Ginting, S.Pd (NIP. 197004071993011002)', 'body'))
    story.append(PageBreak())

    # Intro (Meaningful)
    story.append(p('1. Filosofi Pengukuran (Mindful)', 'h1'))
    story.append(p('Mengapa kita harus mengukur? Karena alam semesta adalah sebuah struktur yang presisi. Pengukuran adalah cara manusia "berdialog" dengan hukum alam. Setiap angka yang kita catat adalah bentuk apresiasi kita terhadap keteraturan ciptaan-Nya.', 'body'))
    story.append(Spacer(1, 0.5*cm))

    # Table Besaran Pokok
    story.append(p('2. Besaran Pokok (Standard Profesi)', 'h1'))
    data = [
        ['Besaran', 'Simbol', 'Dimensi', 'Satuan SI'],
        ['Panjang', 'l', '[L]', 'meter (m)'],
        ['Massa', 'm', '[M]', 'kilogram (kg)'],
        ['Waktu', 't', '[T]', 'sekon (s)'],
        ['Suhu', 'T', '[Θ]', 'kelvin (K)'],
        ['Arus', 'I', '[I]', 'ampere (A)'],
        ['Jml Zat', 'n', '[N]', 'mol (mol)'],
        ['Intensitas', 'I<sub>v</sub>', '[J]', 'kandela (cd)']
    ]
    t = Table(data, colWidths=[3*cm, 2*cm, 2*cm, 3*cm])
    t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,0), DARK), ('GRID', (0,0), (-1,-1), 0.5, MID)]))
    story.append(t)
    
    # Logic Example
    story.append(p('3. Logika Dimensi', 'h1'))
    story.append(p('Analisis dimensi digunakan untuk memeriksa apakah sebuah rumus fisika "masuk akal" secara struktur dasar.', 'body'))
    story.append(Spacer(1, 0.3*cm))
    story.append(p('Contoh: Persamaan Kecepatan (v = s / t)', 'body'))
    story.append(p('[v] = [L] / [T] = [L][T]<sup>-1</sup>', 'body'))
    
    doc.build(story)

build_pdf()
