# 📘 snapshot-tool — Project Snapshot Generator
プロジェクトのディレクトリ構造と主要ファイルの内容を
**1 つの Markdown（snapshot.md）にまとめて出力する CLI ツール** です。

FastAPI / Flask / Python プロジェクトのレビュー、AI へのコード提示、
リファクタリング前の状態保存などに最適です。

---

## 🚀 Features

- **ディレクトリツリーを tree コマンド風に出力**
- **`.gitignore` を自動解釈して不要ファイルを除外**
- **デフォルト除外リストを内蔵（`.git`, `venv`, `.venv`, `.pytest_cache`, `__pycache__`）**
- **対象ファイル（.py / .md / .txt / .gitignore）を自動収集**
- **ファイル内容を Markdown のコードブロックとして展開**
- **snapshot.md を 1 コマンドで生成**
- **自身のスクリプトや snapshot.md を自動除外**
- **pip install . で CLI コマンドとして利用可能**

---

## 📦 Installation

プロジェクトルートに `pyproject.toml` がある状態で：

```bash
pip install .
```

開発中は editable install が便利です：

```bash
pip install -e .
```

---

## 🛠 Usage

任意のプロジェクトディレクトリで：

```bash
snapshot
```

すると、カレントディレクトリに `snapshot.md` が生成されます。

---

## 🧹 Default Ignore Rules（デフォルト除外）

snapshot-tool は、以下のディレクトリを **自動で除外**します：

| 除外対象 | 理由 |
|---------|------|
| `.git/` | Git 管理情報は巨大で不要 |
| `venv/`, `.venv/` | 仮想環境は不要 |
| `.pytest_cache/` | pytest のキャッシュ |
| `__pycache__/` | Python のバイトコード |
| `snapshot.md` | 出力ファイル自身 |
| CLI スクリプト自身 | snapshot に混入しないように |

さらに `.gitignore` の内容も読み取り、
**ユーザー定義の除外パターンも反映**されます。

---

## 📄 Output Example

````markdown
# Project Snapshot

## Directory Tree
```text
.myproject/
├─ app/
│  ├─ main.py
│  ├─ models/
│  └─ routers/
└─ README.md
```

## Files

### app/main.py
```python
from fastapi import FastAPI
...
```
````

AI に貼るだけでレビュー可能です。

---

## ⚙ Configuration

### 対象ファイルの拡張子

```python
TARGET_FILE_TYPE = {'.py', '.md', '.txt'}
```

必要に応じて追加できます。

### デフォルト除外リスト

```python
exclude_dirs = {
    ".git",
    "venv",
    ".venv",
    ".pytest_cache",
    "__pycache__"
}
```

`.gitignore` の内容も自動で追加されます。

---

## 📁 Project Structure

```
snapshot-tool/
├─ snapshot_tool/
│  ├─ cli.py
│  └─ __init__.py
├─ pyproject.toml
└─ README.md
```

---

## 🧩 Development

ローカルで開発する場合：

```bash
pip install -e .
```

これで編集内容が即反映されます。

---
