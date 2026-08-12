#!/usr/bin/env python3
"""
Gera 'previa.html', uma versão de página única do guia, a partir dos
mesmos arquivos de conteúdo usados pelo site.

Uso:  python3 build_previa.py

Serve para ler e imprimir o guia antes de publicar no GitHub Pages.
Não substitui o site: os links internos viram âncoras da própria página.
"""
import pathlib, re, html
import yaml
import markdown as md

RAIZ = pathlib.Path(__file__).parent
CFG = yaml.safe_load((RAIZ / "_config.yml").read_text(encoding="utf-8"))
NAV = yaml.safe_load((RAIZ / "_data/nav.yml").read_text(encoding="utf-8"))
DOCS = yaml.safe_load((RAIZ / "_data/documentos.yml").read_text(encoding="utf-8"))
ETAPAS = yaml.safe_load((RAIZ / "_data/etapas.yml").read_text(encoding="utf-8"))


def caminho_de(url):
    if url == "/":
        return RAIZ / "index.md"
    return RAIZ / (url.strip("/") + ".md")


def paginas():
    out = []
    for g in NAV:
        if g.get("itens"):
            for i in g["itens"]:
                out.append((g["titulo"], i["titulo"], i["url"]))
        else:
            out.append((None, g["titulo"], g["url"]))
    return out


def ancora(url):
    return "p-" + re.sub(r"[^a-z0-9]+", "-", url.strip("/").lower()).strip("-") or "p-inicio"


def frontmatter(txt):
    if txt.startswith("---"):
        _, fm, corpo = txt.split("---", 2)
        return yaml.safe_load(fm) or {}, corpo
    return {}, txt


def render_checklist(bloco=None):
    p = []
    for b in DOCS["blocos"]:
        if bloco and b["id"] != bloco:
            continue
        p.append(f'<section class="bloco"><div class="bloco-cab">'
                 f'<span class="bloco-id">{b["id"]}</span><div><h3>{html.escape(b["titulo"])}</h3>'
                 f'<p class="bloco-quem">{html.escape(b["quem"])}</p></div>'
                 f'<span class="bloco-cont">{len(b["itens"])} itens</span></div>')
        if b.get("resumo"):
            p.append(f'<p class="bloco-resumo">{html.escape(b["resumo"].strip())}</p>')
        p.append('<ol class="docs">')
        for it in b["itens"]:
            cls = "doc doc-critico" if it.get("critico") else "doc"
            selo = ' <span class="selo">reprova o processo</span>' if it.get("critico") else ""
            modelo = it.get("sei_modelo") or ""
            mtxt = f"<b>{html.escape(modelo)}</b>" if modelo else "<i>a definir</i>"
            p.append(f'<li class="{cls}"><label class="doc-cab"><input type="checkbox" class="ck">'
                     f'<span class="doc-nome">{html.escape(it["nome"])}{selo}</span></label>'
                     f'<div class="doc-meta">')
            if it.get("base"):
                p.append(f'<span class="meta base">{html.escape(it["base"])}</span>')
            if it.get("quem"):
                p.append(f'<span class="meta">{html.escape(it["quem"])}</span>')
            p.append(f'<span class="meta modelo">Modelo SEI: {mtxt}</span></div>')
            if it.get("obs"):
                p.append(f'<p class="doc-obs">{html.escape(it["obs"].strip())}</p>')
            p.append("</li>")
        p.append("</ol></section>")
    return "\n".join(p)


def render_ficha(n):
    for e in ETAPAS:
        if e["numero"] == n:
            return ('<dl class="ficha">'
                    f'<div><dt>Responsável</dt><dd>{html.escape(e["responsavel"])}</dd></div>'
                    f'<div><dt>Produto desta etapa</dt><dd>{html.escape(e["produto"])}</dd></div>'
                    f'<div><dt>Prazo sugerido</dt><dd>{html.escape(e["prazo"])}</dd></div></dl>')
    return ""


def render_trilha(atual):
    li = []
    for e in ETAPAS:
        c = "agora" if e["numero"] == atual else ("feita" if e["numero"] < atual else "")
        li.append(f'<li class="{c}"><a href="#{ancora(e["url"])}">'
                  f'<span class="bola">{e["numero"]}</span>'
                  f'<span class="rot">{html.escape(e["titulo"])}</span></a></li>')
    return '<ol class="trilha-etapas">' + "".join(li) + "</ol>"


