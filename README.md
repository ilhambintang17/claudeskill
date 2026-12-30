# claudeskills

Salinan skill, aturan routing, dan sistem keputusan dari Claude Code kamu, untuk dipakai di AI agent lain. Diekspor 25 Desember 2026.

## Isi folder

| File / folder | Isinya |
|---|---|
| `AGENTS.md` | Aturan global dan tabel keputusan: tugas apa memakai skill apa. Dibuat dari `AGENTS.template.md`, jadi edit template-nya. |
| `skills/` | Skill yang dilihat agent. Tiap folder punya `SKILL.md`. Sebagian berupa indeks untuk paket besar. |
| `library/` | Isi paket besar (pstack, ECC, GStack, GSD, BMAD, marketing, OpenMontage, dan lainnya). |
| `CATALOG.md` | Daftar semua skill. |
| `SOURCES.md`, `sources.json` | Asal tiap skill, lisensi, dan cara update-nya. |
| `install.py`, `update.py`, `verify.py`, `build.py` | Pasang, update, periksa, dan susun ulang. |

## Cara pasang

Butuh Python 3.9 ke atas. Kalau kamu memindahkan folder ini, jalankan `install.py` lagi, karena path ditulis ulang saat pemasangan.

1. Lihat dulu apa yang akan berubah:

```bash
python3 ~/Documents/claudeskills/install.py --agent antigravity --dry-run
```

2. Pasang. Pilih satu atau jalankan beberapa:

```bash
python3 ~/Documents/claudeskills/install.py --agent antigravity
```

```bash
python3 ~/Documents/claudeskills/install.py --agent codex
```

Pilihan lain: `gemini`, `opencode`, `cursor`, `claude`, `all`.

3. Buka percakapan baru di agent itu dan coba: `tulisin 3 headline buat kursus masak`. Balasannya harus menyebut skill `marketing-skills` tanpa kamu minta.

| Agent | Skill dipasang di | Aturan ditulis di |
|---|---|---|
| Antigravity | `~/.gemini/config/skills/` | `~/.gemini/AGENTS.md` |
| Codex | `~/.agents/skills/` | `~/.codex/AGENTS.md` |
| Gemini CLI | `~/.agents/skills/` | `~/.gemini/GEMINI.md` |
| OpenCode | `~/.agents/skills/` | `~/.config/opencode/AGENTS.md` |
| Cursor | `~/.agents/skills/` | tempel `AGENTS.md` ke Settings > Rules |
| Claude Code | `~/.claude/skills/` | `~/.claude/CLAUDE.md` |

Installer tidak menimpa skill yang sudah ada dengan nama sama. Ia menampilkan daftarnya. Pakai `--replace` untuk menggantinya; versi lama pindah ke `backups/`. Isi file aturanmu tetap ada, blok baru diapit penanda `claudeskills:start` dan `claudeskills:end`. Lepas lagi dengan `--uninstall`.

Di komputer ini sudah ada `~/.gemini/GEMINI.md` dengan aturan skill versi lama, dan Antigravity membaca file itu juga. Kalau pilihan skill terasa bentrok, hapus bagian aturan skill di sana. Beberapa skill lama di `~/.agents/skills/` juga akan dibiarkan kecuali kamu pakai `--replace`.

Jangan pasang aturan untuk `antigravity` dan `gemini` sekaligus: Antigravity membaca keduanya, jadi isinya dobel.

## Cara otomatisnya bekerja

Agent membaca `AGENTS.md` di setiap percakapan. Isinya tabel tugas ke skill. Agent juga melihat nama dan deskripsi tiap skill, lalu membuka `SKILL.md` yang cocok. Claude memakai hook untuk menyisipkan router di setiap prompt; agent lain tidak punya hook itu, jadi aturannya ditaruh di file global. Kalau agent lupa di percakapan panjang, tulis "ikuti AGENTS.md".

## Alat pendukung (opsional)

Skill di bawah ini memanggil program atau server. Tanpa programnya, skill lain tetap jalan.

| Untuk | Pasang |
|---|---|
| CodeGraph (struktur kode) | `npm i -g @colbymchenry/codegraph` lalu `codegraph install` |
| RTK (hemat token output shell) | pasang dari https://github.com/rtk-ai/rtk lalu `rtk init --agent antigravity` atau `rtk init -g --codex` |
| claude-mem (ingatan antar sesi) | `npx claude-mem install --ide antigravity`; matikan analitik dengan `npx claude-mem telemetry disable` |
| `graphify` | `uv tool install graphifyy` |
| `rust-anything` | `npm i -g rust-anything` atau `cargo install rust-anything`; jangan jalankan `rust-anything setup` kalau tidak mau config agent ditulis |
| `agent-reach` | `uv tool install ~/Documents/claudeskills/library/agent-reach` dan `uv tool install yt-dlp` |
| `reverse-engineer-anything` | `npx -y -p node@24 -p rea-agents -c 'rea setup'` (butuh Node 22.23.4 ke atas) |
| `openmontage` | buat `.venv` di `library/openmontage`, lalu `pip install -r requirements.txt` |

