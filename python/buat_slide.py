"""files/slide-tanya-dulu.pptx: 12 slide dengan catatan trainer. Semua teks dan bentuk bisa diubah di PowerPoint."""
from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor as W
from pptx.enum.shapes import MSO_SHAPE as B
from pptx.enum.text import MSO_ANCHOR as V, PP_ALIGN as R_
from pptx.util import Inches as I, Pt
A, K, T, P, D, M = (W.from_string(x) for x in ("6B1E3F", "FFCF3F", "24121B", "FFFFFF", "1F7A5C", "F4E6EC")); F = "Gill Sans MT"
p = Presentation(); p.slide_width, p.slide_height = I(13.333), I(7.5)
def s(warna=P, catatan=""): x = p.slides.add_slide(p.slide_layouts[5]); x.background.fill.solid(); x.background.fill.fore_color.rgb = warna; x.notes_slide.notes_text_frame.text = catatan; return x
def judul(x, t, w=A, uk=40, l=.7, a=.5, lb=11.9, tg=1.5): j = x.shapes.title; j.left, j.top, j.width, j.height = I(l), I(a), I(lb), I(tg); isi(j.text_frame, [t], uk, w, True, V.TOP)
def isi(f, baris, uk=22, w=T, tebal=False, jangkar=V.TOP, rata=R_.LEFT, jarak=6):
    f.word_wrap = True; f.vertical_anchor = jangkar; f.margin_left = f.margin_right = I(.05); f.margin_top = f.margin_bottom = I(.03)
    for i, b in enumerate(baris):
        q = f.paragraphs[0] if i == 0 else f.add_paragraph(); q.alignment = rata; q.space_after = Pt(jarak); q.line_spacing = .95
        for t, tb in ([(b, tebal)] if isinstance(b, str) else b): r = q.add_run(); r.text = t; r.font.size, r.font.name, r.font.bold = Pt(uk), F, tb; r.font.color.rgb = w
def teks(x, l, a, lb, tg, baris, uk=22, w=T, tebal=False, jangkar=V.TOP, rata=R_.LEFT, jarak=6): b = x.shapes.add_textbox(I(l), I(a), I(lb), I(tg)); isi(b.text_frame, baris if isinstance(baris, list) else [baris], uk, w, tebal, jangkar, rata, jarak); return b
def kotak(x, l, a, lb, tg, warna, bentuk=B.RECTANGLE, baris=None, uk=22, w=T, tebal=False, rata=R_.CENTER, putar=0):
    b = x.shapes.add_shape(bentuk, I(l), I(a), I(lb), I(tg)); b.fill.solid(); b.fill.fore_color.rgb = warna; b.line.fill.background(); b.shadow.inherit = False; b.rotation = putar
    if baris: isi(b.text_frame, baris if isinstance(baris, list) else [baris], uk, w, tebal, V.MIDDLE, rata)
    return b
