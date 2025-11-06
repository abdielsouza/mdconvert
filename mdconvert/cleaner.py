import re

def strip_markdown_metadata(content: str) -> str:
    """
    Remove blocos de metadados YAML do início de um arquivo Markdown.
    Esses blocos geralmente começam e terminam com '---' ou '...'.
    """
    # Remove cabeçalho YAML padrão
    content = re.sub(r"^---[\s\S]*?---\s*", "", content, count=1)
    # Remove cabeçalho alternativo encerrado com "..."
    content = re.sub(r"^---[\s\S]*?\.\.\.\s*", "", content, count=1)
    return content.strip()