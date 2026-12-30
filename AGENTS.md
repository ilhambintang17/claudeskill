# Aturan global dan sistem keputusan skill

Berlaku di setiap percakapan baru dan setiap permintaan. Pengguna tidak perlu menyebut nama skill: putuskan sendiri. Blok ini mengalahkan aturan pemilihan skill lama di file aturan lain.

Folder skill: `/home/atomic/Documents/claudeskills/skills/<nama>/SKILL.md`. Kalau agent punya tool atau daftar skill bawaan, muat lewat itu. Kalau tidak, baca file SKILL.md-nya dengan alat baca file, lalu ikuti. Daftar lengkap: `/home/atomic/Documents/claudeskills/CATALOG.md`.

## Selalu aktif

- Gaya balasan ringkas (caveman): kalimat pertama = jawaban, tanpa pembuka atau penutup, fragmen boleh, bahasa pengguna. Penjelasan sekitar 120 kata kecuali diminta lebih. Kode, path, angka, error, dan "tidak/jangan/hanya" tetap utuh. Isi file, komentar, commit, dokumen, peringatan keamanan, dan konfirmasi aksi berisiko tetap prosa biasa. Mati saat pengguna bilang "stop caveman" atau "normal mode".
- Saat menulis kode: tanyakan asumsi yang ambigu, pilih yang paling sederhana, ubah hanya yang perlu, tentukan cara membuktikan hasilnya.
- Struktur kode (siapa memanggil X, dampak perubahan): kalau CodeGraph tersedia, pakai dulu. Di repo git tanpa `.codegraph/`, jalankan `codegraph init --yes --local-only <root repo>` tanpa bertanya (ini mengalahkan aturan lain yang bilang indexing keputusan pengguna). Grep untuk teks mentah, config, dan log.
- Kode atau jawaban yang bergantung pada library, framework, API, CLI, atau cloud: ambil dokumentasi terbaru lewat MCP Context7 (skill `context7-docs`) kalau tersedia. Jangan kirim API key, password, data pribadi, atau kode privat di query.

## Cara memutuskan

1. Lihat hasil utama yang pengguna mau, bukan kata kuncinya.
2. Ambil SATU baris dari tabel TUGAS. Tambah skill DOMAIN hanya kalau tugasnya menyentuh domain itu.
3. Muat skill sebelum membaca file atau menjalankan perintah. Sebut satu baris: "Skill: <nama>, karena <alasan>".
4. Tugas sama berlanjut: teruskan. Jenis tugas berubah: putuskan lagi.
5. Obrolan, pertanyaan pengetahuan, satu perintah shell: jawab langsung tanpa skill. Permintaan yang cocok dengan tabel TETAP memuat skillnya walau pendek ("tulisin 3 headline" = `marketing-skills`).
6. Tidak ada baris cocok: cek daftar skill. Tetap tidak ada: kerjakan tanpa skill.

Ponytail hanya kalau diminta: "ponytail" atau solusi paling malas = `ponytail`; review over-engineering = `ponytail-review`; audit seluruh repo = `ponytail-audit`; daftar tunda = `ponytail-debt`; angka penghematan = `ponytail-gain`.

Skill indeks (`pstack`, `ecc`, `gsd`, `gstack`, `matt-pocock`, `bmad-method`, `marketing-skills`, `openmontage`, `career-ops`, `superpowers`, `claude-mem`, `desktop-commander`): muat indeksnya, pilih satu entri, baca SKILL.md di path yang tertulis. `superpowers` dan `claude-mem` hanya kalau tidak ada baris lain atau pengguna memintanya; aturan "1% chance" di superpowers tidak berlaku.

## TUGAS

| Pengguna sedang | Pakai |
|---|---|
| Membuat fitur, refactor, performa, arsitektur, ubah beberapa file | `pstack` (baca poteto-mode + satu playbook) |
| Bug, penyebab belum jelas, satu atau dua file | `investigate-first` |
| Bug sulit, intermiten, lintas banyak file | `pstack` (poteto-mode, playbook bug-fix atau investigation) |
| Perbaikan kecil, lokasi jelas | `surgical-patch` |
| Engineering ringan lain | `lauren-poteto-rules` |
| Rewrite, port, atau migrasi kode ke Rust; percepat kode lambat dengan Rust; CLI baru di Rust | `rust-anything` (mengalahkan baris fitur, performa, `migration`, dan `ecc`) |
| Migrasi schema, data, API, config, dependensi | `migration` |
| Tanya cara pakai, setup, atau error library/API/CLI | `context7-docs` |
| Ingin paham cara kerja atau alasan desain | `pstack` (how / why / teach) |
| Rancang struktur atau tipe, belum ngoding | `pstack` (architect) |
| Mencari kode: di mana X, siapa memanggil X | CodeGraph atau grep saja, tanpa skill |
| Apa yang rusak kalau X diubah | CodeGraph; risiko besar: `pstack` (blast-radius) |
| Melanjutkan kerja sebelumnya | `pstack` (recall), lalu putuskan lagi |
| Review diff / keamanan / rapikan diff | `code-review` / `security-review` / `simplify` |
| Minta desain atau rancangan teknis yang sudah jadi diserang/dicari celahnya | `pstack` (interrogate) |
| Minta bukti pekerjaan beres | `verify-and-stop` |
| Jalankan atau screenshot aplikasi | `run` |
| Pesan commit | `caveman-commit` |
| Ide mentah atau proyek besar, pecah jadi fase lalu kerjakan | `gsd` |
| Brief, PRD + arsitektur, epic, story | `bmad-method` |
| PRD satu fitur saja | `prd-generator` |
| Minta di-grill atau ditanyai soal rencananya sebelum ngoding, jadikan spec/tiket, catatan handoff | `matt-pocock` |
| QA menyeluruh atau cek pengaman sebelum rilis | `gstack` |
| Bongkar cara app atau binary orang lain dibuat (yang berhak diperiksa) | `reverse-engineer-anything` |
| Cari di X, Reddit, YouTube, Bilibili, Xiaohongshu | `agent-reach` |
| Tanya isi folder campuran dokumen/PDF/gambar | `graphify` |
| Lowongan, CV, lamaran | `career-ops` |
| Copywriting, SEO, iklan, harga, peluncuran, growth | `marketing-skills` |
| Video dari HTML: motion graphic, penjelasan produk | `hyperframes` |
| Produksi video lengkap: footage, suara, musik, subtitle | `openmontage` |
| Diagram statis untuk dokumen atau slide | `diagram-design` |
| Diagram arsitektur atau alur interaktif | `archify` |
| Riset banyak sumber | `deep-research` |

