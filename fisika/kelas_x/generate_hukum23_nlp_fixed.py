#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.units import cm
from pathlib import Path

OUT = Path('/home/ubuntu/materi_fisika/kelas_x/Hukum2_3_NLP_Modul.pdf')

DARK = HexColor('#12324A')
TEAL = HexColor('#4C86B8')

ss = getSampleStyleSheet()
TITLE = ParagraphStyle('Title', parent=ss['Title'], fontName='Helvetica-Bold', fontSize=16, textColor=DARK, alignment=1)
H1 = ParagraphStyle('H1', parent=ss['Heading1'], fontName='Helvetica-Bold', fontSize=13, textColor=DARK)
H2 = ParagraphStyle('H2', parent=ss['Heading2'], fontName='Helvetica-Bold', fontSize=11, textColor=TEAL)
BODY = ParagraphStyle('Body', parent=ss['Normal'], fontName='Helvetica', fontSize=10, leading=13)

def p(text, style=BODY):
    return Paragraph(text, style)

story = []
story.append(Paragraph('MODUL AJAR: HUKUM II & III NEWTON (Integrasi Teknik NLP untuk Hukum II)', TITLE))
story.append(Spacer(1, 0.3*cm))

story.append(Paragraph('Identitas', H1))
story.append(p('<b>Sekolah</b>: SMAN 1 SINGKEP SELATAN'))
story.append(p('<b>Guru</b>: Sofian Charistia, S.Pd'))
story.append(p('<b>Topik</b>: Hukum II Newton dan Hukum III Newton; integrasi NLP pada pembelajaran Hukum II'))
story.append(Spacer(1, 0.4*cm))

story.append(Paragraph('Ringkasan singkat', H1))
story.append(p('Modul ini menyajikan penjelasan konsep, penurunan, contoh soal, dan rancangan pembelajaran berbasiskan Taksonomi SOLO (multistruktural → relasional → extended). Bagian khusus menguraikan teknik-teknik NLP (Reframing, Anchoring, Language Patterns, VAK) untuk meningkatkan motivasi dan kemampuan reasoning siswa saat mempelajari Hukum II Newton.'))
story.append(Spacer(1, 0.3*cm))

