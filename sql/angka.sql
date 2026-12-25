-- keterampilan
WITH r AS (SELECT keterampilan, avg(tes) t, avg(praktik) p, count(*) orang FROM nilai GROUP BY 1), b AS (SELECT n.keterampilan, count(*) di_bawah FROM nilai n JOIN keterampilan k USING(keterampilan) WHERE n.praktik<k.standar GROUP BY 1)
SELECT k.keterampilan, k.tim, round(r.t) tes, round(r.p) praktik, k.standar, k.data_cabang, k.hasil, k.sasaran, k.satuan, k.sebab_lain, r.orang, b.di_bawah,
 CASE WHEN k.sebab_lain IS NOT NULL THEN 'Perbaiki cara kerja' WHEN r.p>=k.standar-1.5 THEN 'Sudah baik' WHEN r.t<65 THEN 'Kelas dan latihan' ELSE 'Latihan dan pendampingan' END keputusan
FROM keterampilan k JOIN r USING(keterampilan) JOIN b USING(keterampilan) ORDER BY k.tim DESC, r.p-k.standar;
-- cabang
SELECT cabang, round(avg(praktik) FILTER (keterampilan='Menggali kebutuhan'),0) gali, round(avg(praktik) FILTER (keterampilan='Menjawab keberatan harga'),0) harga, round(avg(praktik) FILTER (keterampilan='Memeriksa kelengkapan berkas'),0) berkas, round(avg(praktik) FILTER (keterampilan='Memberi kabar ke pembeli'),0) kabar FROM nilai GROUP BY 1 ORDER BY 2;
-- uji
SELECT kelompok, masa, count(DISTINCT karyawan) orang, sum(percakapan) percakapan, sum(pertanyaan_terbuka)/sum(percakapan) tanya, sum(diskon_5_menit)/sum(percakapan) diskon, sum(membeli)/sum(percakapan) beli FROM uji GROUP BY 1,2 ORDER BY 1,2 DESC;
-- masa
SELECT CASE WHEN masa_kerja_tahun<1 THEN 'di bawah 1 tahun' WHEN masa_kerja_tahun<4 THEN '1 sampai 4 tahun' ELSE 'lebih dari 4 tahun' END masa, count(DISTINCT karyawan) orang, round(avg(praktik),1) praktik FROM nilai JOIN karyawan USING(karyawan) WHERE keterampilan='Menggali kebutuhan' GROUP BY 1 ORDER BY 3;
