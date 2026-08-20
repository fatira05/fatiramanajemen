#!/usr/bin/env python3
"""
Modul Ajar Fisika Kelas X: Besaran dan Satuan
Terintegrasi dengan CP 2025 dan Pendekatan Pembelajaran Mendalam
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from pathlib import Path

DARK = HexColor('#12324A'); MID = HexColor('#2D5B7A'); TEAL = HexColor('#4C86B8'); LIGHT = HexColor('#EAF3F8')
OUT = Path('/home/ubuntu/materi_fisika/kelas_x/Modul_Ajar_Besaran_Satuan_2025.pdf')

def get_st():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t', ss['Title'], fontName='Helvetica-Bold', fontSize=18, textColor=DARK, alignment=1),
        'subtitle': ParagraphStyle('st', ss['Normal'], fontName='Helvetica-Bold', fontSize=12, textColor=MID, alignment=1),
        'h1': ParagraphStyle('h1', ss['Heading1'], fontName='Helvetica-Bold', fontSize=14, textColor=DARK, spaceBefore=0.6*cm, spaceAfter=0.3*cm),
        'body': ParagraphStyle('b', ss['Normal'], fontName='Helvetica', fontSize=10, leading=14),
    }
ST = get_st()

def p(text, style='body', **kwargs):
    style_obj = ParagraphStyle(name=style, parent=ST[style])
    for k, v in kwargs.items(): setattr(style_obj, k, v)
    return Paragraph(text, style_obj)

def build():
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=1.5*cm, rightMargin=1.5*cm, topMargin=2*cm, bottomMargin=2*cm)
    story = []
    
    # Identitas
    story.append(p('<b>MODUL AJAR: BESARAN DAN SATUAN</b>', 'title'))
    story.append(p('Fisika Kelas X — SMAN 1 SINGKEP SELATAN', 'subtitle'))
    story.append(Spacer(1, 3*cm))
    story.append(p('Disusun Oleh: <b>SOFIAN CHARISTIA, S.Pd</b>', 'body', alignment=1))
    story.append(p('Kepala Sekolah: <b>Sugeng Pujiarto, S.Sos</b>', 'body', alignment=1))
    story.append(PageBreak())

    # CP Terintegrasi
    story.append(p('<b>1. Integrasi Capaian Pembelajaran (CP 2025)</b>', 'h1'))
    story.append(p('Berdasarkan Keputusan Kepala BSKAP No. 046/H/KR/2025, Fase E (Kelas X) fokus pada keterampilan proses dan pemahaman konsep secara mendalam.', 'body'))
    story.append(p('- <b>Pemahaman IPA:</b> Menggunakan sistem pengukuran dalam kerja ilmiah.', 'body'))
    story.append(p('- <b>Keterampilan Proses:</b> Mengamati, mempertanyakan, menyelidiki, dan mengomunikasikan hasil.', 'body'))
    story.append(PageBreak())
    
    # Materi
    story.append(p('<b>2. Materi Ajar: Besaran dan Satuan</b>', 'h1'))
    story.append(p('Pengukuran adalah "dialog" dengan alam. Kita menggunakan SI sebagai bahasa universal.', 'body'))
    # (Di sini nanti akan dimuat tabel dan rumus standar fisika-profesional)
    
    doc.build(story)

build()
