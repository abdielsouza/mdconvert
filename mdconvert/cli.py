import typer
from mdconvert.converter import convert_markdown
from mdconvert.translator import translate_markdown
from mdconvert.cleaner import strip_markdown_metadata

app = typer.Typer(help="Conversor de arquivos Markdown para PDF, HTML ou LaTeX")

@app.callback(invoke_without_command=True)
def main(
    input_file: str = typer.Argument(..., help="Arquivo Markdown de entrada"),
    to: str = typer.Option(..., "--to", help="Formato de saída: pdf, html ou latex"),
    output: str = typer.Option(None, "--output", help="Arquivo de saída"),
    translate: str = typer.Option(None, "--translate", help="Ex: pt-en ou en-es")
):
    """Converte um arquivo Markdown para PDF, HTML ou LaTeX."""
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    text = strip_markdown_metadata(text)

    if translate:
        src, dest = translate.split("-")
        text = translate_markdown(text, src, dest)

    result = convert_markdown(text, to, output)
    if to == "pdf":
        typer.echo(f"✅ PDF gerado em: {result}")
    else:
        with open(output or f"{input_file.rsplit('.', 1)[0]}.{to}", "w", encoding="utf-8") as f:
            f.write(result)
        typer.echo(f"✅ Arquivo convertido com sucesso: {output or f'{input_file.rsplit('.', 1)[0]}.{to}'}")

if __name__ == "__main__":
    app()