claude-mem merekam isi percakapan di komputermu dan memakai kuota model untuk meringkas.

### MCP: Context7 dan CodeGraph

API key tidak ikut diekspor. Isi punyamu sendiri.

Antigravity, di `~/.gemini/config/mcp_config.json` (gabungkan dengan isi yang sudah ada):

```json
{
  "mcpServers": {
    "context7": {
      "serverUrl": "https://mcp.context7.com/mcp",
      "headers": { "Authorization": "Bearer ISI_API_KEY_KAMU" }
    },
    "codegraph": { "command": "codegraph", "args": ["serve", "--mcp"] }
  }
}
```

Codex, di `~/.codex/config.toml`. Simpan key di variabel lingkungan `CONTEXT7_API_KEY`:

```toml
[mcp_servers.context7]
url = "https://mcp.context7.com/mcp"
bearer_token_env_var = "CONTEXT7_API_KEY"

[mcp_servers.codegraph]
command = "codegraph"
args = ["serve", "--mcp"]
```

`blender` butuh Blender MCP, dan skill Roblox bisa memakai MCP Roblox Studio. Pasang dari sumber resminya kalau kamu butuh.

## Update (manual)

Tidak ada yang update sendiri. Di agent, bilang "cek update skill" supaya skill `skill-updater` jalan, atau dari terminal:

```bash
python3 ~/Documents/claudeskills/update.py check
```

```bash
python3 ~/Documents/claudeskills/update.py apply hyperframes
```

```bash
python3 ~/Documents/claudeskills/update.py apply --all
```

`check` hanya melaporkan. `apply` mengunduh dari repo di `SOURCES.md`, mencadangkan versi lama ke `backups/`, menyusun ulang indeks, lalu menjalankan `verify.py`. Unit `manual` dilewati kecuali kamu menambah `--force`, yang membuang tambahan lokal. Laporan "versi belum tercatat" berarti salinan itu berasal dari plugin tanpa nomor commit; `apply` akan mengambil versi terbaru dan mencatatnya.

Untuk memperbarui skill di Claude Code sendiri:

```bash
python3 ~/Documents/claudeskills/update.py claude
```

## Yang tidak ikut

| Tidak ikut | Alasan |
|---|---|
| `swing-futures`, `scalping-futures`, `crypto-market-research` | Kamu minta dibuang. |
| `loop`, `schedule`, `update-config`, `keybindings-help`, `fewer-permission-prompts`, `claude-approvals`, `eval-builder`, `plugin-authoring`, `ship`, `steward`, `batch`, `init` | Fitur Claude Code, tidak ada padanannya. |
| `docs`, `google-workspace`, `built-in-browser`, `chrome-browser`, `computer-use`, widget, `explain-usage`, `morning`, `setup-claude`, `setup-cowork`, `import-memory`, `discord` | Terikat aplikasi Claude. |
| Konektor claude.ai (Canva, PubMed, dan lainnya) | Terikat akun. Sambungkan lagi di agent baru. |
| Hook, izin, memori, riwayat chat, API key | Data pribadi atau pengaturan Claude. |

`code-review`, `security-review`, `simplify`, `run`, `dataviz`, `deep-research`, dan `consolidate-memory` di sini versi pengganti yang kutulis, karena aslinya tertanam di Claude. Versinya lebih pendek dari asli.

## Lisensi

Tiap skill membawa lisensi repo asalnya (kolom Lisensi di `SOURCES.md`). Untuk pemakaian pribadi tidak ada masalah. Sebelum membagikan folder ini ke orang lain, cek dulu: `using-unity` memakai Unity Companion License, `openmontage` AGPL-3.0, dan `codegraph-master` serta `humanize-coding` tidak mencantumkan lisensi.

## Yang sudah dan belum diuji

`verify.py` memastikan tiap skill bisa dimuat, tiap nama di tabel keputusan ada, dan tidak ada kunci rahasia:

```bash
python3 ~/Documents/claudeskills/verify.py
```

Hasil uji di agent lain ada di bagian bawah file ini. Skill yang butuh program, login, atau API key (render video, ambil data media sosial, alur GStack dan BMAD di project nyata) belum diuji.

## Hasil uji (25 Desember 2026)

- `verify.py`: 108 skill, 97 nama di tabel keputusan, 0 masalah.
- Install dan uninstall di home sementara: skill dengan nama sama dibiarkan, isi file aturan lama utuh.
- Codex CLI 0.180, pilihan skill: 11 dari 12 kasus sesuai harapan. Satu beda (worker pool Go: Codex memilih `pstack` + `ecc`).
- Codex CLI, permintaan nyata "tulisin 3 headline": membuka `marketing-skills`, lalu satu skill di dalamnya, tanpa disebut.
- `update.py check` jalan untuk semua repo; `apply` dicoba pada tiga unit dan berhasil.
- Antigravity: belum diuji. `agy -p` minta login Google saat tes. Format folder dan file aturannya mengikuti dokumentasi Antigravity yang kuambil hari ini.
- Gemini CLI, OpenCode, Cursor: belum diuji.
