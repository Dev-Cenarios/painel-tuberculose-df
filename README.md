<p align="center">
  <img src="assets/cenarios_logo.webp" alt="Cenários+" height="72">
</p>

<h1 align="center">Painel de Monitoramento da Tuberculose · Distrito Federal</h1>

<p align="center">
  Vigilância da tuberculose nas <b>35 Regiões Administrativas</b> e nas <b>7 Regiões de Saúde</b> do DF,<br>
  com os números contados como no Boletim Epidemiológico da SES-DF.
</p>

<p align="center">
  <a href="https://painel.cenarios.unb.br/cenarios/dftb/"><img src="https://img.shields.io/badge/%E2%96%B6%20Ver%20o%20painel%20no%20ar-0092C3?style=for-the-badge" alt="Ver o painel no ar"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/eixo-Tuberculose-CA6F43" alt="Eixo Tuberculose">
  <img src="https://img.shields.io/badge/dados-2010%E2%80%932024-0092C3" alt="Dados de 2010 a 2024">
  <img src="https://img.shields.io/badge/Python-3.13-0092C3?logo=python&logoColor=white" alt="Python 3.13">
  <img src="https://img.shields.io/badge/Streamlit-1.61-0092C3?logo=streamlit&logoColor=white" alt="Streamlit 1.61">
  <img src="https://img.shields.io/badge/entrega-Docker-0092C3?logo=docker&logoColor=white" alt="Entrega em Docker">
  <a href="https://github.com/Dev-Cenarios/painel-tuberculose-df/actions/workflows/ci.yml"><img src="https://github.com/Dev-Cenarios/painel-tuberculose-df/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
</p>

<p align="center">
  <a href="https://painel.cenarios.unb.br/cenarios/dftb/"><img src="docs/img/painel.webp" alt="Tela do painel em 2024: seis indicadores, mapa de incidência por Região Administrativa e canal endêmico" width="100%"></a>
</p>

Este repositório guarda o painel que a equipe do Cenários+ montou para
acompanhar a tuberculose no Distrito Federal. Ele mostra, para o DF inteiro e
para cada Região Administrativa e Região de Saúde, quantos casos novos, qual a
incidência, quantos se curam, quantos abandonam o tratamento, quantos têm
coinfecção com o HIV e quantos morrem, e como isso se distribui no mapa, no
tempo, por idade e pelos campos da ficha de notificação. As definições são as
do Boletim Epidemiológico da Secretaria de Saúde do DF, e o painel é pensado
para as equipes de vigilância das regiões.

---

## Sobre o Projeto

O Programa Cenários, coordenado pelo Prof. Dr. Walter Massa Ramalho da
Universidade de Brasília (UnB), é uma iniciativa científica e tecnológica que
reúne pesquisadores, gestores de saúde e parceiros nacionais e internacionais
para desenvolver soluções inovadoras no enfrentamento de doenças determinadas
socialmente. Atualmente, o programa é composto por dois grandes eixos de
pesquisa:

### 1. Hanseníase – Modelagem de Cenários de Risco
Cenários Hanseníase tem como objetivo identificar áreas de risco e cadeias
invisíveis de transmissão da hanseníase no Brasil, com foco especial nas
regiões metropolitanas de Brasília (DF), Recife (PE), Palmas (TO) e demais
capitais. A proposta integra inteligência artificial generativa,
georreferenciamento por setores censitários e rastreamento de contatos. Os
resultados incluem um dashboard nacional, algoritmos de análise espacial e
temporal, e relatórios técnicos para subsidiar ações estratégicas do SUS,
com foco na redução de desigualdades e modernização da vigilância.

### 2. Tuberculose – Cenários de Risco e Determinantes Sociais
Cenários TB visa apoiar a eliminação da tuberculose como problema de saúde
pública no Brasil e em países lusófonos africanos e latino-americanos. A
pesquisa combina modelagem epidemiológica, vinculação de bases de dados
(linkage) e estratificação de cenários para avaliar a situação dos
municípios e orientar ações prioritárias. Entre as entregas previstas estão
toolkits com árvores de decisão e IA, dashboards interativos, matrizes de
indicadores e metodologias de microplanejamento integradas à atenção
primária. Também serão promovidas parcerias com municípios e capacitações
para gestores de saúde.

