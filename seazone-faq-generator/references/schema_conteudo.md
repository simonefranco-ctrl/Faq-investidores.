# Esquema do arquivo de conteúdo (JSON)

Este documento descreve, campo a campo, o JSON que alimenta o gerador
`scripts/generate_faq.py`. Use `assets/conteudo_padrao.json` como ponto de
partida — ele contém um exemplo real e completo.

## Estrutura geral

```json
{
  "page_title": "FAQ — Seazone Investimentos",
  "brand": "Seazone Investimentos",
  "title": "Central de dúvidas<br>dos investidores",
  "subtitle": "Texto curto de apoio sob o título.",
  "search_placeholder": "Buscar dúvida...",
  "footer": "FAQ Seazone Investimentos — Atualizado em maio de 2026",
  "stats": [
    { "n": "3",  "label": "Tópicos de<br>boletos" },
    { "n": "15", "label": "Perguntas<br>respondidas" },
    { "n": "7",  "label": "Categorias<br>cobertas" }
  ],
  "contact": {
    "title": "Fale com a gente",
    "whatsapp": "+55 48 99820-0367",
    "email": "ri@seazone.com.br",
    "hint": "Ao entrar em contato, informe seu <strong>nome completo, número da cota e nome do empreendimento</strong>."
  },
  "categories": [
    {
      "pill": "Boletos",
      "section": "Boletos",
      "questions": [
        {
          "q": "Não recebi o boleto do mês. O que faço?",
          "search": "não recebi boleto email reenvio",
          "badge": "Boletos",
          "answer_html": "Os boletos são enviados <strong>após o dia 10</strong>..."
        }
      ]
    }
  ]
}
```

## Campos de topo

| Campo                | Tipo   | Obrigatório | Observações |
|----------------------|--------|-------------|-------------|
| `page_title`         | string | recomendado | Título da aba do navegador. |
| `brand`              | string | recomendado | Marca exibida no hero. |
| `title`              | string | recomendado | Título grande. Aceita HTML simples (`<br>`). |
| `subtitle`           | string | opcional    | Subtítulo do hero. Aceita HTML simples. |
| `search_placeholder` | string | opcional    | Padrão: "Buscar dúvida...". |
| `footer`             | string | opcional    | Rodapé. |
| `logo_svg`           | string | opcional    | SVG do logo. Se omitido, usa o logo padrão da Seazone. |
| `stats`              | array  | opcional    | Cartões numéricos no topo do cartão branco. |
| `contact`            | object | recomendado | Bloco de contato ao final. |
| `categories`         | array  | **sim**     | Categorias e perguntas. |

## `stats[]`

Cada item: `n` (número, exibido grande) e `label` (texto pequeno, aceita `<br>`).
Mantenha esses valores coerentes com o conteúdo real (total de perguntas,
número de categorias, etc.).

## `contact`

| Campo      | Tipo   | Observações |
|------------|--------|-------------|
| `title`    | string | Padrão: "Fale com a gente". |
| `whatsapp` | string | Se vazio/ausente, a linha do WhatsApp não aparece. |
| `email`    | string | Se vazio/ausente, a linha de e-mail não aparece. |
| `hint`     | string | Texto de orientação. Aceita HTML simples (`<strong>`). |

## `categories[]`

A **ordem** importa: a cada categoria é atribuída uma letra (A, B, C, ... até G)
que determina o ícone e a cor do selo. Máximo de **7 categorias**.

| Campo       | Tipo   | Observações |
|-------------|--------|-------------|
| `pill`      | string | Texto da pílula de filtro no topo. |
| `section`   | string | Título da seção (caixa-alta no visual). |
| `questions` | array  | Lista de perguntas da categoria. |

## `questions[]`

| Campo         | Tipo   | Escapado? | Observações |
|---------------|--------|-----------|-------------|
| `q`           | string | sim       | Pergunta (texto puro). |
| `search`      | string | sim       | Palavras-chave para a busca localizar a pergunta. |
| `badge`       | string | sim       | Rótulo do selo na resposta. Costuma repetir o nome da categoria. |
| `answer_html` | string | **não**   | Resposta em HTML confiável. |

### Markup permitido em `answer_html`

Como esse campo é inserido como HTML, você pode estruturar a resposta:

- `<strong>...</strong>` para ênfase.
- `<br>` e `<br><br>` para quebras de linha.
- Listas ordenadas: `<ol><li>...</li></ol>`.
- Listas com marcadores: `<ul><li>...</li></ul>` (aninháveis dentro de `<ol>`).
- Caixa de alerta âmbar:
  `<div class="alert-box">⚠️ Texto do alerta.</div>`

Não inclua `<script>` nem HTML não confiável aqui — o objetivo é apenas
formatar o texto da resposta.

## Validações úteis antes de gerar

- O total de perguntas confere com o número exibido em `stats`?
- O número de categorias confere com `stats` e não passa de 7?
- Cada pergunta tem `q`, `badge` e `answer_html`?
- O JSON é válido? (vírgulas, aspas, chaves balanceadas)
