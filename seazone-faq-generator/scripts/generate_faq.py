#!/usr/bin/env python3
"""
Gerador da página de FAQ da Seazone Investimentos.

Lê um arquivo de conteúdo em JSON (perguntas, categorias, contato, etc.) e
produz uma página HTML estática, autocontida e estilizada — idêntica em
identidade visual ao FAQ oficial dos investidores.

Uso:
    python generate_faq.py [conteudo.json] [-o saida.html]

Se nenhum arquivo de conteúdo for informado, usa o conteúdo padrão que
acompanha a skill (assets/conteudo_padrao.json), reproduzindo a página
original.

O design (cores, ícones, tipografia, interações) vive todo neste script.
Você só precisa editar o JSON de conteúdo para mudar/adicionar perguntas.
"""

import argparse
import html
import json
import os
import sys

# Até 7 categorias são suportadas pelo tema (letras A..G). A ordem das
# categorias no JSON define qual letra/ícone/cor cada uma recebe.
CATEGORY_LETTERS = ["A", "B", "C", "D", "E", "F", "G"]

# ---------------------------------------------------------------------------
# CSS — copiado fielmente do FAQ oficial. Não altere a não ser que queira
# mudar a identidade visual de toda a página.
# ---------------------------------------------------------------------------
CSS = r"""
  *{box-sizing:border-box;margin:0;padding:0}
  :root{
    --navy:#1F2A5E;--navy-2:#27336E;--navy-dark:#161F47;--navy-deep:#10173A;
    --coral:#F4695C;--coral-dark:#E2554A;--coral-light:#FDEAE6;
    --bg:#ffffff;--bg2:#f6f7fb;--bg3:#eef0f7;
    --text:#1a2036;--text2:#565d76;--text3:#8a90a6;--border:#e6e8f1;
    --shadow-sm:0 1px 2px rgba(16,23,58,.05),0 2px 6px rgba(16,23,58,.06);
    --shadow-md:0 6px 14px -6px rgba(16,23,58,.14),0 16px 40px -18px rgba(16,23,58,.22);
    --shadow-hero:0 26px 60px -22px rgba(16,23,58,.5);
    --cA:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231F2A5E' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 3h12a1 1 0 0 1 1 1v17l-3-2-3 2-3-2-3 2V4a1 1 0 0 1 1-1z'/%3E%3Cpath d='M9 8h6'/%3E%3Cpath d='M9 12h6'/%3E%3C/svg%3E");--cB:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%232563EB' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='2' y='5' width='20' height='14' rx='2.5'/%3E%3Cpath d='M2 10h20'/%3E%3Cpath d='M6 15h4'/%3E%3C/svg%3E");--cC:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23C77A1A' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 6h8'/%3E%3Cpath d='M16 6h4'/%3E%3Ccircle cx='14' cy='6' r='2'/%3E%3Cpath d='M4 12h2'/%3E%3Cpath d='M10 12h10'/%3E%3Ccircle cx='8' cy='12' r='2'/%3E%3Cpath d='M4 18h10'/%3E%3Cpath d='M18 18h2'/%3E%3Ccircle cx='16' cy='18' r='2'/%3E%3C/svg%3E");
    --cD:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23E2554A' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M7 3h7l5 5v12a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z'/%3E%3Cpath d='M14 3v5h5'/%3E%3Cpath d='M9.5 13l4 4'/%3E%3Cpath d='M13.5 13l-4 4'/%3E%3C/svg%3E");--cE:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23D9602A' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z'/%3E%3Cpath d='M12 9v4'/%3E%3Cpath d='M12 17h.01'/%3E%3C/svg%3E");--cF:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%236D4AC9' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M17 2l4 4-4 4'/%3E%3Cpath d='M3 11V9a4 4 0 0 1 4-4h14'/%3E%3Cpath d='M7 22l-4-4 4-4'/%3E%3Cpath d='M21 13v2a4 4 0 0 1-4 4H3'/%3E%3C/svg%3E");--cG:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%234A5578' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z'/%3E%3Cpath d='M14 3v5h5'/%3E%3Cpath d='M8.5 16c1-1.2 2-1.2 3 0s2 1.2 3 0'/%3E%3C/svg%3E");
  }
  body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;
    background:radial-gradient(1100px 560px at 50% -8%,#e9ecf6 0%,#eef0f7 45%,#e7eaf3 100%);
    min-height:100vh;display:flex;flex-direction:column;align-items:center;padding:2.5rem 1rem;
    color:var(--text);-webkit-font-smoothing:antialiased}
  .app{width:100%;max-width:700px}

  /* HERO */
  .hero{background:linear-gradient(150deg,#161F47 0%,#1F2A5E 52%,#27336E 100%);
    padding:2.5rem 2rem 3.5rem;position:relative;overflow:hidden;border-radius:24px 24px 0 0;
    box-shadow:var(--shadow-hero)}
  .hero::before{content:"";position:absolute;inset:0;opacity:.5;pointer-events:none;
    background-image:
      radial-gradient(circle at 10px 20px,transparent 9px,rgba(255,255,255,.055) 10px,rgba(255,255,255,.055) 11px,transparent 12px),
      radial-gradient(circle at 0 0,transparent 9px,rgba(255,255,255,.055) 10px,rgba(255,255,255,.055) 11px,transparent 12px),
      radial-gradient(circle at 20px 0,transparent 9px,rgba(255,255,255,.055) 10px,rgba(255,255,255,.055) 11px,transparent 12px);
    background-size:20px 20px}
  .hero::after{content:"";position:absolute;inset:0;pointer-events:none;
    background:radial-gradient(460px 240px at 90% 2%,rgba(244,105,92,.28),transparent 68%)}
  .hero-deco{position:absolute;width:230px;height:230px;border-radius:50%;border:1px solid rgba(255,255,255,.10);top:-82px;right:-60px}
  .hero-deco2{position:absolute;width:130px;height:130px;border-radius:50%;border:1px solid rgba(244,105,92,.22);bottom:-46px;left:46px}
  .hero-top{display:flex;align-items:center;gap:13px;margin-bottom:1.5rem;position:relative;z-index:2}
  .hero-logo{width:52px;height:52px;border-radius:15px;display:flex;align-items:center;justify-content:center;overflow:hidden;flex-shrink:0;box-shadow:0 10px 22px -10px rgba(16,23,58,.7)}
  .hero-logo svg{width:100%;height:100%;display:block}
  .hero-brand{font-size:12px;font-weight:700;color:rgba(255,255,255,.82);letter-spacing:.16em;text-transform:uppercase}
  .hero-title{font-size:30px;font-weight:750;color:#fff;line-height:1.15;margin-bottom:.6rem;letter-spacing:-.02em;position:relative;z-index:2}
  .hero-sub{font-size:14.5px;color:rgba(255,255,255,.74);line-height:1.65;max-width:92%;position:relative;z-index:2}

  /* CARD */
  .card{background:var(--bg);border:1px solid var(--border);border-top:none;border-radius:0 0 24px 24px;box-shadow:var(--shadow-md)}

  /* SEARCH */
  .search-wrap{padding:1.5rem 1.6rem .7rem}
  .search-box-wrap{position:relative}
  .search-ico{position:absolute;left:15px;top:50%;transform:translateY(-50%);font-size:15px;color:var(--text3);pointer-events:none}
  .search-inp{width:100%;height:48px;padding:0 1rem 0 2.8rem;border-radius:14px;border:1px solid var(--border);background:var(--bg2);font-size:14.5px;color:var(--text);outline:none;transition:all .18s ease;font-family:inherit}
  .search-inp::placeholder{color:var(--text3)}
  .search-inp:focus{border-color:var(--coral);background:#fff;box-shadow:0 0 0 4px rgba(244,105,92,.14)}

  /* STATS */
  .stats{display:grid;grid-template-columns:repeat(3,1fr);gap:.7rem;padding:.7rem 1.6rem 1.1rem}
  .stat{padding:1rem .5rem;text-align:center;background:linear-gradient(180deg,#fbfcff,#f3f5fc);border:1px solid var(--border);border-radius:15px;transition:transform .18s ease,box-shadow .18s ease}
  .stat:hover{transform:translateY(-2px);box-shadow:var(--shadow-sm)}
  .stat-n{font-size:25px;font-weight:760;color:var(--navy);letter-spacing:-.02em}
  .stat-l{font-size:10.5px;color:var(--text3);margin-top:3px;line-height:1.35;font-weight:600}

  /* CATEGORY PILLS */
  .cats-wrap{padding:.2rem 1.6rem 1.2rem;display:flex;gap:8px;flex-wrap:wrap;border-bottom:1px solid var(--border)}
  .cat-pill{font-size:12.5px;padding:7px 14px;border-radius:11px;border:1px solid var(--border);background:#fff;color:var(--text2);cursor:pointer;transition:all .16s ease;white-space:nowrap;font-family:inherit;font-weight:600}
  .cat-pill:hover{background:var(--bg2);border-color:#d4d8e6;transform:translateY(-1px)}
  .cat-pill.active{background:var(--navy);border-color:var(--navy);color:#fff;box-shadow:0 8px 16px -7px rgba(31,42,94,.6)}

  /* SECTION LABEL */
  .section-label{font-size:11px;font-weight:700;letter-spacing:.11em;text-transform:uppercase;color:var(--text3);padding:1.35rem 1.6rem .45rem;display:flex;align-items:center;gap:9px}
  .section-label::before{content:"";width:18px;height:2.5px;border-radius:3px;background:var(--coral)}

  /* FAQ ITEMS */
  .faq-item{border-bottom:1px solid var(--border)}
  .faq-item:last-of-type{border-bottom:none}
  .faq-q{width:100%;text-align:left;background:none;border:none;padding:1.05rem 1.6rem;cursor:pointer;display:flex;align-items:center;gap:13px;transition:background .14s ease;font-family:inherit}
  .faq-q:hover{background:var(--bg2)}
  .faq-q>div{align-items:center !important;gap:13px !important;flex:1}
  /* category icon chip (reuses .faq-dot element) */
  .faq-dot{width:37px;height:37px;border-radius:11px;flex-shrink:0;margin:0;
    background-repeat:no-repeat;background-position:center;background-size:19px 19px;transition:transform .16s ease}
  .faq-q:hover .faq-dot{transform:scale(1.06)}
  .faq-item[data-cat="A"] .faq-dot{background-color:rgba(31,42,94,.10);background-image:var(--cA)}
  .faq-item[data-cat="B"] .faq-dot{background-color:rgba(37,99,235,.10);background-image:var(--cB)}
  .faq-item[data-cat="C"] .faq-dot{background-color:rgba(199,122,26,.13);background-image:var(--cC)}
  .faq-item[data-cat="D"] .faq-dot{background-color:rgba(226,85,74,.13);background-image:var(--cD)}
  .faq-item[data-cat="E"] .faq-dot{background-color:rgba(217,96,42,.13);background-image:var(--cE)}
  .faq-item[data-cat="F"] .faq-dot{background-color:rgba(109,74,201,.12);background-image:var(--cF)}
  .faq-item[data-cat="G"] .faq-dot{background-color:rgba(74,85,120,.12);background-image:var(--cG)}
  .faq-q-text{font-size:14.5px;font-weight:600;color:var(--text);line-height:1.4;flex:1;text-align:left;letter-spacing:-.01em}
  .faq-chevron{font-size:13px;color:var(--text3);flex-shrink:0;transition:transform .25s cubic-bezier(.4,0,.2,1);line-height:1}
  .faq-chevron.open{transform:rotate(180deg);color:var(--coral)}
  .faq-a{max-height:0;overflow:hidden;opacity:0;padding:0 1.6rem 0 4.6rem;
    transition:max-height .32s ease,opacity .26s ease,padding .32s ease}
  .faq-a.open{max-height:1600px;opacity:1;padding:.15rem 1.6rem 1.3rem 4.6rem}
  .faq-a-text{font-size:13.5px;color:var(--text2);line-height:1.78}
  .faq-a-text strong{color:var(--text);font-weight:650}
  .faq-a-text ol{padding-left:1.3rem;margin-top:.5rem}
  .faq-a-text ol>li{margin-bottom:.5rem}
  .faq-a-text ol>li::marker{color:var(--navy);font-weight:700}
  .faq-a-text ul{list-style:none;padding-left:.2rem;margin-top:.45rem}
  .faq-a-text ul li{position:relative;padding-left:1.15rem;margin-bottom:.4rem}
  .faq-a-text ul li::before{content:"";position:absolute;left:.1rem;top:.6em;width:6px;height:6px;border-radius:2px;background:var(--coral)}

  /* BADGES */
  .badge{display:inline-flex;align-items:center;gap:6px;font-size:11px;padding:4px 10px 4px 8px;border-radius:20px;font-weight:700;margin-bottom:.7rem;letter-spacing:.01em}
  .badge::before{content:"";width:13px;height:13px;background-repeat:no-repeat;background-position:center;background-size:contain;flex-shrink:0}
  .badge-A{background:#E7EAF5;color:#1F2A5E}.badge-A::before{background-image:var(--cA)}
  .badge-B{background:#DCE7FB;color:#1D4ED8}.badge-B::before{background-image:var(--cB)}
  .badge-C{background:#FBEFD9;color:#9A5B12}.badge-C::before{background-image:var(--cC)}
  .badge-D{background:#FDE5E1;color:#C0382C}.badge-D::before{background-image:var(--cD)}
  .badge-E{background:#FCE7D6;color:#B4521F}.badge-E::before{background-image:var(--cE)}
  .badge-F{background:#ECE6FA;color:#5733B0}.badge-F::before{background-image:var(--cF)}
  .badge-G{background:#EAECF3;color:#3C4663}.badge-G::before{background-image:var(--cG)}

  /* ALERT */
  .alert-box{background:#fff7ed;border-left:3px solid #f59e0b;border-radius:0 8px 8px 0;padding:.7rem .9rem;margin-top:.8rem;font-size:12.5px;color:#7c4a12;line-height:1.55;display:flex;gap:7px;align-items:flex-start}

  .no-results{padding:2.6rem 1.5rem;text-align:center;color:var(--text3);font-size:14px}

  /* CONTACT */
  .contact-card{margin:1.3rem 1.6rem 1.6rem;background:linear-gradient(150deg,#1F2A5E,#27336E);border-radius:18px;padding:1.5rem;position:relative;overflow:hidden;box-shadow:0 18px 38px -20px rgba(16,23,58,.7)}
  .contact-card::after{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(300px 160px at 92% 0,rgba(244,105,92,.3),transparent 70%)}
  .contact-deco{position:absolute;width:140px;height:140px;border-radius:50%;border:1px solid rgba(255,255,255,.09);top:-48px;right:-26px;pointer-events:none}
  .contact-title{font-size:11px;font-weight:700;color:rgba(255,255,255,.62);text-transform:uppercase;letter-spacing:.1em;margin-bottom:1rem;position:relative;z-index:1}
  .contact-row{display:flex;align-items:center;gap:13px;margin-bottom:.85rem;position:relative;z-index:1}
  .contact-row:last-of-type{margin-bottom:0}
  .contact-icon{width:38px;height:38px;border-radius:50%;background:rgba(255,255,255,.13);display:flex;align-items:center;justify-content:center;flex-shrink:0;font-size:17px;color:#fff}
  .contact-label{font-size:11px;color:rgba(255,255,255,.6);display:block;margin-bottom:1px}
  .contact-val{font-size:14.5px;color:#fff;font-weight:650}
  .contact-hint{margin-top:1rem;padding-top:.85rem;border-top:1px solid rgba(255,255,255,.15);font-size:12px;color:rgba(255,255,255,.6);line-height:1.55;position:relative;z-index:1}
  .contact-hint strong{color:rgba(255,255,255,.88);font-weight:650}

  footer{margin-top:1.5rem;font-size:11px;color:#9aa0b4;text-align:center;letter-spacing:.02em}
"""