# Hukum II
story.append(Paragraph('Hukum II Newton', H1))
story.append(p('<b>Pernyataan:</b> Percepatan suatu benda sebanding dengan resultan gaya yang bekerja padanya dan berbanding terbalik dengan massanya. Secara matematis:'))
story.append(p('<b>\(\vec{F}_{res} = m\vec{a}\)</b>'))
story.append(p('Keterangan: \(\vec{F}_{res}\) = resultan gaya (N); \(m\) = massa (kg); \(\vec{a}\) = percepatan (m/s²).'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Penurunan & Aplikasi singkat', H2))
story.append(p('Jika beberapa gaya bekerja pada benda, jumlah vektor gaya-gaya tersebut memberikan resultan: \(\vec{F}_{res} = \sum_i \vec{F}_i\). Maka \(m\vec{a} = \sum_i \vec{F}_i\). Aplikasi: menghitung percepatan, menentukan gaya yang diperlukan, analisis komponen gaya.'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Contoh Soal (Relasional)', H2))
story.append(p('1) Sebuah mobil bermassa 800 kg mendapat resultan gaya horizontal 2400 N. Tentukan percepatannya.

<b>Penyelesaian:</b> \(a = F/m = 2400/800 = 3\ \mathrm{m/s^2}\).'))
story.append(Spacer(1, 0.2*cm))
story.append(p('2) Suatu benda bermassa 2 kg dipengaruhi dua gaya: \(\vec{F}_1 = 5\ \hat{i}\,\mathrm{N}\) dan \(\vec{F}_2 = -3\ \hat{i}\,\mathrm{N}\). Hitung percepatan.

<b>Penyelesaian:</b> \(F_{res}=5-3=2\ N\) sehingga \(a=2/2=1\ \mathrm{m/s^2}\) ke arah +x.'))
story.append(PageBreak())

# Hukum III
story.append(Paragraph('Hukum III Newton', H1))
story.append(p('<b>Pernyataan:</b> Untuk setiap aksi selalu ada reaksi yang sama besar tetapi berlawanan arah. Jika benda A memberikan gaya \(\vec{F}_{A\to B}\) pada benda B, maka benda B memberikan gaya \(\vec{F}_{B\to A} = -\vec{F}_{A\to B}\) pada A.'))
story.append(Spacer(1, 0.2*cm))
story.append(Paragraph('Contoh & Aplikasi', H2))
story.append(p('- Recoil senapan: peluru melaju maju, senapan terdorong mundur.'))
story.append(p('- Interaksi normal dan gaya gesek: pasangan aksi-reaksi pada dua permukaan yang berinteraksi.'))
story.append(Spacer(1, 0.3*cm))

# Pembelajaran SOLO
story.append(Paragraph('Rancangan Pembelajaran Berdasarkan Taksonomi SOLO', H1))
story.append(p('Target: mayoritas siswa mencapai level Relasional untuk TP terkait Hukum II dan Hukum III. Mulai pembelajaran dari Multistruktural, bangun ke Relasional; siswa yang siap dapat bekerja hingga Extended Abstract.'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Contoh TP & KKTP (Hukum II)', H2))
story.append(p('<b>TP1:</b> Mengidentifikasi konsep gaya, massa, percepatan; menyebutkan rumus dan satuan.\n<b>KKTP:</b> Menyebutkan \(F=ma\), satuan, dimensi.'))
story.append(p('<b>TP2:</b> Menjelaskan penggunaan \(F=ma\) menyelesaikan masalah 1D/2D; menganalisis komponen gaya.\n<b>KKTP:</b> Menghitung percepatan/resultan gaya; analisis komponen.'))
story.append(p('<b>TP3:</b> Menganalisis situasi nyata & merancang percobaan sederhana untuk menguji \(F=ma\).\n<b>KKTP:</b> Mendesain percobaan, mengolah data, menarik kesimpulan.'))
story.append(Spacer(1, 0.3*cm))

# NLP integration
story.append(Paragraph('Integrasi Teknik NLP untuk Hukum II', H1))
story.append(p('Tujuan: menurunkan kecemasan, meningkatkan keterlibatan, memperkuat pola bahasa berpikir (reasoning), dan memfasilitasi transfer konsep. Teknik: Reframing, Anchoring, Language Patterns, VAK.'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Struktur Sesi (90 menit) Contoh', H2))
story.append(p('<b>1) Pembukaan (10 menit)</b>: Anchor positif — soal cepat yang bisa diselesaikan semua siswa; afirmasi proses pembelajaran.'))
story.append(p('<b>2) Aktivasi & Pemanasan (15 menit)</b>: Multistruktural — identifikasi definisi, satuan, contoh; visual diagram gaya.'))
story.append(p('<b>3) Guided Reasoning (40 menit)</b>: Relasional — scaffolding bertahap: uraikan komponen gaya, bukti dimensi, diskusi kelompok; gunakan language patterns memancing "mengapa".'))
story.append(p('<b>4) Percobaan Mini (15 menit)</b>: Kinesthetic — misal kereta mainan di lintasan miring; ukur percepatan dan hubungkan ke \(F=ma\).'))
story.append(p('<b>5) Refleksi (10 menit)</b>: Exit ticket: jelaskan hubungan gaya, massa, percepatan dengan contoh nyata.'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Contoh Script Bahasa untuk Guru (Language Patterns)', H2))
story.append(p('1. Reframing: "Kalau terasa sulit, itu tanda kita sedang melatih otot berpikir — bukan bukti kegagalan."'))
story.append(p('2. Leading question: "Apa yang terjadi pada percepatan jika kita gandakan gaya sementara massa tetap? Mengapa?"'))
story.append(p('3. Chunking: "Uraikan langkah: (1) identifikasi gaya, (2) tentukan resultan, (3) bagi oleh massa."'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Anchoring Praktis & VAK', H2))
story.append(p('Gunakan isyarat fisik/verbal sebagai anchor. Aktifkan VAK: visual (diagram), auditory (diskusi), kinesthetic (percobaan).'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Contoh LKPD Singkat untuk Hukum II', H2))
story.append(p('1) Identifikasi: Balok 5 kg ditarik gaya 20 N ke kanan dan gaya gesek 4 N ke kiri. Hitung percepatan.'))
story.append(p('2) Analisis: Jika gaya ditingkatkan 2×, prediksi percepatan baru dan jelaskan.'))
story.append(p('3) Tantangan (EA): Rancang percobaan sederhana untuk menunjukkan hubungan F~a; jelaskan variabel dan cara kurangi kesalahan.'))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph('Penilaian & Rubrik (SOLO-based)', H2))
story.append(p('Unistruktural: menyebutkan rumus/satuan. Multistruktural: perhitungan benar tanpa hubungan konsep. Relasional: menjelaskan hubungan dan argumen (target 100). Extended: menerapkan konsep pada konteks baru (bonus).'))
story.append(Spacer(1, 0.3*cm))

story.append(Paragraph('Kumpulan Soal Latihan (Ringkas)', H1))
story.append(p('1) (U) Sebutkan satuan SI untuk gaya.'))
story.append(p('2) (M) Gaya 15 N bekerja pada massa 3 kg. Hitung percepatan.'))
story.append(p('3) (R) Anak mendorong gerobak massa 10 kg dengan gaya 20 N; hitung percepatan dan jelaskan pengaruh massa bertambah menjadi 20 kg.'))
story.append(p('4) (EA) Rancang percobaan untuk mengidentifikasi konstanta proporsional antara F dan a; jelaskan kuantifikasi ketidakpastian.'))
story.append(Spacer(1, 0.3*cm))

story.append(Paragraph('Kunci Jawaban Singkat', H2))
story.append(p('1) N. 2) a = 15/3 = 5 m/s². 3) a = 20/10 = 2 m/s²; jika m=20 kg, a = 1 m/s². 4) Variasikan gaya pada massa tetap; plot F vs a; slope ≈ m; gunakan regresi untuk ketidakpastian.'))

# Build PDF

doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=2*cm, rightMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
doc.build(story)
print('DONE')