def resolver_liquid(txt):
    """Resolve as tags Liquid usadas no guia, para a prévia offline."""
    txt = re.sub(r"{%\s*include etapas\.html atual=(\d+)\s*%}",
                 lambda m: render_trilha(int(m.group(1))), txt)
    txt = re.sub(r"{%\s*include ficha\.html n=(\d+)\s*%}",
                 lambda m: render_ficha(int(m.group(1))), txt)
    txt = re.sub(r'{%\s*include checklist\.html bloco="(\w+)"\s*%}',
                 lambda m: render_checklist(m.group(1)), txt)
    txt = re.sub(r"{%\s*include checklist\.html\s*%}", lambda m: render_checklist(), txt)

    # tabelas geradas por laço sobre as etapas
    def tabela_etapas(m):
        linhas = []
        for e in ETAPAS:
            linhas.append(f'| [{e["numero"]}. {e["titulo"]}](#{ancora(e["url"])}) | '
                          f'{e["resumo"].strip()} | {e["responsavel"]} | {e["prazo"]} |')
        return "\n".join(linhas)
    txt = re.sub(r"{% for e in site\.data\.etapas %}\|.*?{% endfor %}", tabela_etapas, txt, flags=re.S)

    def tabela_modelos(m):
        linhas = []
        for b in DOCS["blocos"]:
            for it in b["itens"]:
                mod = f'**{it["sei_modelo"]}**' if it.get("sei_modelo") else "_a definir_"
                linhas.append(f'| {b["id"]} | {it["nome"]} | {mod} | {it.get("base","")} |')
        return "\n".join(linhas)
    txt = re.sub(r"{% for b in site\.data\.documentos\.blocos %}{% for it in b\.itens %}\|.*?{% endfor %}{% endfor %}",
                 tabela_modelos, txt, flags=re.S)

    def tabela_blocos(m):
        linhas = []
        for b in DOCS["blocos"]:
            crit = sum(1 for i in b["itens"] if i.get("critico"))
            linhas.append(f'| **{b["id"]}** {b["titulo"]} | {b["quem"]} | {len(b["itens"])} | {crit} |')
        return "\n".join(linhas)
    txt = re.sub(r"{% for b in site\.data\.documentos\.blocos %}{% assign crit.*?{% endfor %}",
                 tabela_blocos, txt, flags=re.S)

    def secoes_etapas(m):
        p = []
        for e in ETAPAS:
            p.append(f'\n### Etapa {e["numero"]} · [{e["titulo"]}](#{ancora(e["url"])})\n\n'
                     f'{e["resumo"].strip()}\n\n' + render_ficha(e["numero"]) + "\n")
        return "\n".join(p)
    txt = re.sub(r"{% for e in site\.data\.etapas %}\s*\n### Etapa.*?{% endfor %}",
                 secoes_etapas, txt, flags=re.S)

    def secoes_blocos(m):
        p = []
        for b in DOCS["blocos"]:
            p.append(f'\n### Bloco {b["id"]} · {b["titulo"]}\n\n'
                     f'**Quem responde:** {b["quem"]}\n\n{b["resumo"].strip()}\n\n'
                     f'São {len(b["itens"])} documentos.\n')
        return "\n".join(p)
    txt = re.sub(r"{% for b in site\.data\.documentos\.blocos %}\s*\n### Bloco.*?{% endfor %}",
                 secoes_blocos, txt, flags=re.S)

    # variáveis simples
    subs = {
        r"{{\s*site\.email_setor\s*}}": CFG["email_setor"],
        r"{{\s*site\.sistemas\.suap\s*}}": CFG["sistemas"]["suap"],
        r"{{\s*site\.sistemas\.sei_externo\s*}}": CFG["sistemas"]["sei_externo"],
        r"{{\s*site\.sistemas\.sei\s*}}": CFG["sistemas"]["sei"],
        r"{{\s*site\.sistemas\.email_sei\s*}}": CFG["sistemas"]["email_sei"],
        r"{{\s*site\.sistemas\.portal_drei\s*}}": CFG["sistemas"]["portal_drei"],
        r"{{\s*site\.versao\s*}}": str(CFG["versao"]),
    }
    for pat, val in subs.items():
        txt = re.sub(pat, val, txt)

    # links internos {{ '/x/' | relative_url }} viram âncoras
    txt = re.sub(r"{{\s*'([^']+)'\s*\|\s*relative_url\s*}}",
                 lambda m: "#" + ancora(m.group(1)), txt)
    txt = txt.replace("{% raw %}", "").replace("{% endraw %}", "")
    txt = re.sub(r"{%.*?%}", "", txt, flags=re.S)
    return txt