# Logo SVG padrão (Seazone). Pode ser sobrescrito via campo "logo_svg".
DEFAULT_LOGO_SVG = (
    '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" role="img" '
    'aria-label="Seazone"><rect width="100" height="100" rx="24" fill="#2A3670"/>'
    '<path d="M63 21 h6 a2 2 0 0 1 2 2 v18 h-10 v-18 a2 2 0 0 1 2 -2 Z" fill="#F4695C"/>'
    '<path fill-rule="evenodd" fill="#F4695C" d="M50 16 C51.6 16 53.1 16.6 54.3 17.6 '
    "L82.5 41.5 C84 42.8 84.8 44.6 84.8 46.6 L84.8 78 C84.8 81.3 82.1 84 78.8 84 "
    "L21.2 84 C17.9 84 15.2 81.3 15.2 78 L15.2 46.6 C15.2 44.6 16 42.8 17.5 41.5 "
    "L45.7 17.6 C46.9 16.6 48.4 16 50 16 Z M36.5 60 a13.5 13.5 0 1 0 27 0 "
    'a13.5 13.5 0 1 0 -27 0 Z"/></svg>'
)

# JavaScript de interatividade (busca, filtro de categorias, acordeão).
JS = r"""
function toggle(btn){
  var a=btn.nextElementSibling;
  var icon=btn.querySelector('.faq-chevron');
  var isOpen=a.classList.contains('open');
  document.querySelectorAll('.faq-a.open').forEach(function(el){el.classList.remove('open')});
  document.querySelectorAll('.faq-chevron.open').forEach(function(el){el.classList.remove('open')});
  if(!isOpen){a.classList.add('open');icon.classList.add('open')}
}
function filterCat(cat,btn){
  document.querySelectorAll('.cat-pill').forEach(function(b){b.classList.remove('active')});
  btn.classList.add('active');
  document.getElementById('searchInput').value='';
  document.getElementById('no-results').style.display='none';
  document.querySelectorAll('.faq-item').forEach(function(item){
    item.style.display=(cat==='all'||item.dataset.cat===cat)?'':'none';
  });
  document.querySelectorAll('.section-label').forEach(function(lbl){
    lbl.style.display=(cat==='all'||lbl.dataset.cat===cat)?'':'none';
  });
  document.querySelectorAll('.faq-a.open').forEach(function(el){el.classList.remove('open')});
  document.querySelectorAll('.faq-chevron.open').forEach(function(el){el.classList.remove('open')});
}
function doSearch(val){
  var q=val.toLowerCase().trim();
  document.querySelectorAll('.cat-pill').forEach(function(b){b.classList.remove('active')});
  document.querySelector('.cat-pill').classList.add('active');
  var visible=0;
  document.querySelectorAll('.faq-item').forEach(function(item){
    var text=(item.dataset.text||'')+' '+(item.querySelector('.faq-q-text').textContent||'');
    var show=!q||text.toLowerCase().includes(q);
    item.style.display=show?'':'none';
    if(show)visible++;
  });
  document.querySelectorAll('.section-label').forEach(function(lbl){
    if(!q){lbl.style.display='';return;}
    var cat=lbl.dataset.cat;
    var hasVisible=false;
    document.querySelectorAll('.faq-item[data-cat="'+cat+'"]').forEach(function(it){
      if(it.style.display!=='none')hasVisible=true;
    });
    lbl.style.display=hasVisible?'':'none';
  });
  var nr=document.getElementById('no-results');
  document.getElementById('search-term').textContent=val;
  nr.style.display=(visible===0&&q)?'block':'none';
}
"""


