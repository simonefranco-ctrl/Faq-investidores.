# Seazone FAQ Generator

Skill (Claude / Claude Code / Cowork) que gera a **Central de dúvidas dos
investidores da Seazone Investimentos** como uma página HTML única,
autocontida e estilizada — com hero, busca, filtro por categorias, acordeão de
perguntas e cartão de contato.

Todo o visual fica no gerador. Para criar ou atualizar a página, basta editar um
arquivo de conteúdo em JSON e rodar um comando — sem instalar nada além do
Python 3.

## Estrutura

```
seazone-faq-generator/
├── SKILL.md                       # Instruções da skill (frontmatter + guia)
├── scripts/
│   └── generate_faq.py            # Gerador: JSON de conteúdo -> HTML
├── assets/
│   └── conteudo_padrao.json       # Conteúdo atual do FAQ (15 perguntas, 7 categorias)
├── references/
│   └── schema_conteudo.md         # Esquema completo do JSON de conteúdo
├── README.md
└── LICENSE
```

## Uso rápido

Reproduzir a página atual:

```bash
python scripts/generate_faq.py -o FAQ_Seazone_Investidores.html
```

Gerar a partir de um conteúdo personalizado:

```bash
python scripts/generate_faq.py meu_conteudo.json -o FAQ_Seazone_Investidores.html
```

Depois é só abrir o arquivo HTML gerado em qualquer navegador.

## Como editar o conteúdo

1. Copie `assets/conteudo_padrao.json` para um arquivo novo.
2. Edite perguntas, categorias, contato e textos do cabeçalho.
3. Mantenha o bloco `stats` coerente (total de perguntas e de categorias).
4. Rode o gerador e confira o resultado no navegador.

O esquema completo do JSON está em [`references/schema_conteudo.md`](references/schema_conteudo.md).
O tema suporta até **7 categorias**.

## Instalação como skill

Copie a pasta `seazone-faq-generator/` para o diretório de skills do seu
ambiente (por exemplo, `~/.claude/skills/`). A skill é acionada quando você pede
para gerar ou atualizar o FAQ dos investidores da Seazone.

## Requisitos

- Python 3.8+ (apenas biblioteca padrão).
