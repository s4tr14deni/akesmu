# Aplikasi Absensi - Akademi Kesehatan Muhammadiyah Temanggung (Prodi D3 RM & IK)
Ringkasan: project full-stack (FastAPI + MongoDB backend, React PWA + Tailwind frontend) untuk absensi menggunakan QR code dinamis.

## Apa yang sudah saya buat (seed + skeleton)
- `students.csv` : daftar 48 mahasiswa (NIM, Name, Email, Username, DefaultPassword)
- `seed_db.py` : script untuk men-seed MongoDB (buat akun user + entry student). Password disimpan sebagai bcrypt hash; field `must_change_password` = true.
- `backend/main.py` : skeleton FastAPI app (lihat file).
- `openapi.yaml` : minimal OpenAPI spec skeleton.
- contoh unit test dan E2E skeleton di `/tests`.

## Cara pakai cepat (backend)
1. Siapkan MongoDB dan catat MONGO_URI.
2. Copy `students.csv` ke server (atau gunakan path absolute).
3. Jalankan: `python seed_db.py --mongo-uri mongodb://localhost:27017 --db akes_absensi --csv students.csv`
4. Install backend deps: `pip install -r backend/requirements.txt`
5. Jalankan server (development): `uvicorn backend.main:app --reload --port 8000`

## Acceptance tests (manual)
- `GET /students` mengembalikan 48 baris.
- Mahasiswa bisa login dengan username=NIM dan default password (contoh: Dinda1020 untuk NIM 1202301020).
- Admin buat sesi → QR muncul (5 menit) → mahasiswa scan → tercatat.

Lihat file `backend/main.py` dan `openapi.yaml` untuk endpoint dan spesifikasi.