def esc(text):
    """Escapa texto simples para uso seguro em atributos/títulos."""
    return html.escape(text or "", quote=True)


def build_faq_item(letter, question):
    """Monta um bloco <div class="faq-item"> a partir de uma pergunta."""
    q_text = esc(question["q"])
    search = esc(question.get("search", ""))
    badge_label = esc(question.get("badge", ""))
    # answer_html é HTML confiável vindo do conteúdo (negritos, listas, etc.).
    answer_html = question["answer_html"]
    return f"""      <div class="faq-item" data-cat="{letter}" data-text="{search}">
        <button class="faq-q" onclick="toggle(this)">
          <div style="display:flex;align-items:flex-start;gap:10px;flex:1">
            <div class="faq-dot"></div>
            <span class="faq-q-text">{q_text}</span>
          </div>
          <span class="faq-chevron">⌄</span>
        </button>
        <div class="faq-a">
          <span class="badge badge-{letter}">{badge_label}</span>
          <div class="faq-a-text">{answer_html}</div>
        </div>
      </div>"""


def build_body(content):
    """Monta o corpo completo da página a partir do dicionário de conteúdo."""
    categories = content["categories"]
    if len(categories) > len(CATEGORY_LETTERS):
        raise ValueError(
            f"O tema suporta no máximo {len(CATEGORY_LETTERS)} categorias; "
            f"foram informadas {len(categories)}."
        )

    # Pílulas de categoria
    pills = ['      <button class="cat-pill active" onclick="filterCat(\'all\',this)">Todas</button>']
    for letter, cat in zip(CATEGORY_LETTERS, categories):
        pills.append(
            f"      <button class=\"cat-pill\" onclick=\"filterCat('{letter}',this)\">"
            f"{esc(cat['pill'])}</button>"
        )
    pills_html = "\n".join(pills)

    # Seções + itens
    sections = []
    for letter, cat in zip(CATEGORY_LETTERS, categories):
        sections.append(
            f'      <div class="section-label" id="lbl-{letter}" data-cat="{letter}">'
            f'{esc(cat["section"])}</div>'
        )
        for question in cat["questions"]:
            sections.append(build_faq_item(letter, question))
    sections_html = "\n\n".join(sections)

    # Estatísticas
    stats_html = "\n".join(
        f'      <div class="stat"><div class="stat-n">{esc(str(s["n"]))}</div>'
        f'<div class="stat-l">{s["label"]}</div></div>'
        for s in content.get("stats", [])
    )

    # Contato
    contact = content.get("contact", {})
    contact_rows = []
    if contact.get("whatsapp"):
        contact_rows.append(
            '      <div class="contact-row">\n'
            '        <div class="contact-icon">📱</div>\n'
            "        <div>\n"
            '          <span class="contact-label">WhatsApp</span>\n'
            f'          <span class="contact-val">{esc(contact["whatsapp"])}</span>\n'
            "        </div>\n"
            "      </div>"
        )
    if contact.get("email"):
        contact_rows.append(
            '      <div class="contact-row">\n'
            '        <div class="contact-icon">✉️</div>\n'
            "        <div>\n"
            '          <span class="contact-label">E-mail</span>\n'
            f'          <span class="contact-val">{esc(contact["email"])}</span>\n'
            "        </div>\n"
            "      </div>"
        )
    contact_rows_html = "\n".join(contact_rows)
    contact_hint = contact.get("hint", "")

    logo_svg = content.get("logo_svg", DEFAULT_LOGO_SVG)

    return f"""<div class="app">

  <div class="hero">
    <div class="hero-deco"></div>
    <div class="hero-deco2"></div>
    <div class="hero-top">
      <div class="hero-logo">
        {logo_svg}
      </div>
      <div class="hero-brand">{esc(content.get('brand', ''))}</div>
    </div>
    <div class="hero-title">{content.get('title', '')}</div>
    <div class="hero-sub">{content.get('subtitle', '')}</div>
  </div>

  <div class="card">

    <div class="search-wrap">
      <div class="search-box-wrap">
        <span class="search-ico">🔍</span>
        <input class="search-inp" type="text" placeholder="{esc(content.get('search_placeholder', 'Buscar dúvida...'))}" id="searchInput" oninput="doSearch(this.value)">
      </div>
    </div>

    <div class="stats">
{stats_html}
    </div>

    <div class="cats-wrap">
{pills_html}
    </div>

    <div id="faq-list">

{sections_html}

      <div id="no-results" class="no-results" style="display:none">Nenhuma dúvida encontrada para "<span id="search-term"></span>".</div>

    </div>

    <div class="contact-card">
      <div class="contact-deco"></div>
      <div class="contact-title">{esc(contact.get('title', 'Fale com a gente'))}</div>
{contact_rows_html}
      <div class="contact-hint">{contact_hint}</div>
    </div>

  </div>

  <footer>{content.get('footer', '')}</footer>

</div>"""


