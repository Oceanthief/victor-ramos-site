# victor-ramos-site

Portfólio profissional de **Victor Ramos Alves de Matos** — Data & Business Analytics
(Juiz de Fora, MG).

🔗 **https://oceanthief.github.io/victor-ramos-site/**

## Posicionamento

O site comunica a interseção **Negócios × Dados × Tecnologia**: formação em contabilidade
e finanças corporativas (CRC-MG 136287/O, na contabilidade desde 2019, ERP corporativo)
combinada com capacidades técnicas em SQL, Python, Power BI e engenharia de dados.

O conteúdo é sincronizado com o currículo mais recente. Ao atualizar um emprego,
formação ou projeto, altere **os quatro lugares**: `cv.html`, `en/cv.html`,
`experiencia.html` e a seção de experiência de `index.html` / `en/index.html`.

## Estrutura

```
index.html                                  Home (hero, prova, projeto, posicionamento,
                                            stack, experiência, foco, contato)
projetos.html                               Trabalho — índice de projetos
dados.html                                  Dados abertos — os 4 datasets de corrida do Kaggle
projetos/chicago-marathon-analytics.html    Estudo de caso — concluído (Projeto 01)
projetos/i-got-it.html                      Estudo de caso — produto no ar (Projeto 02)
projetos/oceanthief-run.html                Estudo de caso — site de corrida no ar (Projeto 03)
projetos/credit-card-fraud-2026.html        Estudo de caso — fraude em cartão, concluído (Projeto 08)
imagens/i-got-it/                           Capturas do app em produção
imagens/oceanthief-run/                     Capturas do site de corrida (24 e 27/11/2026; números ao vivo)
imagens/credit-card-fraud-2026/             Gráficos do estudo de fraude (SVG, PT e EN), gerados no
                                            repositório do projeto, não aqui
experiencia.html                            Linha do tempo profissional + formação
about.html                                  Sobre — narrativa de evolução
estante.html                                Aprendizado (livros) — fora da nav principal
blog.html                                   Lab — notas técnicas
posts/                                      Artigos (um HTML por post)
                                            (inclui determinismo-vs-probabilismo.html, com diagramas SVG inline)
                                            (inclui criptografia-matematica-invisivel.html: 4 diagramas SVG inline;
                                            experimento em scripts/cripto_demo.py)
cv.html                                     Currículo web (fonte do PDF)
curriculo.pdf                               PDF gerado de cv.html (scripts/gerar_pdf.py)
curriculo-en.pdf                            PDF gerado de en/cv.html
scripts/gerar_pdf.py                        Gera os dois PDFs do currículo
404.html                                    Página de erro

en/                                         Versão em inglês
  index.html · about.html · cv.html · dados.html
  projetos/chicago-marathon-analytics.html
  projetos/i-got-it.html
  projetos/oceanthief-run.html
  projetos/credit-card-fraud-2026.html

style.css                                   Sistema de design (tokens, componentes,
                                            dark mode, responsivo, impressão)
js/site.js                                  Header/rodapé bilíngues, tema, menu,
                                            reveal e contadores
js/oceanthief-ao-vivo.js                    Números ao vivo do The Oceanthief Run
```

## Como funciona

- **Site estático puro** — sem build, sem dependências, sem framework. Abrir `index.html`
  ou servir a pasta já funciona.
- **Header e rodapé** são injetados por `js/site.js` (fonte única). Cada página declara:
  ```html
  <body data-page="trabalho" data-lang="pt" data-root="../">
  ```
  - `data-page` marca o link ativo na navegação;
  - `data-lang` (`pt` | `en`) escolhe o dicionário de rótulos e o destino do seletor de idioma;
  - `data-root` é o caminho até a raiz do site (vazio na raiz, `../` em subpastas).
- **Dark mode** com persistência em `localStorage` e detecção da preferência do sistema.
  O script inline no `<head>` aplica o tema antes da primeira pintura, evitando flash.