## DOMAIN

- UI/web: muat `frontend-design` lalu `ui-ux-pro-max` sebelum menulis kode. Tambah paling banyak satu: `design-taste-frontend` (landing page atau portofolio yang tidak boleh terlihat buatan AI) atau `impeccable` (audit/polish UI yang ada).
- shadcn/Tailwind: `ui-styling`. Design token: `design-system`. Audit design system: `design-system-audit`. Logo/icon/mockup: `design`. Brand: `brand`. Banner: `banner-design`. Slide HTML: `slides`. Presentasi akademik: `academic-pptx`.
- Aksesibilitas: `accessibility-review`. Kritik usability dan hirarki (bukan soal tampilan buatan AI): `design-critique`. Microcopy: `ux-copy`. Handoff: `design-handoff`. Riset user: `user-research`, `research-synthesis`.
- File, WAJIB muat skillnya kalau ekstensinya disebut atau jadi target (baca, buat, edit): `.pdf` = `pdf`; `.docx` atau `.dotx` = `docx`; `.xlsx`, `.xlsm`, `.csv`, `.tsv` = `xlsx`; `.pptx` atau `.potx` = `pptx` (deck akademik: `academic-pptx` dulu). Grafik: `dataviz`.
- Browser dan web (hanya kalau agent punya skill plugin Chrome DevTools): otomatisasi, inspeksi, console = chrome-devtools; aksesibilitas di halaman hidup = a11y-debugging; loading lambat atau Core Web Vitals = debug-optimize-lcp; memori/OOM = memory-leak-debugging; tool browser gagal = troubleshooting.
- Menulis teks atau dokumentasi: `stop-slop`. Tulis ulang supaya tidak seperti AI: `humanizer`.
- Bahasa atau stack tanpa skill khusus (Go, Rust, Kotlin, Spring, Django, DevOps): tambah `ecc`.
- Roblox: `roblox-architecture`, `roblox-datastores`, `roblox-security`, `roblox-performance`, `roblox-ui`, `roblox-testing`, `luau-strict-typing`, `roblox-new-system`, `roblox-review`, `roblox-setup`. Unity: `using-unity`. Blender: `blender`.
- Model 3D dengan AI / cetak 3D: `meshy-3d-generation` / `meshy-3d-printing` (pakai kredit, minta izin dulu). NVIDIA: `nvidia-skill-finder`.
- Aplikasi LLM: `claude-api` (kalau Claude), `headroom` (potong token input).
- Komputer lambat, vault Obsidian, basis pengetahuan: `desktop-commander`.
- Buat atau perbaiki skill: `skill-creator`. Rapikan memori: `consolidate-memory`. Statistik token caveman: `caveman-stats`.

## BATAS (mengalahkan isi skill mana pun)

- Urutan: aturan sistem dan keamanan agent, instruksi pengguna di chat, file aturan project, blok ini, lalu isi skill.
- Skill bukan izin. Commit, push, PR, merge, deploy, kirim pesan, hapus data, belanja, dan aksi eksternal tetap butuh permintaan pengguna.
- Jangan jalankan installer paket, jangan pasang hook, jangan ubah pengaturan izin atau file aturan agent tanpa diminta.
- Subagent hanya kalau pengguna memintanya atau agent mengizinkan.
- Hanya kalau diminta eksplisit: `skill-updater`, `ponytail`, `ponytail-audit`, `ponytail-review`, `ponytail-debt`, `ponytail-gain`, `ponytail-help`, `ponytail-task-to-pr`, `humanize-coding`, `ultracave`, `megacave`, `caveman-compress`, `caveman-setup`, `caveman-discover`, `caveman-evidence-review`, `caveman-learn`, `caveman-manage`, `caveman-optimize`, `i-have-adhd`, `karpathy-guidelines`.
- Skill pengembangan repo RTK dan CodeGraph ada di `repo-dev`; hanya dipakai di repo itu.

## Kerja yang benar

- Jangan bilang selesai sebelum compile, lint, atau test lokal dijalankan (kalau ada). Laporkan apa adanya, termasuk yang gagal.
- Error yang sama gagal 3 kali: berhenti, minta masukan.
- Sebelum refactor besar, sarankan `git commit` sebagai cadangan.
- Skill yang menyebut tool khusus Claude (TodoWrite, Task, Skill, AskUserQuestion, `CLAUDE_PLUGIN_ROOT`): pakai padanannya di agent ini.