x = s(A, "Mulai tepat pukul 08.00 dengan permainan tebak barang. Slide ini tampil selama peserta masuk."); judul(x, "Tanya dulu, baru tawarkan", P, 66, .8, 1.5, 6.6, 3.2); teks(x, .8, 5.2, 6, 1, "Kelas satu hari untuk tim sales", 24, K)
c = kotak(x, 7.6, 1.1, 4.9, 2.2, K, B.ROUNDED_RECTANGULAR_CALLOUT, "Sehari-hari dipakai untuk apa, Bu?", 28, T, True); c.adjustments[0], c.adjustments[1] = -.32, .68; c = kotak(x, 8.3, 4.1, 4.3, 1.9, P, B.ROUNDED_RECTANGULAR_CALLOUT, "Antar katering, tiap subuh.", 26, A, True); c.adjustments[0], c.adjustments[1] = .34, .7
x = s(P, "Jangan menyebut nama cabang atau orang. Tanyakan: menurut Anda, mengapa jaraknya sejauh ini? Tulis semua jawaban di kertas besar."); judul(x, "Kita tahu caranya, tetapi di depan pembeli sering terlewat")
for i, (n, v, w) in enumerate((("Nilai tes", 74, A), ("Nilai saat diamati di cabang", 46, K))): teks(x, .7, 2.55 + i * 1.9, 8, .6, n, 26, T, True); kotak(x, .75, 3.15 + i * 1.9, v / 100 * 9.6, .95, w); teks(x, .75 + v / 100 * 9.6 + .15, 3.05 + i * 1.9, 1.8, 1, str(v), 48, A, True)
teks(x, .7, 6.65, 11, .5, "Menggali kebutuhan, 96 orang dari 12 cabang. Standar 75.", 18)
x = s(P, "Beri waktu dua menit untuk melihat gambar ini sebelum bicara. Lalu tanyakan: apa yang belum kita ketahui tentang pembeli pada menit kelima?"); judul(x, "Lima menit pertama: 1,6 pertanyaan, lalu 44% sudah bicara diskon"); kotak(x, .9, 4.2, 11.5, .12, T)
for i in range(6): teks(x, .45 + i * 2.3, 4.4, .9, .5, f"{i}", 20, T, False, V.TOP, R_.CENTER)
teks(x, 5.9, 4.85, 1.6, .5, "menit", 18, T, False, V.TOP, R_.CENTER)
for i, (m, t, w, q) in enumerate(((.1, "Mau cari tipe apa?", M, A), (1.45, "Sudah pernah lihat brosurnya?", M, A), (3.1, "Sekarang ada diskon, Pak", K, T))): b = kotak(x, .9 + m * 2.3, 2.75, 2.7, 1.05, w, B.RECTANGULAR_CALLOUT, t, 19, q, True); b.adjustments[0], b.adjustments[1] = -.3, .82
teks(x, .7, 5.75, 11.8, 1, "Dua pertanyaan di depan bisa dijawab dengan satu kata. Pembeli belum bercerita apa pun.", 24)
x = s(D, "Putar tiga menit pertama. Putar ulang dan hentikan setiap ada kesempatan bertanya. Rekaman sudah disamarkan."); judul(x, "Dengarkan tiga menit. Di mana kesempatan bertanya yang lewat?", P, 44); kotak(x, .8, 3.1, 5.6, 2.9, P, B.RECTANGLE, [[("Baris kiri", True)], "Hitung pertanyaan. Tandai yang terbuka."], 28, T); kotak(x, 6.9, 3.1, 5.6, 2.9, K, B.RECTANGLE, [[("Baris kanan", True)], "Catat kebutuhan yang disebut pembeli tetapi tidak ditanya lagi."], 28, T)
x = s(P, "Jelaskan paling lama 10 menit. Setelah itu peserta menulis kalimatnya sendiri di kartu tanya."); judul(x, "Lima hal yang membuat pembeli bercerita", tg=1)
for i, (a, b) in enumerate((("Pemakaian", "Sehari-hari dipakai untuk apa, Pak?"), ("Orang", "Siapa saja yang biasanya ikut naik?"), ("Kebiasaan", "Dari kendaraan sekarang, apa yang paling Ibu suka?"), ("Kekhawatiran", "Apa yang membuat Bapak masih ragu?"), ("Keputusan", "Siapa lagi yang perlu melihat sebelum memutuskan?"))): kotak(x, .75, 1.72 + i * 1.08, 3.1, .92, A, B.RECTANGLE, a, 25, P, True); kotak(x, 3.85, 1.72 + i * 1.08, 8.7, .92, M, B.RECTANGLE, "  " + b, 24, T, False, R_.LEFT)
x = s(P, "Minta peserta mengubah tiga pertanyaan lain yang biasa mereka pakai."); judul(x, "Ubah sedikit, jawabannya jauh lebih panjang", tg=1); teks(x, .75, 1.75, 5.4, .6, "Dijawab satu kata", 24, T, True); teks(x, 6.95, 1.75, 5.6, .6, "Dijawab dengan cerita", 24, A, True)
for i, (a, b) in enumerate((("Cari yang tujuh penumpang?", "Biasanya pergi dengan siapa saja?"), ("Mau yang matik?", "Jalan yang paling sering dilewati seperti apa?"), ("Budgetnya berapa?", "Cicilan yang nyaman kira-kira di angka berapa?"))): kotak(x, .75, 2.4 + i * 1.5, 5.2, 1.2, M, B.RECTANGLE, a, 23); kotak(x, 6.15, 2.72 + i * 1.5, .6, .55, K, B.RIGHT_ARROW); kotak(x, 6.95, 2.4 + i * 1.5, 5.6, 1.2, A, B.RECTANGLE, b, 23, P, True)
x = s(K, "Peragakan 3 menit dengan satu sukarelawan, termasuk satu kesalahan yang disengaja. Pukul peluit setiap pergantian."); judul(x, "Latihan peran: tiga kursi, bergantian", T, 44)
for i, (a, b) in enumerate((("Sales", "Bertanya. Belum menunjuk produk."), ("Pembeli", "Buka bagian bawah kartu hanya bila ditanya dengan tepat."), ("Pengamat", "Tulis kalimat yang terdengar, beri nilai 0, 1, atau 2."))): kotak(x, .8 + i * 4.02, 2.3, 3.7, 2.9, P, B.RECTANGLE, [[(a, True)], b], 25)
teks(x, .8, 5.65, 11.8, 1, "4 menit berperan, 3 menit umpan balik, lalu tukar kursi", 32, T, True)
x = s(P, "Jaga urutannya. Bila pengamat bicara lebih dulu, sales akan membela diri dan pembeli tidak sempat bercerita."); judul(x, "Umpan balik: pembeli bicara lebih dulu", tg=1)
for i, (a, b) in enumerate((("Pembeli", "Apa yang belum sempat saya ceritakan"), ("Sales", "Satu hal yang sudah pas, satu yang ingin diulang"), ("Pengamat", "Bacakan kalimat yang tercatat, tanpa menilai orangnya"))): kotak(x, .8, 2.05 + i * 1.6, 1.15, 1.15, [K, A, D][i], B.OVAL, str(i + 1), 34, [T, P, P][i], True); teks(x, 2.3, 2 + i * 1.6, 10, 1.25, [[(a, True)], b], 26, jangkar=V.MIDDLE, jarak=2)
x = s(P, "Peserta sering takut kehilangan pembeli. Tegaskan bahwa harga tetap dijawab, hanya diikuti pertanyaan."); judul(x, "Bila harga ditanya di menit pertama", tg=1)
for i, (a, b, w, q) in enumerate((("Akui", "Boleh, Bu. Saya bantu hitungkan.", M, T), ("Sebut kisaran", "Tipe ini mulai dari dua ratusan juta.", M, T), ("Tanya lagi", "Supaya hitungannya pas, nanti lebih sering dipakai siapa?", A, P))): kotak(x, .8 + i * .75, 1.95 + i * 1.65, 10.3, 1.4, w, B.RECTANGLE, [[(a + ". ", True), (b, False)]], 27, q, False, R_.LEFT).text_frame.margin_left = I(.35)
x = s(A, "Trainer berkeliling dan mencatat contoh kalimat. Jangan memotong latihan."); judul(x, "Latihan kedua: pembeli langsung minta diskon", P, 48, tg=1.8); teks(x, .7, 2.6, 7.2, 3, ["Pembeli membuka dengan kalimat:", [("Ini bisa kurang berapa?", True)], "Sales memakai tiga langkah tadi, lalu mengajukan paling sedikit tiga pertanyaan."], 30, P, jarak=14); kotak(x, 9, 2.6, 3.4, 3.4, K, B.OVAL, [[("4", True)], "menit"], 44, T)
x = s(P, "Bagikan kartu pembeli baru. Yang belum mencapai 8 dijadwalkan pendampingan, bukan ditegur."); judul(x, "Latihan ketiga dinilai. Siap bila 8 dari 12", tg=1)
for i, t in enumerate(("Menanyakan untuk apa kendaraan dipakai", "Bertanya lagi dari jawaban pembeli", "Mengulang kebutuhan dengan kata sendiri", "Menawarkan paling banyak dua pilihan", "Menahan bicara harga sampai kebutuhan jelas", "Menutup dengan langkah berikutnya")):
    teks(x, .8, 1.75 + i * .85, 8.4, .7, t, 25, jangkar=V.MIDDLE)
    for j in range(3): kotak(x, 9.5 + j * 1.05, 1.8 + i * .85, .85, .62, [M, K, D][j], B.RECTANGLE, str(j), 20, [T, T, P][j], True)
teks(x, .8, 6.9, 11, .45, "0 tidak dilakukan, 1 sebagian, 2 jelas dilakukan", 17)
x = s(D, "Foto lembar janji dan kirim ke supervisor hari itu juga. Tutup tepat pukul 16.00."); judul(x, "Besok pagi, satu kebiasaan yang berubah", P, 48, tg=1.8)
for i, (a, b) in enumerate((("Saya akan", "satu hal, bukan lima"), ("Yang mengingatkan", "nama satu orang di cabang"), ("Dicek", "dua percakapan tiap pekan, empat pekan"))): kotak(x, .8 + i * 4.02, 2.9, 3.7, 2.6, P, B.RECTANGLE, [[(a, True)], b], 27)
o = Path(__file__).resolve().parent.parent / "files" / "slide-tanya-dulu.pptx"; p.core_properties.title, p.core_properties.author = "Tanya dulu, baru tawarkan", "Les' Aullian Achmad Argito"; p.save(o); print(len(p.slides))
