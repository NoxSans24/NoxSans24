# NOXSANS.EXE Setup & Deployment Guide

Panduan ini menjelaskan cara meregenerasi aset pixel art SVG, menggunakan editor karakter offline, serta memublikasikan profil ke repositori GitHub `NoxSans24/NoxSans24`.

## 1. Struktur Proyek

```text
noxsans-pixel-profile/
├── README.md
├── pixel_character_generator.html
├── pixel_character_generator.backup.html
├── generator/
│   ├── __init__.py
│   ├── palette.py
│   ├── pixel_engine.py
│   ├── sprite_generator.py
│   └── generate_pixel_art.py
├── assets/
│   ├── character/
│   ├── skills/
│   ├── projects/
│   ├── achievements/
│   └── interface/
└── docs/
    └── SETUP.md
```

## 2. Regenerasi Aset Profil Modern Editorial (`assets/profile/`)

`README.md` saat ini menggunakan aset SVG vektor halus palet **Premium Sapphire Blue** (`assets/profile/`). Jalankan dari root folder proyek:

```powershell
python generator/generate_editorial_profile.py
python generator/generate_live_stats.py --username NoxSans24
```

Keempat SVG live stats dan arcade (`stats-overview.svg`, `stats-languages.svg`, `arcade-snake.svg`, `arcade-chomper.svg`) juga diperbarui otomatis setiap 12 jam oleh workflow `.github/workflows/update-stats.yml`.

## 2B. Regenerasi Aset Pixel Art SVG (Arsip Opsional)

Generator hanya memakai Python 3 standard library (tanpa dependensi `pip` tambahan).

Jalankan dari root folder proyek di PowerShell:

```powershell
python generator/generate_pixel_art.py
```

Output yang dihasilkan (32 file SVG palet Midnight Cyan dengan `shape-rendering="crispEdges"` dan 2D-merged `<rect>`):
- `assets/character/`: avatar statis, idle animated SVG, pose sprite sheet (4x2), expression sprite sheet (3x3).
- `assets/skills/`: 8 ikon kategori inventory teknologi (32x32 grid, skala 2x).
- `assets/projects/`: 4 kartu quest proyek mandiri yang dapat diklik (160x96 grid, skala 3x).
- `assets/achievements/`: 4 medali peran RPG tematik (48x48 grid, skala 2x).
- `assets/interface/`: `hero-scene.svg` (scene malam 16-bit animasi), `profile-card.svg` (dossier + active missions), `arcade-cabinet.svg`, `divider.svg`, `status-hud.svg`, `footer-transmission.svg`, serta 6 tombol sosial pixel (`btn-github.svg`, `btn-linkedin.svg`, `btn-discord.svg`, `btn-instagram.svg`, `btn-tiktok.svg`, `btn-email.svg`).

Untuk mengubah warna dasar atau karakter default, edit `generator/palette.py` dan `NOXSANS_DEFAULT_CFG` di `generator/sprite_generator.py`, lalu jalankan ulang perintah di atas.

## 3. Menggunakan Editor Karakter Offline

Buka `pixel_character_generator.html` langsung di browser (tidak membutuhkan koneksi internet maupun server build).

Fitur utama:
- Kanvas karakter 48x48 dengan 8 pose, 9 ekspresi, 5 gaya rambut, 4 kacamata, 4 pakaian, dan 3 aksesoris.
- Mode **Monokrom** aktif secara default sesuai palet NOXSANS (`#0B0B0D`, `#17171A`, `#29292E`, `#66666F`, `#B8B8C0`, `#F2F2F2`). Matikan chip **Monokrom** jika ingin memakai palet warna original.
- **Preset Aset Karakter** satu klik (`NoxSans Avatar`, `NoxSans Dev`, `NoxSans Thinking`, `NoxSans Waving`, `Classic Studio`).
- Ekspor **SVG crispEdges** (karakter tunggal atau sheet aktif), **Salin Kode SVG**, **Unduh PNG**, **PNG Sheet Ekspresi/Pose**, dan **Snippet README siap pakai**.
- Mendukung `prefers-reduced-motion`, navigasi keyboard `Tab`/`Enter`/`Space`, dan tampilan responsif mobile/tablet/desktop.

File asli sebelum pembaruan tersimpan utuh di `pixel_character_generator.backup.html`.

## 4. Publikasi ke GitHub Profile (`NoxSans24/NoxSans24`)

1. Backup `README.md` lama di repositori `NoxSans24/NoxSans24` terlebih dahulu sebelum menimpanya.
2. Salin `README.md` dan seluruh folder `assets/` ke root repositori `NoxSans24/NoxSans24`. (Opsional: sertakan `generator/`, `pixel_character_generator.html`, dan `docs/SETUP.md` agar proyek tetap mudah dikustomisasi.)
3. Perbarui tautan dan stack proyek di **Section 05 (Project Quest Board)** pada `README.md` dengan URL repositori asli untuk:
   - Library Management System
   - POS Rumah Makan
   - HealthyMeal
   - Data Science Projects
4. Periksa tampilan di GitHub mode gelap dan terang, termasuk versi desktop dan mobile.

## 5. GitHub Actions untuk Pixel Arcade (Pacman & Snake)

Repositori `NoxSans24/NoxSans24` sudah memiliki branch `pacman-output` dan `snake-output` yang diperbarui oleh workflow di `.github/workflows/`:
- Bomberman / Pacman dark: `https://raw.githubusercontent.com/NoxSans24/NoxSans24/pacman-output/bomberman-contribution-graph-dark.svg?game=bomberman`
- Bomberman / Pacman light: `https://raw.githubusercontent.com/NoxSans24/NoxSans24/pacman-output/bomberman-contribution-graph.svg?game=bomberman`
- Snake animation: `https://raw.githubusercontent.com/NoxSans24/NoxSans24/snake-output/snake.svg`

Jika ingin menyiapkan ulang pada repositori baru, gunakan contoh workflow berikut di `.github/workflows/arcade.yml`:

```yaml
name: Generate Pixel Arcade Graphs

on:
  schedule:
    - cron: "0 0 * * *"
  workflow_dispatch:
  push:
    branches:
      - main

permissions:
  contents: write

jobs:
  generate:
    runs-on: ubuntu-latest
    steps:
      - name: Generate Snake contribution animation
        uses: Platane/snk/svg-only@v3
        with:
          github_user_name: ${{ github.repository_owner }}
          outputs: |
            dist/github-contribution-grid-snake.svg
            dist/github-contribution-grid-snake-dark.svg?palette=github-dark

      - name: Generate Pacman contribution graph
        uses: abozanona/pacman-contribution-graph@main
        with:
          github_user_name: ${{ github.repository_owner }}

      - name: Push SVGs to output branch
        uses: crazy-max/ghaction-github-pages@v4
        with:
          target_branch: output
          build_dir: dist
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

Catatan: sesuaikan folder output sesuai versi action `abozanona/pacman-contribution-graph` yang digunakan agar kedua file (`pacman-contribution-graph.svg` dan `pacman-contribution-graph-dark.svg`) ikut terpublikasi ke branch `output`.

## 6. Catatan Kompatibilitas GitHub

- GitHub README tidak mengeksekusi JavaScript atau Python, sehingga seluruh SVG wajib digenerasi sebelum commit.
- Semua aset lokal memakai path relatif (`./assets/...`) agar langsung tampil dari root repositori.
- Jika widget eksternal (stats, streak, quote, typing SVG, atau activity graph) sedang mengalami rate-limit, link fallback langsung ke profil GitHub tetap disediakan.
