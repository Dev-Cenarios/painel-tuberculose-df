"""Botão sol/lua: claro é o padrão, escuro só se a pessoa pedir.

O Streamlit guarda a escolha em `localStorage` (`stActiveTheme-<caminho>-v2`,
valor "Light", "Dark" ou "System") e lê ao abrir; sem nada gravado ele segue o
sistema, e era isso que deixava o painel escuro sem ninguém pedir. O botão grava
a escolha e recarrega por trás de um véu da cor nova — o estado está no
endereço, nada se perde. Na imagem, `scripts/tema_padrao_claro.py` grava
"Light" antes do Streamlit abrir; aqui fica a mesma garantia pro dev.
"""

from __future__ import annotations

import re

import streamlit as st

#: versão da chave no Streamlit 1.61 (`CACHED_THEME_VERSION`); o teste vigia
VERSAO_CHAVE = 2

_CORPO = """
(() => {
  const K = "stActiveTheme-" + location.pathname + "-v%(versao)d";
  const FUNDO = {Light: "#FFFFFF", Dark: "#0B1220"};
  let salvo = null;
  try { salvo = JSON.parse(localStorage.getItem(K)); } catch (e) {}

  const escuroNaTela = () => {
    const el = document.querySelector(".stApp") || document.body;
    const m = getComputedStyle(el).backgroundColor.match(/\\d+/g);
    if (!m) return false;
    const [r, g, b] = m.map(Number);
    return 0.299 * r + 0.587 * g + 0.114 * b < 128;
  };

  // sem escolha gravada é claro, não o tema do sistema
  if (salvo !== "Light" && salvo !== "Dark") {
    localStorage.setItem(K, JSON.stringify("Light"));
    if (escuroNaTela()) { location.reload(); return; }
    salvo = "Light";
  }

  let botao = document.getElementById("tema-alternar");
  const pintar = (tema) => {
    botao.dataset.tema = tema === "Dark" ? "escuro" : "claro";
    const rotulo = tema === "Dark" ? "Mudar para o tema claro" : "Mudar para o tema escuro";
    botao.setAttribute("aria-label", rotulo);
    botao.title = rotulo;
  };
  if (botao) { pintar(salvo); return; }

  const estilo = document.createElement("style");
  estilo.id = "tema-alternar-estilo";
  estilo.textContent = `
    #tema-alternar {
      --fundo: #FFFFFF; --borda: #E3E6EB; --icone: #3F4A5C;
      position: fixed; right: 0; bottom: 96px; z-index: 999990;
      width: 42px; height: 36px; padding: 0 2px 0 0;
      display: grid; place-items: center;
      border: 1px solid var(--borda); border-right: 0; border-radius: 18px 0 0 18px;
      background: var(--fundo); color: var(--icone);
      box-shadow: 0 2px 12px rgba(15, 23, 42, .08);
      cursor: pointer; -webkit-tap-highlight-color: transparent;
      transform: translateX(20px); opacity: .5;
      transition: transform .35s cubic-bezier(.2,.8,.2,1), opacity .35s ease;
    }
    #tema-alternar[data-tema="escuro"] {
      --fundo: #151E31; --borda: rgba(255,255,255,.14); --icone: #FBBF24;
      box-shadow: 0 2px 12px rgba(0, 0, 0, .35);
    }
    #tema-alternar:hover, #tema-alternar:focus-visible { transform: translateX(0); opacity: 1; }
    #tema-alternar:focus-visible { outline: 2px solid #3891C0; outline-offset: 2px; }
    #tema-alternar.rolando { transform: translateX(44px); opacity: 0; }
    #tema-alternar svg {
      grid-area: 1 / 1; width: 18px; height: 18px;
      transition: transform .5s cubic-bezier(.2,.8,.2,1), opacity .3s ease;
    }
    #tema-alternar[data-tema="claro"] .sol { opacity: 0; transform: rotate(-90deg) scale(.4); }
    #tema-alternar[data-tema="escuro"] .lua { opacity: 0; transform: rotate(90deg) scale(.4); }
    @media (hover: none) { #tema-alternar { transform: translateX(12px); opacity: .75; } }
    @media print { #tema-alternar { display: none; } }
    @media (prefers-reduced-motion: reduce) {
      #tema-alternar, #tema-alternar svg { transition: none; }
    }
    #tema-veu {
      position: fixed; inset: 0; z-index: 999999; pointer-events: none;
      opacity: 0; transition: opacity .28s ease;
    }`;
  document.head.appendChild(estilo);

  botao = document.createElement("button");
  botao.id = "tema-alternar";
  botao.type = "button";
  botao.innerHTML = `
    <svg class="lua" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"
         stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7z"/>
    </svg>
    <svg class="sol" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"
         stroke-linecap="round" aria-hidden="true">
      <circle cx="12" cy="12" r="4.2"/>
      <path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>
    </svg>`;
  pintar(salvo);

  botao.addEventListener("click", () => {
    const alvo = botao.dataset.tema === "escuro" ? "Light" : "Dark";
    pintar(alvo);
    const veu = document.createElement("div");
    veu.id = "tema-veu";
    veu.style.background = FUNDO[alvo];
    document.body.appendChild(veu);
    requestAnimationFrame(() => { veu.style.opacity = "1"; });
    localStorage.setItem(K, JSON.stringify(alvo));
    setTimeout(() => location.reload(), 300);
  });

  // some enquanto a página rola, volta quando para
  let parado;
  document.addEventListener("scroll", () => {
    botao.classList.add("rolando");
    clearTimeout(parado);
    parado = setTimeout(() => botao.classList.remove("rolando"), 900);
  }, {capture: true, passive: true});

  document.body.appendChild(botao);
})();
""" % {"versao": VERSAO_CHAVE}

# O DOMPurify do st.html apaga o script inteiro se o texto tiver "<" seguido de
# letra ou "/" (as tags do SVG): dentro do JS vira "\\x3c", que dá no mesmo.
_JS = "<script>" + re.sub(r"<(?=[A-Za-z/!])", r"\\x3c", _CORPO) + "</script>"


def botao_tema() -> None:
    """Põe o botão flutuante; o contêiner some, o botão vai pro `body`."""
    with st.container(key="tema-script"):
        st.html(_JS, unsafe_allow_javascript=True)
