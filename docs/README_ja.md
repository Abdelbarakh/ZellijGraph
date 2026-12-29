<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijGraph"></p>

# ZellijGraph

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · **日本語** · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## 概要

ZellijGraph はエンティティ間の明示的な関係を可視化します。主語・関係・目的語の三つ組をインポートし、近傍や出典を調べ、JSON を出力できます。NetworkX と Plotly を使用し、外部グラフ DB やモデル API は不要です。文章から事実を自動抽出しません。

**Python 3.12 · NetworkX · Plotly · Streamlit**

![ZellijGraph — プロジェクト概要](../assets/screenshots/desktop-light.png)

## 使い方・デモ

- [ブラウザ版デモを開く](https://abdelbarakh.github.io/ZellijGraph/app/)
- [完全な技術ドキュメント](../README.md)

**Python 3.12 · Windows PowerShell**

リポジトリのルートディレクトリで実行します：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## ライセンス

[MIT](../LICENSE)

---

この日本語版は英語の完全なドキュメントを補足する紹介です。インストール、構成、テスト、セキュリティ上の制約、最新の変更は英語 README を参照してください。

[英語ドキュメント](../README.md)
