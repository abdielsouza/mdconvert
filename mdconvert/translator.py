from deep_translator import GoogleTranslator

def translate_markdown(text: str, source: str, target: str) -> str:
    translator = GoogleTranslator(source=source, target=target)

    paragraphs = text.split("\n")
    translated = []

    for p in paragraphs:
        if not p.strip():
            # linha vazia — mantém igual
            translated.append("")
            continue

        try:
            result = translator.translate(p)
            # se retornar None, mantém o texto original
            translated.append(result if result is not None else p)
        except Exception as e:
            # se falhar (ex: limite de API, timeout, etc.), mantém o texto original
            print(f"[Aviso] Falha ao traduzir: '{p[:40]}...' — usando texto original.")
            translated.append(p)

    return "\n".join(translated)
