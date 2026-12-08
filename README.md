# 🎞 Meta collector

Скрипт для сбора метаданных файла: размер, временные метки, права доступа, UID/GID и контрольные суммы MD5, SHA-1, SHA-256.

## ⚙ Требования

- Python 3.11+
- Стандартная библиотека (сторонние зависимости не нужны)

## 🔎 Использование

```bash
python meta_coll.py path/to/file
```

## 📌 Что выводит

| Поле | Описание |
|------|----------|
| Name file | Имя файла |
| Full path | Абсолютный путь |
| Size | Размер в байтах |
| Creation time | Время создания (`st_mtime`) |
| Modification time | Время модификации (`st_atime`) |
| Access time | Время доступа (`st_atime`) |
| Rights | Права доступа в восьмеричном виде (`0o777`) |
| UID | Идентификатор владельца |
| GID | Идентификатор группы |
| MD5 hash | Хеш MD5 |
| SHA-1 hash | Хеш SHA-1 |
| SHA-256 hash | Хеш SHA-256 |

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
