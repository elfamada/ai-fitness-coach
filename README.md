```markdown
# AI Fitness Coach: Real-Time Plank & Push-Up Corrector

Aplikasi desktop lokal yang memantau Anda saat melakukan *plank* dan *push-up*, serta memberikan koreksi suara secara *real-time* ketika postur Anda salah. Seluruh pemrosesan berjalan secara lokal di perangkat Anda (tanpa internet): **MediaPipe Pose** untuk pelacakan kerangka tulang (*skeleton tracking*), dan **pyttsx3** untuk suara *offline*.

## Kebaruan pada Versi Modifikasi 
Proyek ini merupakan pengembangan dari pelacak postur *plank* dasar dengan penambahan fitur berikut:
1. **Push-Up Repetition Counter:** Menghitung repetisi *push-up* secara otomatis berdasarkan analisis sudut persendian bahu, siku, dan pergelangan tangan.
2. **Offline Audio (Cross-Platform):** Mengganti API Gradium berbayar dengan `pyttsx3`. Aplikasi kini 100% gratis, tanpa *delay*, dan mendukung Windows, macOS, maupun Linux.
3. **Custom Session Timer:** Pengguna dapat memasukkan target waktu latihan sebelum mulai, lengkap dengan hitung mundur di layar.

## ⚙️ Cara Kerjanya

1. Menangkap *frame* video dari kamera Anda menggunakan OpenCV.
2. Menjalankan **MediaPipe Pose Landmarker** untuk mendeteksi 33 titik sendi tubuh di setiap *frame*.
3. Melakukan perhitungan geometri terhadap kerangka tubuh:
   - **Deviasi Pinggul (Hip deviation)** – seberapa jauh pinggul Anda menyimpang dari garis lurus ideal bahu-ke-pergelangan kaki.
   - **Posisi Kepala (Head rise)** – apakah hidung Anda sejajar dengan bahu (netral), mendongak (melihat ke atas), atau sangat menunduk.
   - **Sudut Tubuh (Body angle)** – apakah tubuh Anda cukup horizontal untuk dianggap sedang melakukan *plank*.
   - **Sudut Siku (Elbow angle) [BARU]** – melacak fase turun (< 90 derajat) dan naik (> 160 derajat) untuk menghitung *push-up*.
4. Membutuhkan beberapa *frame* buruk berturut-turut sebelum membunyikan alarm peringatan (untuk mencegah *error* pada 1 *frame*).
5. Memainkan suara koreksi via **pyttsx3**, kemudian menerapkan *cooldown* (jeda waktu) agar suara teguran yang sama tidak diulang terus-menerus.
6. Menyimpan ringkasan sesi olahraga Anda ke dalam `session_log.json` saat aplikasi ditutup.

## 📷 Pengaturan Kamera (Penting!)

Untuk hasil pelacakan paling akurat, letakkan kamera **di samping Anda pada ketinggian tubuh (torso)**, sehingga tubuh Anda terlihat memanjang horizontal di layar.

```text
     [Kamera] ──────────────────────────────────────────>
                KEPALA ── BAHU ── PINGGUL ── LUTUT ── KAKI

```

* Jika menggunakan kamera laptop, letakkan laptop di lantai atau gunakan penyangga di samping matras Anda.
* Kamera yang menghadap lurus dari depan **tidak akan bekerja dengan baik** karena pengecekan pinggul membutuhkan tampilan samping (*side-view*).

## 🧍 Pengecekan Postur

| Masalah | Pemicu (Trigger) | Apa yang akan komputer ucapkan |
| --- | --- | --- |
| **Hips too high** | Pinggul berada di atas garis bahu-kaki (*pike*) | "Bring those hips down…" |
| **Hips sagging** | Pinggul jatuh di bawah garis bahu-kaki | "Engage your core and lift them up…" |
| **Head up** | Hidung mendongak di atas level bahu | "Lower your head, keep your neck neutral…" |
| **Head down** | Hidung sangat menunduk di bawah level bahu | "Lift your head slightly…" |
| **Not in plank** | Sudut kemiringan tubuh > 30° | "Get into plank position…" |
| **Push-Up Rep** | Siku menekuk lalu lurus kembali | "[Angka Repetisi] (Contoh: 1, 2, 3...)" |
| **Good form** | Tidak ada kesalahan dalam waktu lama | "Great form! Keep it up." |

## 🎚️ Sensitivitas Postur

Ambang batas (*threshold*) postur dinormalisasi berdasarkan panjang tubuh bahu-ke-kaki, sehingga tetap akurat terlepas dari seberapa jauh Anda dari kamera.

| Preset | Hip threshold | Head-up threshold | Head-down threshold | Consecutive frames | Cooldown |
| --- | --- | --- | --- | --- | --- |
| Low | 0.04 | 0.05 | 0.18 | 12 | 6 dtk |
| Medium | 0.025 | 0.035 | 0.14 | 8 | 4 dtk |
| High | 0.015 | 0.02 | 0.10 | 4 | 2.5 dtk |

## 📊 Session Log (Catatan Sesi)

Saat Anda keluar dari aplikasi, ringkasan sesi Anda akan ditambahkan ke file `session_log.json`:

```json
{
  "date": "2026-04-10T09:30:00",
  "duration_seconds": 120.5,
  "sensitivity": "medium",
  "total_corrections": 14,
  "corrections_by_type": {
    "hip_low": 9,
    "head_up": 5
  },
  "compliments": 2
}

```

## 💻 Cara Menjalankan Secara Lokal

### Prasyarat

* Windows, macOS, atau Linux
* Python 3.8 - 3.11
* Kamera/Webcam

### 1. Instalasi Dependensi

Buka terminal dan instal pustaka yang dibutuhkan:

```bash
pip install opencv-python mediapipe numpy pyttsx3

```

### 2. Jalankan Aplikasi

Jalankan file utama melalui terminal:

```bash
python main.py

```

*Catatan:* Masukkan target durasi waktu latihan Anda saat diminta di layar terminal sebelum jendela kamera terbuka.

## ⌨️ Kontrol Keyboard

*Harap pastikan jendela pratinjau kamera (OpenCV) sedang aktif/diklik saat menekan tombol ini.*

| Tombol | Aksi |
| --- | --- |
| `q` / `ESC` | Keluar aplikasi |
| `d` | Tampilkan / Sembunyikan garis kerangka tulang (Debug Mode) |
| `p` | Jeda (Pause) / Lanjutkan |
| `1` | Sensitivitas: Rendah (Low) |
| `2` | Sensitivitas: Menengah (Medium) - Default |
| `3` | Sensitivitas: Tinggi (High) |

## 📁 Struktur File

```text
main.py              – Loop utama kamera, input timer, dan antarmuka visual
pose_detector.py     – Konfigurasi Google MediaPipe Pose
posture_analyzer.py  – Perhitungan geometri Plank & kalkulator repetisi Push-Up
voice_coach.py       – Thread background offline TTS via pyttsx3
session_logger.py    – Pencatatan statistik JSON
config.py            – Konfigurasi pesan suara dan ambang batas sensitivitas

```

## 📚 Atribusi & Referensi

Proyek ini dibangun untuk tujuan akademik dan merupakan modifikasi dari arsitektur perangkat lunak sumber terbuka:

* **Logika Dasar & UI:** Diadaptasi dan dikembangkan dari repositori [Haimantika/plank-posture](https://github.com/Haimantika/plank-posture).
* **Estimasi Pose:** [MediaPipe Pose Landmarker by Google Research](https://www.google.com/search?q=https://google.github.io/mediapipe/solutions/pose.html).

```

```