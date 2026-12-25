"""Semua anggapan. Perusahaan, cabang, dan 120 karyawan fiktif; nilai dan hasil uji coba dibuat dengan simulasi."""
BENIH = 20261229
CABANG = ["Surabaya Barat", "Surabaya Timur", "Sidoarjo", "Gresik", "Mojokerto", "Malang", "Kediri", "Madiun", "Bojonegoro", "Probolinggo", "Jember", "Banyuwangi"]
# keterampilan: tim, tes pengetahuan, nilai praktik saat diamati, standar, data cabang, hasil, sasaran, satuan, sebab utama di luar kemampuan
KETERAMPILAN = {
    "Membuka percakapan": ("Sales", 83, 79, 75, "Pengunjung yang mau duduk dan bicara", 71, 70, "%", ""),
    "Menggali kebutuhan": ("Sales", 77, 47, 75, "Pertanyaan terbuka per percakapan", 1.6, 5, "kali", ""),
    "Menjelaskan produk": ("Sales", 86, 81, 75, "Penjelasan produk yang benar", 88, 85, "%", ""),
    "Mengajak uji kendara": ("Sales", 81, 76, 75, "Pengunjung yang uji kendara", 19, 35, "%", "Hanya satu mobil uji untuk tiap cabang, terpakai 4 jam sehari untuk antar surat"),
    "Menjawab keberatan harga": ("Sales", 59, 49, 75, "Diskon disebut dalam 5 menit pertama", 44, 15, "%", ""),
    "Menindaklanjuti calon pembeli": ("Sales", 84, 78, 75, "Dihubungi lagi dalam 24 jam", 38, 90, "%", "Daftar calon pembeli dibagi pukul 17.00, saat tim sales sudah pulang"),
    "Memeriksa kelengkapan berkas": ("Administrasi", 57, 61, 80, "Berkas yang kembali karena kurang", 23, 5, "%", ""),
    "Memasukkan data pesanan": ("Administrasi", 88, 86, 80, "Pesanan dengan salah ketik", 14, 3, "%", "Data yang sama diketik di tiga formulir"),
    "Memberi kabar ke pembeli": ("Administrasi", 79, 58, 80, "Pembeli yang menelepon menanyakan status", 41, 15, "%", ""),
    "Menerima keluhan": ("Administrasi", 82, 80, 80, "Keluhan selesai dalam 3 hari", 84, 80, "%", ""),
}
SALES, ADMIN = 8, 2                  # orang per cabang
SIMPANG_ORANG, SIMPANG_CABANG = 9.5, 5.0
# uji coba kelas "Tanya dulu": 24 sales ikut, 24 sales pembanding di cabang lain
UJI = dict(tanya=(1.6, 4.4, 1.8), diskon=(.44, .21, .41), beli=(.112, .139, .114))      # sebelum, sesudah kelas (8 minggu), sesudah pada pembanding
PERCAKAPAN = 60                      # percakapan yang dicatat per orang per masa
