# 🧾 mdconvert

> Um utilitário de linha de comando em Python para converter arquivos Markdown (`.md`) em **PDF**, **HTML** ou **LaTeX**, com suporte a **tradução automática** e **remoção de metadados YAML**.

---

## ✨ Recursos

- 📄 Converte **Markdown → PDF, HTML ou LaTeX**  
- 🌍 Tradução automática de texto (`--translate pt-en`, `--translate en-es`, etc.)  
- 🧹 Remove automaticamente **metadados YAML** (blocos `--- ... ---`)  
- ⚙️ Funciona como **CLI** (`mdconvert`) ou como módulo Python (`python -m mdconvert`)  
- 💡 Compatível com **Typer**, **Pandoc**, **WeasyPrint** e **Deep Translator**

---

## 🚀 Instalação

Clone o repositório e instale localmente:

```bash
git clone https://github.com/abdielcsouza/mdconvert.git
cd mdconvert
pip install -r requirements.txt
pip install -e .
```

---

## Exemplo de uso

```bash
python -m mdconvert --to pdf --translate en-pt test.md
```