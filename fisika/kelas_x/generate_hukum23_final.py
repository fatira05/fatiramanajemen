#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.units import cm
from pathlib import Path

OUT = Path('/home/ubuntu/materi_fisika/kelas_x/Hukum2_3_NLP_Modul_Final.pdf')

DARK = HexColor('#12324A')
TEAL = HexColor('#0B6E66')

ss = getSampleStyleSheet()
TITLE = ParagraphStyle('Title', parent=ss['Title'], fontName='Helvetica-Bold', fontSize=16, textColor=DARK, alignment=1)
H1 = ParagraphStyle('H1', parent=ss['Heading1'], fontName='Helvetica-Bold', fontSize=13, textColor=DARK)
H2 = ParagraphStyle('H2', parent=ss['Heading2'], fontName='Helvetica-Bold', fontSize=11, textColor=TEAL)
BODY = ParagraphStyle('Body', parent=ss['Normal'], fontName='Helvetica', fontSize=10, leading=13)
CODE = ParagraphStyle('Code', parent=ss['Normal'], fontName='Helvetica', fontSize=9, backColor=HexColor('#F5F7FA'))


def p(text, style=BODY):
    return Paragraph(text, style)

story = []

# Cover
story.append(Paragraph('MODUL AJAR: HUKUM II & HUKUM III NEWTON — Integrasi NLP pada Hukum II', TITLE))
story.append(Spacer(1, 0.25*cm))
story.append(p('Sekolah: SMAN 1 SINGKEP SELATAN'))
story.append(p('Guru: SOFIAN CHARISTIA, S.Pd'))
story.append(Spacer(1, 0.4*cm))

# Overview
story.append(Paragraph('Ringkasan', H1))
story.append(p('Modul singkat ini menyajikan: (1) pengertian dan rumus Hukum II Newton, (2) pengertian Hukum III Newton, (3) contoh soal terpilih dengan penyelesaian, (4) rancangan pembelajaran berbasis Taksonomi SOLO (multistruktural → relasional → extended), dan (5) integrasi teknik NLP untuk mendukung pembelajaran Hukum II agar siswa lebih percaya diri, fokus, dan mampu berpikir relasional.'))
story.append(Spacer(1, 0.3*cm))

