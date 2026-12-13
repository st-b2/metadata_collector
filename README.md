# 🔖 Meta collector

A script for collecting file metadata: size, timestamps, access rights, UID/GID, and MD5, SHA-1, SHA-256 checksums.

## ⚙ Requirements

- Python 3.11+
- Standard library (no third-party dependencies)

## 🔎 Usage

```bash
python meta_coll.py path/to/file
```
## ✨ Implementation notes

- The file is read in 4096-byte blocks, so the script is suitable for large files as well.
- All three hashes (MD5, SHA-1, SHA-256) are calculated in a single file read.
- Timestamps are formatted as YYYY-MM-DD HH:MM:SS; if None, N/A is displayed.

## 📌 Output fields

| Field | Description |
|------|----------|
| Name file |	File name
| Full path |	Absolute path
| Size | Size in bytes
| Creation time	| Creation time (st_mtime)
| Modification time |	Modification time (st_atime)
| Access time	| Access time (st_atime)
| Rights |	Access rights in octal (0o777)
| UID	| Owner ID
| GID	| Group ID
| MD5 hash |	MD5 hash
| SHA-1 hash |	SHA-1 hash
| SHA-256 hash |	SHA-256 hash
## Пример вывода

```text
Name file: ddd.pdf
Full path: C:\Users\user\Desktop\fdrf\ddd.pdf
----------------------------------------
Size: 227561 bytes
Creation time: 2025-11-12 16:58:22
Modification time: 2026-10-11 16:58:22
Access time: 2026-11-12 16:58:22
Rights: 0o666
UID: 0
GID: 0
----------------------------------------
MD5 hash: l0xf9ac3b5f4gp03d06b0d0904764f45
SHA-1 hash: pz20zv2e705636e5a3478ad838a48cb4aa1391ca
SHA-256 hash: 9xaqf738de878f9f75e463616c8e2a9092j1c4082b6a37017f6e3b49ff1222a8
----------------------------------------
```
