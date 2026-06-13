---
name: seazone-faq-generator
description: >-
  Gera a página HTML do FAQ (Central de dúvidas) dos investidores da Seazone
  Investimentos — uma página estática, autocontida e estilizada com a identidade
  visual da Seazone (navy + coral), com busca, filtro por categorias e acordeão.
  Use SEMPRE que alguém pedir para criar, gerar, montar, atualizar ou editar o
  FAQ da Seazone, a central de dúvidas dos investidores, a página de perguntas
  frequentes, ou quando trouxer uma lista de novas perguntas e respostas sobre
  boletos, pagamentos, ajuste de fluxo, distrato, inadimplência, cessão de
  titularidade ou documentação para publicar. Dispare mesmo que a pessoa não
  diga explicitamente "HTML" — basta falar em FAQ Seazone, central de dúvidas,
  perguntas dos investidores ou adicionar/alterar perguntas do FAQ.
---

# Gerador de FAQ — Seazone Investimentos

Esta skill gera a página de **FAQ dos investidores da Seazone** como um arquivo
HTML único, sem dependências externas (CSS e JavaScript ficam embutidos no
próprio arquivo). A página tem hero com a marca, campo de busca, cartões de
estatística, pílulas de filtro por categoria, acordeão de perguntas e um cartão
de contato.

Todo o visual está pré-definido no gerador. Para produzir ou atualizar a página,
você só edita um arquivo de **conteúdo em JSON** e roda o script. Isso mantém o
design sempre consistente e evita erros de formatação no HTML.

## Como gerar a página

O coração da skill é `scripts/generate_faq.py`. Ele lê um JSON de conteúdo e
escreve o HTML final.

Para **reproduzir a página atual** (conteúdo padrão que acompanha a skill):

```bash
python scripts/generate_faq.py -o FAQ_Seazone_Investidores.html
```

Para gerar a partir de um **conteúdo personalizado**:

```bash
python scripts/generate_faq.py meu_conteudo.json -o FAQ_Seazone_Investidores.html
```

O script imprime um resumo (número de categorias e de perguntas) ao terminar.
Não há bibliotecas a instalar — usa apenas a biblioteca padrão do Python 3.

## Fluxo recomendado

A maneira mais segura de atender a um pedido é partir do conteúdo padrão e
ajustá-lo, em vez de montar HTML na mão:

1. Copie `assets/conteudo_padrao.json` para um arquivo de trabalho.
2. Edite o JSON conforme o pedido (adicionar/remover/alterar perguntas,
   categorias, contato, estatísticas, textos do cabeçalho).
3. Lembre de manter o bloco `stats` coerente com o conteúdo — por exemplo, o
   contador de "Perguntas respondidas" deve bater com o total real de perguntas,
   e o de "Categorias cobertas" com o número de categorias. Faz sentido conferir
   isso porque esses números aparecem em destaque no topo da página.
4. Rode o gerador e abra o HTML para conferir visualmente.

## Estrutura do conteúdo (JSON)

O arquivo de conteúdo descreve a página inteira. Campos principais:

- `page_title` — título da aba do navegador.
- `brand` — texto da marca no hero (ex.: "Seazone Investimentos").
- `title` — título grande do hero (aceita `<br>` para quebra de linha).
- `subtitle` — subtítulo do hero.
- `search_placeholder` — texto do campo de busca.
- `stats` — lista de cartões de estatística, cada um com `n` (número) e `label`
  (texto, aceita `<br>`).
- `contact` — objeto com `title`, `whatsapp`, `email` e `hint` (HTML).
- `footer` — rodapé da página.
- `categories` — lista de categorias, **na ordem em que aparecem**. Cada
  categoria tem `pill` (texto da pílula de filtro), `section` (título da seção)
  e `questions`.
- Cada pergunta em `questions` tem:
  - `q` — o texto da pergunta (texto puro; é escapado automaticamente).
  - `search` — palavras-chave para a busca encontrar a pergunta (texto puro).
  - `badge` — rótulo do selo exibido na resposta.
  - `answer_html` — a resposta em HTML. Aqui você PODE usar `<strong>`, `<br>`,
    `<ol>/<li>`, `<ul>/<li>` e `<div class="alert-box">⚠️ ...</div>` para caixas
    de alerta. Esse campo é inserido como HTML confiável, então só coloque markup
    que você mesmo controla.

O tema suporta **até 7 categorias** (limite do conjunto de ícones/cores). A cada
categoria, na ordem do JSON, é atribuída automaticamente uma letra de A a G, que
define o ícone e a cor do selo. Você não precisa informar a letra.

Para o esquema completo, com exemplos de cada campo, leia
`references/schema_conteudo.md`.

## Observações de manutenção

O CSS e o JavaScript estão embutidos em `scripts/generate_faq.py` (constantes
`CSS` e `JS`) e foram copiados fielmente da página oficial. Altere-os apenas se a
intenção for mudar a identidade visual ou o comportamento de toda a página —
mudanças de conteúdo não exigem mexer no script.