# Hukum II
story.append(Paragraph('Hukum II Newton', H1))
story.append(p('Pernyataan singkat: Percepatan suatu benda berbanding lurus dengan resultan gaya yang bekerja padanya dan berbanding terbalik dengan massanya. Rumus: F_res = m a (vektor).'))
story.append(p('Notasi dan satuan: F dalam Newton (N), m dalam kilogram (kg), a dalam meter per sekon kuadrat (m/s^2).'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Interpretasi & aplikasi', H2))
story.append(p('1. Jika resultan gaya pada benda diketahui dan massanya diketahui, percepatan dapat dihitung: a = F_res / m.'))
story.append(p('2. Jika massa dan percepatan diketahui, gaya yang diperlukan adalah F = m a.'))
story.append(p('3. Untuk analisis dua dimensi, dekomposisikan gaya menjadi komponen x dan y: \nF_res,x = sum F_x; a_x = F_res,x / m; sama untuk sumbu y.'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Contoh Soal (Relasional) dan Pembahasan', H2))
story.append(p('Soal 1. Sebuah mobil bermassa 800 kg dikenai resultan gaya 2400 N ke arah horizontal. Tentukan percepatannya.'))
story.append(p('Pembahasan: a = F/m = 2400 / 800 = 3 m/s^2.'))
story.append(Spacer(1, 0.1*cm))
story.append(p('Soal 2. Benda bermassa 2 kg mengalami dua gaya pada sumbu x: F1 = 5 N (ke kanan) dan F2 = 3 N (ke kiri). Hitung percepatan dan arah gerak.'))
story.append(p('Pembahasan: F_res = 5 - 3 = 2 N (ke kanan). a = 2 / 2 = 1 m/s^2 ke arah kanan.'))
story.append(PageBreak())

# Hukum III
story.append(Paragraph('Hukum III Newton', H1))
story.append(p('Pernyataan: Untuk setiap aksi selalu ada reaksi yang sama besar dan berlawanan arah. Jika benda A memberi gaya pada benda B, maka B memberi gaya balik pada A dengan besar sama tetapi arah berlawanan.'))
story.append(p('Contoh aplikasi: recoil pada senapan, pasangan gaya normal antara dua permukaan, gaya yang dirasakan saat berjalan (kaki menekan tanah, tanah mendorong kembali).'))
story.append(Spacer(1, 0.2*cm))
story.append(p('Catatan penting: pasangan aksi-reaksi bekerja pada dua benda yang berbeda; pasangan ini tidak saling meniadakan karena bekerja pada objek berbeda.'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Contoh Soal Hukum III', H2))
story.append(p('Soal. Dua orang berdiri di atas skateboard yang berbeda. Mereka saling mendorong. Jelaskan mengapa kedua skateboard bergerak dengan kecepatan berbeda jika massanya berbeda, meskipun gaya aksi sama.' ))
story.append(p('Pembahasan singkat: gaya aksi pada B sama besar dengan gaya reaksi pada A. Tetapi akselerasi tiap skateboard berbeda karena a = F/m; massa berbeda → a berbeda.'))
story.append(PageBreak())

# Pembelajaran (SOLO)
story.append(Paragraph('Rancangan Pembelajaran (SOLO-based)', H1))
story.append(p('Pendekatan: mulai dari Multistruktural (memastikan bank pengetahuan) → Relasional (target utama: siswa mampu menjelaskan hubungan antara F, m, a) → Extended Abstract untuk siswa yang siap.'))
story.append(p('Alokasi: 3 pertemuan (total 6 JP) direkomendasikan. Pertemuan 1: pengenalan & TP1; Pertemuan 2: TP2 (relasional) + percobaan; Pertemuan 3: penguatan + tugas EA.'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Contoh TP & KKTP (ringkas)', H2))
story.append(p('TP1: Mengidentifikasi konsep gaya, massa, percepatan. KKTP: Menyebutkan F=ma, satuan, dimensi.'))
story.append(p('TP2: Menjelaskan penggunaan F=ma dalam kasus 1D dan 2D. KKTP: Menghitung resultan gaya dan percepatan; menganalisis komponen.'))
story.append(p('TP3: Menganalisis situasi nyata dan merancang percobaan sederhana untuk menguji F=ma. KKTP: Mendesain percobaan, mengukur, menghitung ketidakpastian, menarik simpulan.'))
story.append(PageBreak())

# Integrasi NLP untuk Hukum II
story.append(Paragraph('Integrasi Teknik NLP pada Pengajaran Hukum II', H1))
story.append(p('Tujuan: mengurangi kecemasan, meningkatkan keterlibatan, memperkuat bahasa berpikir, dan membantu siswa berpikir relasional. Teknik yang digunakan: Reframing, Anchoring, Language Patterns, VAK (Visual-Auditory-Kinesthetic).'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Struktur Sesi (90 menit) Contoh', H2))
story.append(p('1) Pembukaan (10 menit): Anchor positif — mulai dengan soal cepat yang semua bisa jawab; gunakan frasa penguatan.'))
story.append(p('2) Aktivasi (15 menit): Multistruktural — identifikasi definisi, satuan, contoh. Gunakan visual (diagram gaya).'))
story.append(p('3) Guided Reasoning (40 menit): Relasional — gunakan scaffolding, kelompok diskusi, dan leading questions untuk membangun alasan.'))
story.append(p('4) Percobaan Mini (15 menit): Kinesthetic — misal kereta mainan; ukur percepatan dan hubungkan ke F=ma.'))
story.append(p('5) Refleksi (10 menit): Exit ticket, pertanyaan relasional.'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Contoh Language Patterns untuk Guru', H2))
story.append(p('- Reframe: "Kalau terasa sulit, itu tanda kita sedang membangun otot berpikir."'))
story.append(p('- Leading question: "Jika kita gandakan gaya, apa yang terjadi pada percepatan? Jelaskan."'))
story.append(p('- Chunking: "Langkahnya: (1) identifikasi gaya, (2) hitung resultan, (3) bagi massa."'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Anchoring & VAK: Praktik', H2))
story.append(p('- Anchor: isyarat ketukan untuk memulai diskusi; bangun anchor saat suasana positif.'))
story.append(p('- VAK: sediakan diagram (visual), tanya jawab (auditory), dan percobaan sederhana (kinesthetic).'))
story.append(PageBreak())

# LKPD singkat dan soal
story.append(Paragraph('Contoh LKPD Singkat (Hukum II)', H1))
story.append(p('1) Identifikasi (Multistruktural): Balok 5 kg ditarik gaya 20 N ke kanan dan gaya gesek 4 N ke kiri. Hitung percepatannya.'))
story.append(p('2) Analisis (Relasional): Jika gaya ditingkatkan 2×, prediksi percepatan baru dan jelaskan rasionalnya.'))
story.append(p('3) Tantangan (Extended): Rancang percobaan sederhana untuk menunjukkan hubungan F ∝ a; sertakan variabel yang diukur dan cara kurangi kesalahan.'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Rubrik Singkat (SOLO-based)', H2))
story.append(p('- Unistruktural: menyebutkan rumus/satuan.'))
story.append(p('- Multistruktural: melakukan perhitungan benar namun langkah tidak menghubungkan konsep.'))
story.append(p('- Relasional: menjelaskan hubungan antara F, m, a dan memberikan argumen. (Target: 100)'))
story.append(p('- Extended: menerapkan konsep pada konteks baru, merancang prosedur, menganalisis kesalahan. (Bonus)'))
story.append(Spacer(1, 0.3*cm))

story.append(Paragraph('Soal Latihan Ringkas', H1))
story.append(p('1) (U) Sebutkan satuan SI gaya.'))
story.append(p('2) (M) Gaya 15 N bekerja pada massa 3 kg. Hitung percepatan.'))
story.append(p('3) (R) Anak mendorong gerobak massa 10 kg dengan gaya 20 N; hitung percepatan dan jelaskan pengaruh apabila massa menjadi 20 kg.'))
story.append(p('4) (EA) Rancang percobaan untuk menentukan slope pada grafik F vs a; jelaskan bagaimana mendapatkan ketidakpastian.'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Kunci Jawaban Ringkas', H2))
story.append(p('1) Newton (N). 2) a = 15 / 3 = 5 m/s^2. 3) a = 20 / 10 = 2 m/s^2; jika m = 20 kg maka a = 1 m/s^2.'))

# Build PDF

doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=2*cm, rightMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
doc.build(story)
print('DONE')
