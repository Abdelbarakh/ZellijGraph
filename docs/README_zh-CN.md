<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijGraph"></p>

# ZellijGraph

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · **简体中文** · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## 项目简介

ZellijGraph 将实体之间的显式关系可视化。导入主语—关系—宾语三元组，探索邻域、查看来源并导出 JSON。使用 NetworkX 和 Plotly，无需外部图数据库或模型 API；不会自动从文本提取事实。

**Python 3.12 · NetworkX · Plotly · Streamlit**

![ZellijGraph — 项目介绍](../assets/screenshots/desktop-light.png)

## 快速体验

- [打开网页版演示](https://abdelbarakh.github.io/ZellijGraph/app/)
- [完整技术文档](../README.md)

**Python 3.12 · Windows PowerShell**

在仓库根目录中：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## 许可证

[MIT](../LICENSE)

---

本地化简介是英文完整文档的补充。安装步骤、架构、测试、安全限制及最新更改以英文 README 为准。

[英文文档](../README.md)
