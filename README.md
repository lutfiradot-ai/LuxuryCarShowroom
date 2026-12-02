# Luxury Car Showroom (Android / Kivy)

Proyek awal aplikasi kasir showroom mobil untuk Android.

## Fitur
- Katalog 116 model mobil, pencarian nama/merek, dan filter merek.
- Keranjang dengan tombol tambah/kurang jumlah.
- Diskon simulasi 10% jika subtotal minimal Rp50.000.
- Pembayaran tunai dan perhitungan kembalian.
- Riwayat transaksi disimpan lokal dengan SQLite.
- Struk PDF dibuat di folder privat aplikasi.

## Catatan foto mobil
Aplikasi akan menampilkan foto lokal bila file tersedia dengan pola:
`assets/cars/001.jpg`, `assets/cars/002.jpg`, ... `assets/cars/116.jpg`.

Folder foto sengaja tidak diisi foto acak atau foto berhak cipta. Tambahkan foto mobil yang kamu punya izin untuk gunakan. Tanpa foto, aplikasi menampilkan panel placeholder.

## Harga
Semua harga dalam katalog adalah angka simulasi untuk demonstrasi, bukan penawaran atau harga resmi dealer. Periksa kembali harga sebelum digunakan untuk transaksi nyata.

## Build APK lewat GitHub dari HP
1. Buat akun / masuk ke GitHub.
2. Buat repository baru bernama `LuxuryCarShowroom`.
3. Upload seluruh isi ZIP ini ke repository (pastikan folder `.github/workflows` ikut terunggah).
4. Buka tab **Actions** di repository.
5. Pilih workflow **Build Luxury Car Showroom APK**.
6. Tekan **Run workflow** dan tunggu sampai selesai.
7. Buka hasil workflow yang berhasil, lalu unduh artifact `luxury-car-showroom-debug-apk`.
8. Ekstrak ZIP artifact dan instal file APK di Android.

## Penting
- Build pertama bisa memerlukan waktu cukup lama.
- Jika GitHub meminta izin menjalankan Actions, aktifkan Actions untuk repository tersebut.
- Build ini menghasilkan APK debug untuk uji coba, bukan APK release yang ditandatangani untuk distribusi publik.
- Riwayat dan PDF tersimpan dalam penyimpanan privat aplikasi. Pada versi awal ini, belum ada tombol berbagi/ekspor PDF ke folder Download.
- Untuk hasil terbaik, gunakan perangkat Android arm64.