Este painel, o **painel-tuberculose-df**, é uma das entregas do eixo Tuberculose, com foco no monitoramento da tuberculose por Região Administrativa e Região de Saúde do Distrito Federal.

[Saiba mais sobre o projeto!](https://cenarios.unb.br/tuberculose-cenarios-de-risco-e-determinantes-sociais/)

### Abordagem Comum
Ambos os projetos compartilham princípios e tecnologias:

* Uso de dados sociais, econômicos e epidemiológicos para subsidiar decisões.
* Georreferenciamento de casos para detalhamento espacial.
* Análise temporal para identificar tendências e rupturas.
* Ferramentas digitais abertas para garantir transparência e replicabilidade.
* Interação com gestores e oficinas de validação para alinhar resultados às
  necessidades locais.

Essa atuação integrada fortalece o SUS, promove equidade em saúde e
posiciona o Brasil na vanguarda da aplicação de ciência de dados e
inteligência artificial em saúde pública.

---

## Sumário

1. [Funcionalidades](#1-funcionalidades)
2. [Estrutura do projeto](#2-estrutura-do-projeto)
3. [Fonte de dados](#3-fonte-de-dados)
4. [Tecnologias e pré-requisitos](#4-tecnologias-e-pré-requisitos)
5. [Instalação](#5-instalação)
6. [Troubleshooting](#6-troubleshooting)
7. [Desenvolvedores](#7-desenvolvedores)

---

## 1. Funcionalidades

| | O que faz |
|---|---|
| **Seis indicadores** | Casos novos, incidência, cura, abandono, coinfecção TB-HIV e mortalidade, com o valor do ano, a variação contra o ano anterior e uma minissérie. |
| **Frase de leitura rápida** | Uma linha no topo resume o ano do território aberto: casos novos, incidência, comparação com o ano anterior e a cura frente à meta de 85%. |
| **Mapa por RA ou Região de Saúde** | Quatro métricas (casos, incidência, cura, abandono) e duas escalas de cor (quebras naturais e quartis). Clicar numa região, no ranking ou na busca faz o painel inteiro mostrar só ela. |
| **Busca e trilha** | Busca por nome da Região Administrativa e a trilha DF › Região de Saúde › RA, que volta um nível com um clique. |
| **Aba da região** | Com uma região aberta, mostra a posição dela entre as demais, um gráfico de teia contra o DF e a série ao lado da do Distrito Federal. |
| **Evolução temporal** | Canal endêmico com os cinco anos anteriores e epicurva por mês. |
| **Desfechos** | Caminho dos casos novos (diagrama de Sankey) e cura por ano com as metas. |
| **Ranking e pirâmide etária** | Ranking das regiões e a distribuição por sexo e idade. |
| **Indicadores do Boletim da SES-DF** | Os gráficos do Boletim em seis abas: incidência, diagnóstico e tratamento, perfil, desfecho, coinfecção TB-HIV e populações vulneráveis, com a Região de Saúde selecionada em destaque. |
| **Tópicos de interesse** | Situação de encerramento, forma clínica, coinfecção HIV, teste molecular rápido, raça/cor, agravos, situação de rua e tratamento diretamente observado. |
| **Link que guarda a tela** | Ano, métrica e região ficam no endereço: o link copiado abre a mesma visão. |
| **Tema claro e escuro, e celular** | Claro por padrão, escuro num botão; o layout se ajusta a telas pequenas. |

---

## 2. Estrutura do projeto

```text
painel-tuberculose-df/
├── app.py                  # ponto de entrada: a página do painel
├── src/
│   ├── data/               # leitura e cálculo: indicadores, regiões, canal, tópicos
│   ├── doencas/            # configuração da tuberculose: cores, rótulos, faixas do mapa
│   ├── theme/              # identidade visual: cartões, faixa do título, tema
│   ├── grafico_boletim.py  # os gráficos do Boletim da SES-DF
│   └── estado.py           # navegação DF › Região de Saúde › RA
├── scripts/                # extração do SINAN, do SIM e da população, e preparo da geometria
├── tests/                  # testes automatizados, incluindo conferência contra o Boletim
├── assets/                 # logo, bandeira e imagem de prévia
├── vendor/                 # cenarios-core, núcleo comum dos painéis (mapa e gráficos)
├── Dockerfile              # imagem do painel, com os dados dentro
└── docker-compose.yml      # subir com um comando
```

---

## 3. Fonte de dados

| Fonte | O que entra | Granularidade |
|---|---|---|
| **SINAN** (Sistema de Informação de Agravos de Notificação), georreferenciado | Casos de tuberculose com residência no DF | caso, por RA e Região de Saúde |
| **SIM** (Sistema de Informações sobre Mortalidade) | Óbitos por tuberculose | DF, ano |
| **IPEDF** | População por Região Administrativa, a mesma do Boletim da SES-DF | RA, ano |
| **SES-DF** | Boletim "Panorama epidemiológico da tuberculose no Distrito Federal, 2021 a 2025", usado como referência | DF e região |

- **Período:** 2010 a 2024.
- **Régua:** as definições são as do Boletim da SES-DF, aplicadas ao microdado; nada é copiado do PDF. As diferenças encontradas e como foram resolvidas estão em [`tests/paridade/excecoes.md`](tests/paridade/excecoes.md).
- **Privacidade (LGPD):** a imagem não leva dado nominal; o painel lê só o que já foi agregado ou despersonalizado.

---

## 4. Tecnologias e pré-requisitos

| Camada | Tecnologia |
|---|---|
| Linguagem | Python 3.13 |
| Aplicação | Streamlit 1.61 |
| Dados | DuckDB 1.5 sobre Parquet, pandas 3.0, GeoPandas 1.1 |
| Mapa e gráficos | deck.gl (pydeck 0.9) e ECharts, via [cenarios-core](vendor/) 0.24 |
| Entrega | Docker, com `HEALTHCHECK` |

**Para rodar:** Python 3.13 ou Docker, e os dados (ver seção 3).
Gerar os dados exige acesso ao banco do projeto.

---

## 5. Instalação

### Rodar para desenvolvimento

```bash
git clone https://github.com/Dev-Cenarios/painel-tuberculose-df.git
cd painel-tuberculose-df
python -m venv .venv
source .venv/bin/activate        # no Windows: .venv\Scripts\activate
pip install -r requirements.lock.txt
streamlit run app.py             # abre em http://localhost:8501
pytest                           # testes; os que dependem de dados são pulados sem eles
```

### Subir com Docker

```bash
PORTA=8080 BASE_URL_PATH=cenarios/dftb docker compose up -d --build
```

Atrás de um proxy, o Streamlit precisa de WebSocket no nginx:

```nginx
location /cenarios/dftb/ {
    proxy_pass http://127.0.0.1:8080/cenarios/dftb/;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_set_header Host $host;
    proxy_read_timeout 86400;
}
```

---

## 6. Troubleshooting

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| A página abre e fica em branco atrás do proxy | o `location` do nginx não repassa WebSocket | use o bloco da seção 5, com `Upgrade` e `Connection` |
| Painel abre na raiz, mas não no subcaminho | `BASE_URL_PATH` diferente do caminho do proxy | use o mesmo caminho nos dois, sem barra no começo nem no fim |
| Algumas notificações não aparecem no mapa | o caso não tem RA identificada | o painel informa quantas ficaram de fora logo abaixo do mapa |
| Mudou código em `src/` e nada mudou na tela | o Streamlit não recarrega módulos importados | reinicie o `streamlit run` |

---

## 7. Desenvolvedores

| Nome | Papel | Contato |
|---|---|---|
| Matheus Cardoso | desenvolvimento do painel | *a confirmar* |

---

<p align="center">
  <img src="assets/cenarios_logo.webp" alt="Cenários+" height="36"><br>
  <sub>
    Programa Cenários · Universidade de Brasília<br>
    <a href="https://painel.cenarios.unb.br/">Todos os painéis</a> ·
    <a href="https://cenarios.unb.br/">cenarios.unb.br</a> ·
    Licença MIT · <a href="CITATION.cff">Como citar</a>
  </sub>
</p>
