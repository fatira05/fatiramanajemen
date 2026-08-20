#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.units import cm
from pathlib import Path

OUT = Path('/home/ubuntu/materi_fisika/kelas_x/Hukum2_3_NLP_Modul.pdf')

DARK = HexColor('#12324A')
MID = HexColor('#2D5B7A')
TEAL = HexColor('#4C86B8')

ss = getSampleStyleSheet()
TITLE = ParagraphStyle('Title', parent=ss['Title'], fontName='Helvetica-Bold', fontSize=18, textColor=DARK, alignment=1)
H1 = ParagraphStyle('H1', parent=ss['Heading1'], fontName='Helvetica-Bold', fontSize=13, textColor=DARK)
H2 = ParagraphStyle('H2', parent=ss['Heading2'], fontName='Helvetica-Bold', fontSize=11, textColor=TEAL)
BODY = ParagraphStyle('Body', parent=ss['Normal'], fontName='Helvetica', fontSize=10, leading=13)
CODE = ParagraphStyle('Code', parent=ss['Normal'], fontName='Helvetica', fontSize=9, backColor=HexColor('#F5F7FA'))

def p(text, style=BODY):
    return Paragraph(text, style)

story = []

story.append(Paragraph('MODUL AJAR: HUKUM II & III NEWTON
(Dengan Integrasi Teknik NLP untuk Pengajaran Hukum II)', TITLE))
story.append(Spacer(1, 0.4*cm))

# Identitas
story.append(p('<b>Sekolah</b>: SMAN 1 SINGKEP SELATAN'))
story.append(p('<b>Guru</b>: SOFIAN CHARISTIA, S.Pd'))
story.append(p('<b>Topik</b>: Hukum II dan Hukum III Newton; Integrasi NLP pada pembelajaran Hukum II'))
story.append(Spacer(1, 0.4*cm))

# Overview
story.append(Paragraph('Ringkasan', H1))
story.append(p('Dokumen ini memuat materi ringkas Hukum II Newton dan Hukum III Newton untuk siswa SMA, contoh soal, strategi pembelajaran berlandaskan Taksonomi SOLO (multistruktural → relasional → extended jika memungkinkan), serta panduan mengintegrasikan teknik Neuro-Linguistic Programming (NLP) dalam pengajaran Hukum II untuk meningkatkan motivasi, bahasa berpikir, dan keterlibatan siswa.'))
story.append(Spacer(1, 0.3*cm))

# Hukum II
story.append(Paragraph('Hukum II Newton', H1))
story.append(p('<b>Pernyataan:</b> Percepatan suatu benda berbanding lurus dengan resultan gaya yang bekerja padanya dan berbanding terbalik dengan massanya. Secara matematis:'))
story.append(p('<b>\(\vec{F}_{res} = m\vec{a}\)</b>', BODY))
story.append(p('Keterangan: \(\vec{F}_{res}\) = resultan gaya (N), \(m\) = massa (kg), \(\vec{a}\) = percepatan (m/s²).'))
story.append(Spacer(1,0.2*cm))

story.append(Paragraph('Penurunan & Aplikasi', H2))
story.append(p('Jika beberapa gaya bekerja pada benda, jumlah vektor gaya-gaya tersebut memberikan resultan: \(\vec{F}_{res} = \sum_i \vec{F}_i\). Maka \(m\vec{a} = \sum_i \vec{F}_i\). Dari persamaan ini muncul beberapa aplikasi:'))
story.append(p('- Menentukan percepatan jika gaya dan massa diketahui.'))
story.append(p('- Menentukan gaya jika massa dan percepatan diketahui.'))
story.append(p('- Analisis arah gaya melalui komponen vektor pada sumbu x dan y.'))
story.append(Spacer(1,0.2*cm))

story.append(Paragraph('Contoh Soal (Relasional)', H2))
story.append(p('1) Sebuah mobil bermassa 800 kg mengalami resultan gaya horizontal 2400 N. Tentukan percepatannya.'))
story.append(p('<b>Penyelesaian:</b> \(a = F/m = 2400/800 = 3\ \mathrm{m/s^2}\).'))
story.append(Spacer(1,0.2*cm))
story.append(p('2) Sebuah benda massa 2 kg dipengaruhi dua gaya: \(\vec{F}_1 = 5\ \hat{i}\,\mathrm{N}\) dan \(\vec{F}_2 = -3\ \hat{i}\,\mathrm{N}\). Hitung percepatan benda.'))
story.append(p('<b>Penyelesaian:</b> \(F_{res} = 5 + (-3) = 2\ N\), sehingga \(a = F/m = 2/2 = 1\ \mathrm{m/s^2}\) ke arah +x.'))
story.append(Spacer(1,0.3*cm))

# Hukum III
story.append(Paragraph('Hukum III Newton', H1))
story.append(p('<b>Pernyataan:</b> Untuk setiap aksi selalu ada reaksi yang sama besar tetapi berlawanan arah. Jika benda A memberikan gaya \(\vec{F}_{A\to B}\) pada benda B, maka benda B memberikan gaya \(\vec{F}_{B\to A} = -\vec{F}_{A\to B}\) pada A.'))
story.append(Spacer(1,0.2*cm))
story.append(Paragraph('Contoh & Aplikasi', H2))
story.append(p('- Recoil pada senapan: peluru memancar maju; senapan terdorong ke belakang dengan momentum yang sama besar tetapi berlawanan arah.'))
story.append(p('- Gaya normal antara dua permukaan; gaya gesek sebagai pasangan aksi-reaksi (dalam konteks interaksi).'))
story.append(Spacer(1,0.2*cm))
story.append(p('Contoh Soal: Dua orang saling mendorong pada skateboard yang berbeda massa; analisis gerak keduanya berdasarkan aksi-reaksi dan kekekalan momentum (untuk sistem tertutup).'))
story.append(Spacer(1,0.3*cm))

# Pembelajaran & SOLO
story.append(Paragraph('Rancangan Pembelajaran Berbasis SOLO (Multistruktural → Relasional → Extended)', H1))
story.append(p('Target utama: siswa mencapai level Relasional untuk TP terkait Hukum II dan III. Jika memungkinkan, siswa yang lebih mampu diberi tugas Extended Abstract.'))
story.append(Spacer(1,0.1*cm))

story.append(Paragraph('TP & KKTP (Contoh) - Hukum II', H2))
story.append(p('<b>TP1:</b> Mengidentifikasi konsep gaya, massa, percepatan, dan hubungan matematisnya.\n<b>KKTP:</b> Menyebutkan rumus \(F=ma\), satuan, dan dimensi.'))
story.append(p('<b>TP2:</b> Menjelaskan penggunaan \(F=ma\) untuk menyelesaikan masalah satu dimensi dan dua dimensi.\n<b>KKTP:</b> Menghitung percepatan/resultan gaya; menganalisis komponen gaya.'))
story.append(p('<b>TP3:</b> Menganalisis situasi nyata dan merancang percobaan sederhana untuk menguji \(F=ma\).\n<b>KKTP:</b> Mendesain percobaan, mengukur, mengolah data, dan menarik kesimpulan.'))
story.append(Spacer(1,0.3*cm))

# NLP Integration for Hukum II
story.append(Paragraph('Integrasi Teknik NLP pada Pengajaran Hukum II Newton', H1))
story.append(p('Tujuan integrasi NLP: menurunkan kecemasan, meningkatkan keterlibatan, memperkuat pola bahasa berpikir (reasoning), dan memfasilitasi transfer konsep. Teknik yang digunakan: Reframing, Anchoring, Language Patterns, dan VAK (Visual-Auditory-Kinesthetic).'))
story.append(Spacer(1,0.1*cm))

story.append(Paragraph('Struktur Sesi (90 menit) — contoh', H2))
story.append(p('<b>1) Pembukaan (10 menit)</b> - Anchor positif: mulai dengan "kemenangan kecil" (soal cepat) dan afirmasi. Contoh frasa guru: "Kita pecahkan ini bersama—langkah demi langkah."'))
story.append(p('<b>2) Aktivasi & Pemanasan (15 menit)</b> - Multistruktural: identifikasi definisi, satuan, dan contoh. Gunakan visual (diagram gaya) dan anchoring sederhana (mis. ketukan meja sebagai isyarat fokus).'))
story.append(p('<b>3) Guided Reasoning (40 menit)</b> - Relasional: gunakan scaffolding bertahap: pecah bukti dimensi, uraikan komponen gaya, diskusi kelompok. Gunakan language patterns yang memicu "mengapa" dan asumsi terbalik (reframe).'))
story.append(p('<b>4) Percobaan Mini (15 menit)</b> - Kinesthetic: dorong siswa melakukan pengukuran percepatan pada gerak sesaat (mis. kereta mainan di lintasan miring kecil) lalu hubungkan dengan \(F=ma\).'))
story.append(p('<b>5) Refleksi & Exit Ticket (10 menit)</b> - Tanya satu pertanyaan relasional: "Jelaskan dengan kata-katamu hubungan antara gaya, massa, dan percepatan. Berikan contoh nyata."'))
story.append(Spacer(1,0.2*cm))

story.append(Paragraph('Contoh Script Bahasa (Language Patterns) untuk Guru', H2))
story.append(p('1. Reframing: "Kalau terasa sulit, itu tanda kita sedang melatih otot berpikir — bukan bukti kegagalan."'))
story.append(p('2. Leading questions: "Apa yang akan terjadi pada percepatan jika kita gandakan gaya sementara massa tetap? Mengapa?"'))
story.append(p('3. Chunking: "Mari kita uraikan langkahnya: (1) identifikasi gaya, (2) tentukan resultan, (3) bagi oleh massa."'))
story.append(Spacer(1,0.2*cm))

story.append(Paragraph('Anchoring Praktis', H2))
story.append(p('Gunakan isyarat fisik/verbal untuk menandai keadaan fokus atau pemrosesan: misalnya ketukan 2 kali di meja → tanda diskusi kelompok dimulai; ketukan 1 kali → kembali ke instruksi guru. Lakukan anchor saat suasana positif sehingga saat di-activate, suasana tersebut muncul kembali.'))
story.append(Spacer(1,0.2*cm))

story.append(Paragraph('VAK Activities untuk Hukum II', H2))
story.append(p('- Visual: diagram gaya, video slow-motion tumbukan, grafik F vs a.'))
story.append(p('- Auditory: diskusi berpanduan, guru membaca langkah reasoning, tanya jawab berulang.'))
story.append(p('- Kinesthetic: percobaan sederhana (kereta mainan, timbangan pegas, troli), manipulatif massa dan gaya).'))
story.append(Spacer(1,0.2*cm))

story.append(Paragraph('Contoh LKPD Singkat (untuk Hukum II)', H2))
story.append(p('1) Identifikasi: Sebuah balok 5 kg ditarik gaya 20 N ke kanan dan gaya gesek 4 N ke kiri. Hitung percepatannya.'))
story.append(p('2) Analisis: Jika gaya ditingkatkan dua kali lipat, prediksikan percepatan baru dan jelaskan rasionalnya.'))
story.append(p('3) Tantangan (EA): Rancang prosedur percobaan untuk menunjukkan hubungan F~a dengan alat sederhana. Sertakan variabel yang diukur dan cara mengurangi kesalahan.'))
story.append(Spacer(1,0.2*cm))

story.append(Paragraph('Penilaian & Rubrik (SOLO-based)', H2))
story.append(p('Unistruktural: menyebutkan rumus/satuan (skor rendah). Multistruktural: melakukan perhitungan benar namun langkah terputus. Relasional: menjelaskan hubungan dan memberikan argumen (target 100). Extended: menerapkan konsep pada konteks baru (bonus). Sertakan rubrik spesifik ketika menilai laporan percobaan.'))
story.append(Spacer(1,0.3*cm))

story.append(Paragraph('Kumpulan Soal Latihan (Pilihan)', H1))
story.append(p('1) (Unistruktural) Sebutkan satuan SI untuk gaya.'))
story.append(p('2) (Multistruktural) Sebuah gaya 15 N bekerja pada massa 3 kg. Hitung percepatannya.'))
story.append(p('3) (Relasional) Seorang anak mendorong gerobak bermassa 10 kg dengan gaya 20 N; diabaikan gesekan. Hitung percepatan, lalu jelaskan bagaimana percepatan berubah jika massa bertambah menjadi 20 kg.'))
story.append(p('4) (Extended) Rancang percobaan untuk mengidentifikasi konstanta proporsional antara force dan acceleration; jelaskan cara kuantifikasi ketidakpastian.'))
story.append(Spacer(1,0.3*cm))

story.append(Paragraph('Kunci Jawaban Singkat', H2))
story.append(p('1) N (Newton). 2) a = 15/3 = 5 m/s². 3) a = 20/10 = 2 m/s². Jika massa 20 kg, a = 20/20 = 1 m/s². 4) Lakukan variasi gaya pada massa tetap, ukur a; gunakan regresi linier F vs a, slope = m.'))
story.append(Spacer(1,0.3*cm))

story.append(Paragraph('Penutup & Saran untuk Guru', H1))
story.append(p('Gunakan NLP untuk membangun lingkungan emosional yang mendukung. Fokuskan usaha pada membantu siswa mencapai level Relasional untuk sebagian besar kelas. Gunakan scaffolding dan multiple representations. Beri umpan balik spesifik yang menargetkan proses berpikir, bukan hanya jawaban akhir.'))

# Build

doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=2*cm, rightMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
doc.build(story)
print('DONE')