- **Animações** (reveal e contadores numéricos) degradam para o estado final quando
  `prefers-reduced-motion` está ativo ou quando o JavaScript não roda.

## Sistema de design

Tokens em `:root` no topo de `style.css`. O tema escuro redefine **apenas os tokens**.

| Token | Claro | Escuro |
|---|---|---|
| `--paper` | `#F5F4EF` | `#121110` |
| `--ink` | `#111111` | `#EDECE7` |
| `--ink-2` | `#6B6B6B` | `#9A968D` |
| `--accent` | `#A0442A` | `#E0785A` |

Contraste do texto secundário e do destaque verificado em ≥ 4.5:1 nos dois temas.
Tipografia: **Inter** (interface e texto) + **IBM Plex Mono** (rótulos, métricas e código).
Espaçamento em escala 4pt (`--s-1` … `--s-10`).

## O PDF do currículo

Desde 21/10/2026, **`cv.html` é a fonte única do currículo**. Os PDFs são gerados a
partir das páginas web, com o CSS de impressão de `style.css`:

```bash
python scripts/gerar_pdf.py   # cv.html -> curriculo.pdf · en/cv.html -> curriculo-en.pdf
```

Fluxo para qualquer mudança no currículo: edite `cv.html` e `en/cv.html`, rode o script,
confira o PDF e faça o commit dos três juntos. Assim o PDF e o site não divergem mais —
o problema que o antigo `SYNC-CV.md` existia para controlar.

Antes, o PDF era um documento autoral no Word. Ao trocar pela versão gerada, saíram
coisas que só existiam no Word, como o telefone.

## Novo post no Lab

1. Copie um arquivo de `posts/` e edite o conteúdo (envolva o texto em `class="prose"`).
2. Adicione a entrada em `blog.html`.
3. Acrescente a URL em `sitemap.xml`.

## Números do Kaggle

A página `dados.html` cita contagens que vêm da API pública do Kaggle e envelhecem a
cada dataset novo. Para reconferir:

```bash
curl -s "https://www.kaggle.com/api/v1/datasets/list?user=ramostherunning"
```

Some `downloadCount`, `viewCount`, `voteCount` e a média de `usabilityRating` **só dos 4 datasets
de corrida** (Chicago, PJF, IRONMAN, Buenos Aires). Os datasets de futebol não aparecem no site
desde 03/12/2026.
Os volumes por dataset (registros, partidas, edições) saem do `subtitle` e da `description`
de cada um. A data da última conferência aparece no rodapé da própria página, em pt e en —
atualize-a junto com os números.

## Números do The Oceanthief Run

O site de corrida (https://oceanthief.github.io/oceanthief-run/) se atualiza sozinho a
cada treino. Por isso os números dele aqui **não são fixos**: `js/oceanthief-ao-vivo.js`
lê o `data/site.json` publicado por ele e preenche os elementos marcados com
`data-oc="atividades|km|horas|ultimo|atualizado|fonte"` — no estudo de caso, em
`projetos.html`, `index.html` e `en/index.html` (no cartão do projeto e na faixa de
números do topo). O valor escrito no HTML só aparece se a leitura falhar; pode ficar
como está.

Se o site de corrida ganhar domínio próprio, troque `URL_DADOS` no topo do script e os
links "Abrir o site" (busque por `oceanthief-run/`). O que é fixo e envelhece, com data
na própria página: a tabela "A primeira semana no ar" (16 a 24/11/2026), o balanço
depois da correção do robô (até 27/11/2026), as contagens de rotas (277 e 680), de
figuras (23) e de resumos (8), e as capturas em `imagens/oceanthief-run/`.

## Publicação

GitHub Pages a partir da branch `main`. O arquivo `.nojekyll` desativa o processamento
Jekyll, garantindo que pastas e arquivos sejam servidos como estão.