conv = md.Markdown(extensions=["tables", "md_in_html", "attr_list"])
corpo, sumario, secao_atual = [], [], None

for secao, titulo, url in paginas():
    arq = caminho_de(url)
    if not arq.exists():
        print("AVISO: arquivo não encontrado para", url)
        continue
    fm, txt = frontmatter(arq.read_text(encoding="utf-8"))
    txt = resolver_liquid(txt)
    if secao != secao_atual and secao:
        sumario.append(f'<li class="s">{html.escape(secao)}</li>')
        secao_atual = secao
    sumario.append(f'<li><a href="#{ancora(url)}">{html.escape(titulo)}</a></li>')
    conv.reset()
    html_corpo = conv.convert(txt)
    h1 = "" if url == "/" else f"<h1>{html.escape(fm.get('title', titulo))}</h1>"
    res = f'<p class="chamada">{html.escape(fm["resumo"])}</p>' if fm.get("resumo") else ""
    corpo.append(f'<section class="pagina" id="{ancora(url)}">{h1}{res}{html_corpo}</section>')

css = (RAIZ / "assets/css/estilo.css").read_text(encoding="utf-8")
js = (RAIZ / "assets/js/guia.js").read_text(encoding="utf-8")

saida = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(CFG['title'])} — prévia</title>
<style>{css}
.pagina{{border-top:1px solid var(--linha);padding-top:30px;margin-top:34px}}
.pagina:first-child{{border-top:0;margin-top:0;padding-top:0}}
.nav li.s{{font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:var(--tinta-3);
  padding:14px 16px 4px;font-weight:700}}
.selo-previa{{background:var(--amarelo-cl);border:1px solid var(--amarelo);color:#513500;
  padding:10px 15px;border-radius:4px;font-size:13.5px;margin-bottom:22px}}
</style></head><body>
<a class="pular" href="#conteudo">Ir para o conteúdo</a>
<header class="topo"><div class="topo-int">
<button class="menu-btn" id="menu-btn" aria-label="Abrir o menu" aria-expanded="false"><span></span><span></span><span></span></button>
<div class="topo-txt"><span class="orgao">{html.escape(CFG['orgao'])} · {html.escape(CFG['unidade'])}</span>
<a class="titulo" href="#">{html.escape(CFG['title'])}</a></div>
<div class="topo-acao"><span class="versao">prévia v{CFG['versao']}</span></div>
</div></header>
<div class="corpo">
<aside class="lateral" id="lateral"><nav aria-label="Sumário"><ul class="nav">{''.join(sumario)}</ul></nav></aside>
<main class="conteudo" id="conteudo">
<div class="selo-previa"><strong>Versão de leitura e impressão.</strong>
Reúne todas as páginas do guia em um documento único, gerado a partir dos mesmos arquivos de
conteúdo do site. Os links internos apontam para âncoras desta própria página.</div>
{''.join(corpo)}
</main></div>
<footer class="rodape"><div class="rodape-int">
<div><strong>{html.escape(CFG['setor'])} ({html.escape(CFG['sigla_setor'])})</strong><br>
{html.escape(CFG['unidade'])} · {html.escape(CFG['orgao'])}<br>{CFG['email_setor']}</div>
<div><strong>Versão</strong><br>{CFG['versao']} · revisão {CFG['ultima_revisao']}</div>
</div><div class="rodape-nota">Em caso de divergência entre este guia e a norma citada,
prevalece a norma. Este material não substitui a manifestação da Procuradoria Federal junto
ao IFTO.</div></footer>
<script>{js}</script></body></html>"""

(RAIZ / "previa.html").write_text(saida, encoding="utf-8")
print("gerado: previa.html")
print("páginas incluídas:", len(corpo))
