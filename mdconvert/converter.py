import os
import tempfile
import markdown2
from weasyprint import HTML
import pypandoc

def convert_markdown(markdown_text: str, to_format: str, output_file: str = None) -> str:
    to_format = to_format.lower()
    supported = {"pdf", "html", "latex"}
    if to_format not in supported:
        raise ValueError(f"Formato inválido: {to_format}")

    # Limpeza preventiva
    text = (
        markdown_text
        .replace("—", "--")
        .replace("\ufeff", "")
        .strip()
    )

    if to_format == "html":
        html = pypandoc.convert_text(
            text, "html", format="md", extra_args=["--standalone", "--from=markdown-raw_html"]
        )
        return html

    elif to_format == "latex":
        tex = pypandoc.convert_text(
            text, "latex", format="md", extra_args=["--standalone", "--from=markdown-raw_html"]
        )
        return tex

    elif to_format == "pdf":
        # converte markdown → html
        html_content = markdown2.markdown(text)
        # define o arquivo de saída
        if not output_file:
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
            output_file = tmp.name
            tmp.close()
        # converte html → pdf
        HTML(string=html_content).write_pdf(output_file)
        return output_file
