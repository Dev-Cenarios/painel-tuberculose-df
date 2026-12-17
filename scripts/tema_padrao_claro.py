"""Claro como padrão: grava "Light" antes do Streamlit abrir, no build da imagem.

Sem escolha gravada o Streamlit segue o tema do sistema; quem usa o sistema em
escuro abria o painel escuro. O botão sol/lua (`src/theme/tema.py`) troca e grava.
Falha o build se a chave do Streamlit mudar de versão.
"""

from __future__ import annotations

import re
from pathlib import Path

import streamlit

ESTATICO = Path(streamlit.__file__).parent / "static"
INDEX = ESTATICO / "index.html"
VERSAO = 2
MARCA = "<!-- tema-padrao-claro -->"
SCRIPT = (
    f"{MARCA}<script>try{{var k=\"stActiveTheme-\"+location.pathname+\"-v{VERSAO}\";"
    "if(!localStorage.getItem(k))localStorage.setItem(k,'\"Light\"')}catch(e){}</script>"
)


# minificado: `var on=2,sn=`stActiveTheme-${window.location.pathname}``
_VERSAO_NO_JS = re.compile(r"=(\d+),\w+=`stActiveTheme-\$\{window\.location\.pathname\}`")


def versao_no_bundle() -> bool:
    for js in (ESTATICO / "static" / "js").glob("*.js"):
        achou = _VERSAO_NO_JS.search(js.read_text(encoding="utf-8", errors="ignore"))
        if achou:
            return int(achou.group(1)) == VERSAO
    return False


def main() -> None:
    if not versao_no_bundle():
        raise SystemExit("a chave de tema do Streamlit mudou de versão: rever VERSAO")
    html = INDEX.read_text(encoding="utf-8")
    if MARCA in html:
        print("tema padrão claro: já estava")
        return
    if "<head>" not in html:
        raise SystemExit(f"sem <head> em {INDEX}")
    INDEX.write_text(html.replace("<head>", "<head>" + SCRIPT, 1), encoding="utf-8")
    print("tema padrão claro: gravado")


if __name__ == "__main__":
    main()
