#!/usr/bin/env python3
"""
LKPD Lengkap: Hukum II & III Newton
Terintegrasi Taksonomi SOLO + Teknik NLP
SMAN 1 SINGKEP SELATAN — Sofian Charistia, S.Pd
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, ListFlowable, ListItem
)
from pathlib import Path

OUT = Path('/home/ubuntu/materi_fisika/kelas_xi/LKPD_Hukum_Newton_II_III_SOLO_NLP.pdf')

# Warna
DARK = HexColor('#12324A')
MID = HexColor('#2D5B7A')
TEAL = HexColor('#4C86B8')
LIGHT = HexColor('#EAF3F8')
GRAY = HexColor('#666666')
GREEN_L = HexColor('#E4F5E9')
YELLOW_L = HexColor('#FFF4CC')
PURPLE_L = HexColor('#EDE7F6')
BLUE_L = HexColor('#EAF6FF')
WHITE = white

OUT.parent.mkdir(parents=True, exist_ok=True)

def get_st():
    ss = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('t', ss['Title'], fontName='Helvetica-Bold', fontSize=16, textColor=DARK, alignment=1, spaceAfter=0.3*cm),
        'subtitle': ParagraphStyle('st', ss['Normal'], fontName='Helvetica-Bold', fontSize=11, textColor=MID, alignment=1, spaceAfter=0.5*cm),
        'h1': ParagraphStyle('h1', ss['Heading1'], fontName='Helvetica-Bold', fontSize=13, textColor=DARK, spaceBefore=0.5*cm, spaceAfter=0.2*cm),
        'h2': ParagraphStyle('h2', ss['Heading2'], fontName='Helvetica-Bold', fontSize=11, textColor=TEAL, spaceBefore=0.3*cm, spaceAfter=0.15*cm),
        'body': ParagraphStyle('body', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=HexColor('#243238'), spaceAfter=0.12*cm),
        'bold_body': ParagraphStyle('bb', ss['Normal'], fontName='Helvetica-Bold', fontSize=9.5, leading=13, textColor=HexColor('#243238'), spaceAfter=0.12*cm),
        'instruksi': ParagraphStyle('ins', ss['Normal'], fontName='Helvetica-Oblique', fontSize=9, leading=12, textColor=HexColor('#1A5276'), leftIndent=0.3*cm, rightIndent=0.3*cm, backColor=BLUE_L, borderPadding=(4,6,4,6), spaceBefore=0.15*cm, spaceAfter=0.15*cm),
        'soal': ParagraphStyle('soal', ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=HexColor('#243238'), leftIndent=0.4*cm, spaceAfter=0.12*cm),
        'label_box': ParagraphStyle('lb', ss['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=white, alignment=1),
        'tabel_h': ParagraphStyle('th', ss['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=white, alignment=1),
        'tabel_b': ParagraphStyle('tb', ss['Normal'], fontName='Helvetica', fontSize=8.5, leading=11, textColor=HexColor('#243238'), alignment=0),
        'tabel_bc': ParagraphStyle('tbc', ss['Normal'], fontName='Helvetica', fontSize=8.5, leading=11, textColor=HexColor('#243238'), alignment=1),
        'siswa': ParagraphStyle('si', ss['Normal'], fontName='Helvetica', fontSize=9, leading=12, textColor=HexColor('#243238')),
        'catatan': ParagraphStyle('cat', ss['Normal'], fontName='Helvetica', fontSize=9, leading=12, textColor=HexColor('#243238'), backColor=YELLOW_L, borderPadding=(3,5,3,5), spaceBefore=0.15*cm, spaceAfter=0.15*cm),
        'solo_h': ParagraphStyle('slh', ss['Normal'], fontName='Helvetica-Bold', fontSize=10, leading=13, textColor=DARK, spaceBefore=0.3*cm, spaceAfter=0.05*cm, alignment=0),
        'nlp_tag': ParagraphStyle('nlp', ss['Normal'], fontName='Helvetica-BoldOblique', fontSize=8, leading=10, textColor=HexColor('#7B2D8B'), spaceAfter=0.1*cm),
    }
ST = get_st()

def p(text, style_name='body', **kw):
    style = ParagraphStyle(name=style_name, parent=ST[style_name])
    for k, v in kw.items():
        setattr(style, k, v)
    return Paragraph(text, style)

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(MID)
    canvas.setLineWidth(0.4)
    canvas.line(doc.leftMargin, doc.bottomMargin+0.6*cm, doc.width+doc.leftMargin, doc.bottomMargin+0.6*cm)
    canvas.setFont('Helvetica', 7.5)
    canvas.setFillColor(GRAY)
    canvas.drawString(doc.leftMargin, doc.bottomMargin+0.15*cm, 'SMAN 1 SINGKEP SELATAN — LKPD Hukum Newton II & III (SOLO + NLP)')
    canvas.drawRightString(doc.width+doc.leftMargin, doc.bottomMargin+0.15*cm, f'Hlm {doc.page}')
    canvas.restoreState()

def label(text, bg, W):
    t = Table([[p(text, 'label_box')]], colWidths=[W])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg),('PADDING',(0,0),(-1,-1),3),('ALIGN',(0,0),(-1,-1),'CENTER')]))
    return t

def identitas(W):
    data = [[p('<b>Nama</b>: _________________', 'siswa'), p('<b>Kelas</b>: _____', 'siswa'), p('<b>Tanggal</b>: __________', 'siswa')]]
    t = Table(data, colWidths=[W*0.45, W*0.2, W*0.35])
    t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,MID),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('PADDING',(0,0),(-1,-1),5),('BACKGROUND',(0,0),(-1,-1),LIGHT)]))
    return t

def soal_box(nomor, teks, W):
    rows = [[p(f'<b>{nomor}.</b> {teks}', 'soal')]]
    t = Table(rows, colWidths=[W])
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('PADDING',(0,0),(-1,-1),4),('BOX',(0,0),(-1,-1),0.25,MID),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]))
    return t

def ruang(tinggi=3, W=460):
    rows = [[p('<b>Langkah Kerja / Jawaban:</b>', 'tabel_b')]]
    for _ in range(int(tinggi)):
        rows.append([p('_______________________________________________________________', 'soal')])
    t = Table(rows, colWidths=[W])
    t.setStyle(TableStyle([('BOX',(0,0),(-1,-1),0.4,MID),('VALIGN',(0,0),(-1,-1),'TOP'),('PADDING',(0,0),(-1,-1),4),('BACKGROUND',(0,0),(0,0),LIGHT)]))
    return t

def nlp_tip(teks, W):
    rows = [[p(f'NLP: {teks}', 'nlp_tag')]]
    t = Table(rows, colWidths=[W])
    t.setStyle(TableStyle([('BOX',(0,0),(-1,-1),0.3,HexColor('#7B2D8B')),('BACKGROUND',(0,0),(-1,-1),HexColor('#F3E5F5')),('PADDING',(0,0),(-1,-1),4)]))
    return t

def sub_judul(teks, W):
    rows = [[p(teks, 'tabel_bc')]]
    t = Table(rows, colWidths=[W])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),MID),('PADDING',(0,0),(-1,-1),3),('ALIGN',(0,0),(-1,-1),'CENTER')]))
    return t

# ═══════════════════════════════════════════
def build():
    LM = 1.5*cm; RM = 1.5*cm; TM = 2*cm; BM = 2*cm
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM)
    W = A4[0] - LM - RM
    story = []

    # ════════════════════════════════
    # COVER
    # ════════════════════════════════
    story.append(p('<b>LEMBAR KERJA PESERTA DIDIK (LKPD)</b>', 'title'))
    story.append(p('<b>HUKUM II NEWTON</b>', 'title', fontSize=22))
    story.append(p('<b>HUKUM III NEWTON</b>', 'title', fontSize=16, textColor=TEAL))
    story.append(p('Fisika Kelas XI — SMAN 1 SINGKEP SELATAN', 'subtitle'))
    story.append(p('Guru: Sofian Charistia, S.Pd', 'subtitle', fontSize=10))
    story.append(Spacer(1, 0.8*cm))
    story.append(identitas(W))
    story.append(Spacer(1, 0.6*cm))

    story.append(p('<b>PETUNJUK</b>', 'h2'))
    story.append(ListFlowable([
        ListItem(p('Kerjakan secara berurutan dari Pertemuan 1 (Hukum II) hingga Pertemuan 2 (Hukum III).', 'body')),
        ListItem(p('Setiap bagian memiliki level SOLO: <b>Unistruktural</b> (pemanasan), <b>Multistruktural</b> (bank pengetahuan), <b>Relasional</b> (target utama), <b>Extended Abstract</b> (tantangan).', 'body')),
        ListItem(p('Perhatikan tag <b>NLP</b> (ungu) — ini adalah petunjuk aktivitas singkat untuk membantu cara berpikirmu.', 'body')),
        ListItem(p('Tunjukkan langkah kerja. Tidak hanya jawaban akhir.', 'body')),
    ]))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('<b>Pendekatan Pembelajaran:</b> SOLO (Multistruktural → Relasional → Extended) + NLP (Reframing, Anchoring, VAK, Language Patterns)', 'catatan', backColor=GREEN_L))
    story.append(PageBreak())

    # ════════════════════════════════
    # PERTEMUAN 1 — HUKUM II NEWTON
    # ════════════════════════════════
    story.append(label('PERTEMUAN 1: HUKUM II NEWTON', TEAL, W))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('<b>TP1 (Identifikasi):</b> Mengidentifikasi konsep gaya resultan, massa, percepatan, dan hubungan F = ma.', 'bold_body'))
    story.append(p('<b>TP2 (Menjelaskan):</b> Menjelaskan penggunaan F = ma untuk kasus satu dan dua dimensi.', 'bold_body'))
    story.append(p('<b>TP3 (Menganalisis):</b> Menganalisis situasi nyata dan merancang percobaan untuk membuktikan hubungan F = ma.', 'bold_body'))
    story.append(Spacer(1, 0.2*cm))

    # ---- BAGIAN A: MULTISTRUKTURAL ----
    story.append(sub_judul('BAGIAN A: MEMBANGUN DASAR (Multistruktural)', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(nlp_tip('Reframing: "Kita mulai dari hal-hal sederhana dulu. Setiap expert pernah mulai dari sini."', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(soal_box(1, 'Sebutkan dan jelaskan 3 besaran yang terlibat dalam Hukum II Newton! Sertakan simbol dan satuan SI-nya.', W))
    story.append(ruang(3, W))
    story.append(Spacer(1, 0.15*cm))

    story.append(soal_box(2, 'Tuliskan rumus Hukum II Newton! Jelaskan arti masing-masing simbol!', W))
    story.append(ruang(2, W))
    story.append(Spacer(1, 0.15*cm))

    story.append(soal_box(3, 'Jika resultan gaya pada benda bertambah 2 kali lipat sementara massa tetap, bagaimana pengaruhnya terhadap percepatan? Jelaskan!', W))
    story.append(ruang(2, W))
    story.append(Spacer(1, 0.15*cm))

    story.append(soal_box(4, 'Sebuah benda bermassa 4 kg dipengaruhi gaya 20 N ke kanan. Berapa percepatan benda?', W))
    story.append(ruang(2, W))
    story.append(PageBreak())

    # ---- BAGIAN B: RELASIONAL ----
    story.append(sub_judul('BAGIAN B: MENGEKSPLORASI HUBUNGAN KONSEP (Relasional)', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(nlp_tip('Leading Question: "Apa yang membuat mobil balap lebih cepat dari mobil biasa — mesinnya atau ringannya?"', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(p('<b>Studi Kasus 1:</b> Sebuah mobil bermassa 800 kg dikenai resultan gaya horizontal 2400 N.', 'instruksi'))
    story.append(soal_box(5, 'Tentukan percepatan mobil tersebut! Tunjukkan langkah lengkapmu!', W))
    story.append(ruang(2, W))
    story.append(Spacer(1, 0.15*cm))

    story.append(p('<b>Studi Kasus 2:</b> Seorang anak mendorong gerobak bermassa 10 kg dengan gaya 20 N ke kanan. Dihiraukan gesekan.', 'instruksi'))
    story.append(soal_box(6, 'a) Hitung percepatan gerobak!', W))
    story.append(ruang(1, W))
    story.append(soal_box(6, 'b) Jika massa gerobak ditambah menjadi 20 kg (anak tetap mendorong dengan gaya yang sama), berapa percepatan barunya? Mengapa berubah?', W))
    story.append(ruang(2, W))
    story.append(Spacer(1, 0.15*cm))

    story.append(nlp_tip('Chunking: "Uraikan langkahnya: (1) Identifikasi semua gaya → (2) Hitung resultan → (3) Bagi oleh massa."', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(p('<b>Studi Kasus 3:</b> Sebuah benda bermassa 5 kg bergerak di permukaan datar. Dikenai dua gaya: F₁ = 15 N ke kanan dan F₂ = 5 N ke kiri. Gesekan diabaikan.', 'instruksi'))
    story.append(soal_box(7, 'a) Hitung resultan gaya pada benda!', W))
    story.append(ruang(1, W))
    story.append(soal_box(7, 'b) Hitung percepatan benda!', W))
    story.append(ruang(1, W))
    story.append(soal_box(7, 'c) Jelaskan: mengapa percepatan berubah jika salah satu gaya diubah? Hubungkan dengan konsep Hukum II!', W))
    story.append(ruang(2, W))
    story.append(PageBreak())

    # ---- BAGIAN C: EXTENDED ABSTRACT ----
    story.append(sub_judul('BAGIAN C: MENTRANSFER KONSEP (Extended Abstract)', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(nlp_tip('Anchoring: "Kamu sudah menguasai dasarnya. Sekarang saatnya jadi ilmuwan — berpikir seperti peneliti."', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(soal_box(8, 'Seorang siswa ingin membuktikan bahwa percepatan berbanding lurus dengan gaya (F ∝ a) menggunakan kereta mainan dan pemberat. Rancanglah percobaan sederhana ini:', W))
    story.append(p('a. Sebutkan alat dan bahan yang dibutuhkan!', 'soal'))
    story.append(ruang(2, W))
    story.append(p('b. Tuliskan prosedur langkah demi langkah!', 'soal'))
    story.append(ruang(3, W))
    story.append(p('c. Besaran apa yang diukur dan bagaimana cara mengurangi kesalahan pengukuran?', 'soal'))
    story.append(ruang(2, W))
    story.append(Spacer(1, 0.2*cm))

    story.append(soal_box(9, 'Sebuah lift bermassa 500 kg bergerak ke atas dengan percepatan 2 m/s². Tentukan tegangan tali yang menarik lift! Jelaskan langkahmu menggunakan Hukum II Newton!', W))
    story.append(p('(Petunjuk: identifikasi semua gaya yang bekerja pada lift, lalu tentukan resultan.)', 'instruksi'))
    story.append(ruang(4, W))
    story.append(PageBreak())

    # ════════════════════════════════
    # PERTEMUAN 2 — HUKUM III NEWTON
    # ════════════════════════════════
    story.append(label('PERTEMUAN 2: HUKUM III NEWTON', MID, W))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('<b>TP1 (Identifikasi):</b> Mengidentifikasi pasangan aksi-reaksi dalam berbagai situasi.', 'bold_body'))
    story.append(p('<b>TP2 (Menjelaskan):</b> Menjelaskan prinsip bahwa aksi dan reaksi bekerja pada benda berbeda sehingga tidak saling meniadakan.', 'bold_body'))
    story.append(p('<b>TP3 (Menganalisis):</b> Menganalisis situasi nyata yang melibatkan Hukum III Newton.', 'bold_body'))
    story.append(Spacer(1, 0.2*cm))

    # ---- BAGIAN A: MULTISTRUKTURAL ----
    story.append(sub_judul('BAGIAN A: MEMBANGUN DASAR (Multistruktural)', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(nlp_tip('Reframing: "Hukum III itu seperti menari — setiap langkah ke depan selalu diimbangi langkah balik."', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(soal_box(10, 'Tuliskan pernyataan Hukum III Newton dengan bahasamu sendiri!', W))
    story.append(ruang(2, W))
    story.append(Spacer(1, 0.15*cm))

    story.append(soal_box(11, 'Sebutkan 3 contoh pasangan aksi-reaksi dalam kehidupan sehari-hari!', W))
    story.append(ruang(3, W))
    story.append(Spacer(1, 0.15*cm))

    story.append(soal_box(12, 'Apakah pasangan aksi-reaksi saling meniadakan? Jelaskan!', W))
    story.append(ruang(2, W))
    story.append(PageBreak())

    # ---- BAGIAN B: RELASIONAL ----
    story.append(sub_judul('BAGIAN B: MENGEKSPLORASI HUBUNGAN KONSEP (Relasional)', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(nlp_tip('Leading Question: "Jika kamu mendorong teman dan kamu yang merasa sakit, siapa yang sebenarnya mendorong siapa?"', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(p('<b>Studi Kasus 1:</b> Dua anak berdiri di atas skateboard yang terpisah. Anak A (massa 40 kg) mendorong Anak B (massa 60 kg) dengan gaya 30 N.', 'instruksi'))
    story.append(soal_box(13, 'a) Berapa gaya yang diterima Anak A dari Anak B? Mengapa?', W))
    story.append(ruang(2, W))
    story.append(soal_box(13, 'b) Hitung percepatan masing-masing anak setelah dorongan!', W))
    story.append(ruang(2, W))
    story.append(soal_box(13, 'c) Mengapa percepatan keduanya berbeda meskipun gayanya sama besar? Hubungkan dengan Hukum II Newton!', W))
    story.append(ruang(2, W))
    story.append(PageBreak())

    story.append(p('<b>Studi Kasus 2:</b> Sebuah buku bermassa 2 kg diletakkan di atas meja horizontal.', 'instruksi'))
    story.append(soal_box(14, 'a) Identifikasi semua pasangan aksi-reaksi yang terjadi pada buku dan meja!', W))
    story.append(ruang(3, W))
    story.append(soal_box(14, 'b) Jika buku didorong ke bawah dengan gaya tambahan 10 N, bagaimana perubahan pada gaya normal meja? Jelaskan!', W))
    story.append(ruang(2, W))
    story.append(Spacer(1, 0.15*cm))

    story.append(nlp_tip("Visual-Analogi: Bayangkan buku dan meja sedang berbicara. Buku menekan, meja membalas. Ketika buku lebih berat bicara, meja menjawab lebih keras.", W))
    story.append(Spacer(1, 0.1*cm))

    # ---- BAGIAN C: EXTENDED ABSTRACT ----
    story.append(sub_judul('BAGIAN C: MENTRANSFER KONSEP (Extended Abstract)', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(nlp_tip('Anchor: "Kamu sudah bisa mengidentifikasi aksi-reaksi. Sekarang pikirkan: apa yang akan terjadi jika tidak ada Hukum III?"', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(soal_box(15, 'Sebuah roket meluncur ke atas. Analisislah:', W))
    story.append(p('a) Identifikasi pasangan aksi-reaksi pada roket!', 'soal'))
    story.append(ruang(2, W))
    story.append(p('b) Jika massa roket 1000 kg dan percepatan 20 m/s², hitung gaya dorong roket!', 'soal'))
    story.append(ruang(2, W))
    story.append(p('c) Jelaskan: mengapa roket bisa bergerak di ruang hampa (tanpa udara)?', 'soal'))
    story.append(ruang(2, W))
    story.append(Spacer(1, 0.2*cm))

    story.append(soal_box(16, 'Seorang atlet lari mendorong balok start dengan gaya 500 N. Balok bermassa 20 kg. Jika gesekan antara balok dan lintasan adalah 100 N:', W))
    story.append(p('a) Hitung resultan gaya pada balok!', 'soal'))
    story.append(ruang(1, W))
    story.append(p('b) Hitung percepatan balok!', 'soal'))
    story.append(ruang(1, W))
    story.append(p('c) Analisis: gaya apa yang diterima atlet dari balok? Berapa besar dan ke arah mana?', 'soal'))
    story.append(ruang(2, W))
    story.append(PageBreak())

    # ════════════════════════════════
    # INTEGRASI HUKUM II & III
    # ════════════════════════════════
    story.append(label('BAGIAN INTEGRASI: HUKUM II + III DALAM SATU SISTEM', DARK, W))
    story.append(Spacer(1, 0.2*cm))

    story.append(nlp_tip('Reframing: "Sekarang kamu akan melihat bagaimana kedua hukum ini bekerja bersamaan — seperti dua sisi koin yang sama."', W))
    story.append(Spacer(1, 0.1*cm))

    story.append(p('<b>Soal Integrasi:</b> Dua balok A (massa 3 kg) dan B (massa 5 kg) saling mendorong di atas permukaan licin. Gaya dorong antara keduanya adalah 24 N.', 'instruksi'))
    story.append(soal_box(17, 'a) Hitung percepatan masing-masing balok menggunakan Hukum II Newton!', W))
    story.append(ruang(2, W))
    story.append(soal_box(17, 'b) Jelaskan mengapa kedua balok bergerak berlawanan arah menggunakan Hukum III Newton!', W))
    story.append(ruang(2, W))
    story.append(soal_box(17, 'c) Buktikan bahwa momentum total sistem tetap (tidak berubah)!', W))
    story.append(ruang(3, W))
    story.append(Spacer(1, 0.3*cm))

    # ════════════════════════════════
    # REFLEKSI DIRI
    # ════════════════════════════════
    story.append(label('REFLEKSI DIRI (Metakognisi)', TEAL, W))
    story.append(Spacer(1, 0.2*cm))
    story.append(p('Jawablah pertanyaan berikut dengan jujur untuk membantumu memahami perkembangan berpikirmu:', 'body'))
    story.append(Spacer(1, 0.1*cm))

    t_refl = [
        [p('<b>No.</b>','tabel_h'), p('<b>Pertanyaan Refleksi</b>','tabel_h'), p('<b>Jawaban</b>','tabel_h')],
        [p('1','tabel_bc'), p('Konsep mana yang paling menantang bagimu? Mengapa?','tabel_b'), p('','tabel_b')],
        [p('2','tabel_bc'), p('Pada level SOLO mana kamu merasa paling nyaman bekerja? Apa alasannya?','tabel_b'), p('','tabel_b')],
        [p('3','tabel_bc'), p('Bagaimana Hukum II dan III Newton bisa kamu jelaskan kepada teman yang belum paham?','tabel_b'), p('','tabel_b')],
        [p('4','tabel_bc'), p('Aktivitas NLP mana yang paling membantumu belajar hari ini?','tabel_b'), p('','tabel_b')],
        [p('5','tabel_bc'), p('Masih ada pertanyaan yang belum terjawab? Tuliskan di sini!','tabel_b'), p('','tabel_b')],
    ]
    t_r = Table(t_refl, colWidths=[W*0.05, W*0.45, W*0.5])
    t_r.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DARK),('GRID',(0,0),(-1,-1),0.5,MID),('BOX',(0,0),(-1,-1),0.5,MID),
        ('VALIGN',(0,0),(-1,-1),'TOP'),('PADDING',(0,0),(-1,-1),5),
        ('BOTTOMPADDING',(0,0),(-1,-1),15),('TOPPADDING',(0,0),(-1,-1),8),
        ('MINROWHEIGHT',(1,1),(-1,-1),30),
    ]))
    story.append(t_r)
    story.append(Spacer(1, 0.4*cm))
    story.append(p('<i>Terima kasih! Setiap pertanyaan yang kamu ajukan adalah tanda bahwa otakmu sedang tumbuh.</i>', 'body', alignment=1, fontName='Helvetica-Bold', textColor=TEAL))

    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print('DONE')

build()
