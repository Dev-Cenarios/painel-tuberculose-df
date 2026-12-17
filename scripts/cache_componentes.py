"""Dá prazo de cache aos arquivos de componente do Streamlit, no build da imagem.

O Streamlit manda `.js` de componente com `Cache-Control: public`, sem prazo
nem data: o navegador não reaproveita, e cada gráfico baixava o ECharts de
novo (12 × 332 KB por visita, medido em 16/dez/2026). Os nossos vão com
`?v=<hash>` no endereço, então versão nova chega na hora. `.html` segue
`no-cache`. Falha o build se a âncora sumir numa versão nova do Streamlit.
"""

from __future__ import annotations

from pathlib import Path

import streamlit

ROTAS = Path(streamlit.__file__).parent / "web" / "server" / "starlette" / "starlette_routes.py"
ANCORA = 'response.headers["Cache-Control"] = "public"\n'
NOVO = 'response.headers["Cache-Control"] = "public, max-age=86400"\n'


def main() -> None:
    texto = ROTAS.read_text(encoding="utf-8")
    n = texto.count(ANCORA)
    if n != 2:
        raise SystemExit(f"esperava 2 âncoras de cache em {ROTAS}, achei {n}")
    ROTAS.write_text(texto.replace(ANCORA, NOVO), encoding="utf-8")
    print(f"cache de componente: {n} rotas com max-age=86400")


if __name__ == "__main__":
    main()
