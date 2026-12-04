# website-v3: vossglobal.id dengan desain sampel v3

Situs lengkap vossglobal.id (9 halaman) dalam gaya sampel v3: krem hangat, navy, emas, Cormorant Garamond + Figtree.

- `index.html`: beranda dibangun ulang dari sampel v3, memuat semua fitur web live: Solusi, Kemitraan, VOSS Stay (dengan info VOSS Manajemen segera hadir), Cara kerja, Portofolio 18 properti dengan tautan Google Maps, rekam jejak okupansi, FAQ, form konsultasi ke WhatsApp (topik bisa pilih lebih dari satu), dan tombol WhatsApp melayang.
- Halaman dalam (`layanan`, `voss-stay`, `management-agreement`, `sewa-properti`, `channel-manager`, `pesan`, `kebijakan-privasi`, `syarat-ketentuan`): markup dan skrip asli tetap dipakai, tampilannya ditimpa `v3.css` (dimuat setelah `site.css`).
- Logo: `voss-logo-navy.png` di latar terang (header), `voss-logo-silver.png` di latar gelap (footer). Keduanya tanpa latar.
- Foto: folder `foto/`, sumber dan lisensinya di `foto/SUMBER-FOTO.md`.

Path memakai `/` di depan, jadi folder ini harus menjadi root situs saat di-deploy (seperti folder `website/`).
Folder `website/` tidak diubah dan tetap menjadi salinan web lama.