def render_html(content):
    """Gera a página HTML completa."""
    title = esc(content.get("page_title", "FAQ"))
    body = build_body(content)
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8">

<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<style>
{CSS}
</style>
</head>
<body>

{body}

<script>
{JS}
</script>

</body></html>"""


def main(argv=None):
    parser = argparse.ArgumentParser(description="Gera a página de FAQ da Seazone.")
    parser.add_argument(
        "content",
        nargs="?",
        help="Arquivo JSON de conteúdo. Se omitido, usa o conteúdo padrão da skill.",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="FAQ_Seazone_Investidores.html",
        help="Caminho do arquivo HTML de saída.",
    )
    args = parser.parse_args(argv)

    if args.content:
        content_path = args.content
    else:
        # conteudo_padrao.json fica em ../assets relativo a este script
        here = os.path.dirname(os.path.abspath(__file__))
        content_path = os.path.join(here, "..", "assets", "conteudo_padrao.json")

    with open(content_path, "r", encoding="utf-8") as f:
        content = json.load(f)

    html_out = render_html(content)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(html_out)

    n_questions = sum(len(c["questions"]) for c in content["categories"])
    print(
        f"OK: página gerada em '{args.output}' "
        f"({len(content['categories'])} categorias, {n_questions} perguntas)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
