# -*- coding: utf-8 -*-
"""Apresentação do notebook: tabelas HTML, figuras do terminal, código-fonte e estilo dos gráficos.

Só o notebook usa este arquivo; os exercícios continuam só com a biblioteca padrão.
"""
import base64
import html
import inspect
import os
import textwrap

import matplotlib as mpl
import matplotlib.pyplot as plt
from IPython.display import HTML, display

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# O visual do meu perfil do GitHub e do my-links: azul-marinho, Poppins e JetBrains Mono, superfícies com
# borda fina e brilho na aresta de cima, cores de destaque discretas. O mesmo no notebook, nos gráficos,
# no README (docs/assets/) e na página do GitHub Pages.
FUNDO, SUPERFICIE, BORDA, CHIP = '#0a0f1c', '#0f1729', '#1c2740', '#26324c'
TEXTO, CORPO_COR, APAGADO, ROTULO = '#f1f4f9', '#aab6cb', '#6b7896', '#8a97b2'
AZUL_UI, AMBAR, VERDE, VIOLETA, CIANO = '#60a5fa', '#f5b14c', '#34d399', '#c084fc', '#22d3ee'
SANS = "'Poppins','Segoe UI',-apple-system,sans-serif"
MONO = "'JetBrains Mono',Consolas,Menlo,monospace"

# As quatro competências da rubrica, uma cor cada (a mesma nos cartões do README).
COMPETENCIAS = {'Big O': AZUL_UI, 'hash, pilha e fila': VERDE, 'recursão e PD': AMBAR, 'listas e árvores': VIOLETA}

# Paleta dos gráficos sobre o fundo escuro: azul, âmbar e verde se distinguem também com daltonismo.
AZUL, LARANJA, VERDE_AGUA = '#60a5fa', '#f5b14c', '#34d399'
CINZA, TINTA, TINTA_2, GRADE = '#6b7896', '#f1f4f9', '#aab6cb', '#1c2740'
FUNDO_GRAFICO = '#0c1322'


def _fontes_do_repositorio():
    """Registra a Poppins e a JetBrains Mono de docs/assets/fonts/ no matplotlib (sem elas, a DejaVu Sans)."""
    pasta = os.path.join(RAIZ, 'docs', 'assets', 'fonts')
    if not os.path.isdir(pasta):
        return False
    from matplotlib import font_manager
    for nome in os.listdir(pasta):
        if nome.endswith('.ttf'):
            font_manager.fontManager.addfont(os.path.join(pasta, nome))
    return True


def estilo():
    import logging
    logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)   # sem aviso de peso da DejaVu
    poppins = _fontes_do_repositorio()
    mpl.rcParams.update({
        'figure.dpi': 120, 'savefig.dpi': 160, 'figure.facecolor': FUNDO_GRAFICO, 'axes.facecolor': FUNDO_GRAFICO,
        'savefig.facecolor': FUNDO_GRAFICO, 'text.color': TINTA, 'axes.titlecolor': TINTA,
        # a Poppins não tem grego nem ⌊⌋: o matplotlib busca esses caracteres na DejaVu Sans
        'font.family': ['Poppins', 'DejaVu Sans'] if poppins else ['DejaVu Sans'],
        'font.size': 10, 'axes.titlesize': 12.5, 'axes.titleweight': 600, 'axes.titlelocation': 'left',
        'axes.titlepad': 12, 'axes.edgecolor': CHIP, 'axes.labelcolor': TINTA_2, 'axes.linewidth': 0.9,
        'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'axes.axisbelow': True,
        'grid.color': GRADE, 'grid.linewidth': 0.8, 'xtick.color': ROTULO, 'ytick.color': ROTULO,
        'xtick.labelcolor': TINTA_2, 'ytick.labelcolor': TINTA_2,
        'legend.frameon': False, 'legend.labelcolor': TINTA_2, 'lines.linewidth': 2, 'lines.markersize': 6.5,
    })


# Variáveis do JupyterLab (valem no Lab e na página exportada pelo nbconvert, cujo body é .jp-Notebook) e
# seletores do notebook clássico, usado pelo nbviewer. Sem o tema, os blocos escuros continuam legíveis.
TEMA_CSS = '''
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&display=swap');
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&display=swap');
.jp-Notebook, #notebook, #notebook-container {
  --jp-layout-color0: #0a0f1c; --jp-layout-color1: #0a0f1c; --jp-layout-color2: #0f1729; --jp-layout-color3: #111a2e;
  --jp-cell-editor-background: #0a101d; --jp-cell-editor-active-background: #0a101d;
  --jp-cell-editor-border-color: #1c2740; --jp-cell-editor-active-border-color: #60a5fa;
  --jp-content-font-color0: #f1f4f9; --jp-content-font-color1: #aab6cb; --jp-content-font-color2: #8a97b2;
  --jp-content-font-color3: #6b7896; --jp-ui-font-color0: #f1f4f9; --jp-ui-font-color1: #aab6cb;
  --jp-ui-font-color2: #8a97b2; --jp-content-link-color: #60a5fa;
  --jp-border-color0: #1c2740; --jp-border-color1: #1c2740; --jp-border-color2: #151e33;
  --jp-rendermime-table-row-background: #0f1729; --jp-rendermime-table-row-hover-background: #131d33;
  --jp-rendermime-error-background: #2a0f16;
  --jp-content-font-family: 'Poppins', 'Segoe UI', -apple-system, sans-serif;
  --jp-ui-font-family: 'Poppins', 'Segoe UI', -apple-system, sans-serif;
  --jp-code-font-family: 'JetBrains Mono', Consolas, Menlo, monospace;
  --jp-cell-inprompt-font-color: #6b7896; --jp-cell-outprompt-font-color: #6b7896;
  --jp-mirror-editor-keyword-color: #c084fc; --jp-mirror-editor-variable-color: #e6ebf5;
  --jp-mirror-editor-variable-2-color: #93c5fd; --jp-mirror-editor-variable-3-color: #67e8f9;
  --jp-mirror-editor-def-color: #60a5fa; --jp-mirror-editor-builtin-color: #22d3ee;
  --jp-mirror-editor-string-color: #86efac; --jp-mirror-editor-string-2-color: #86efac;
  --jp-mirror-editor-number-color: #f5b14c; --jp-mirror-editor-comment-color: #6b7896;
  --jp-mirror-editor-operator-color: #f472b6; --jp-mirror-editor-punctuation-color: #8a97b2;
  --jp-mirror-editor-property-color: #93c5fd; --jp-mirror-editor-meta-color: #f472b6;
  --jp-mirror-editor-attribute-color: #93c5fd; --jp-mirror-editor-header-color: #60a5fa;
  --jp-mirror-editor-quote-color: #86efac; --jp-mirror-editor-link-color: #60a5fa;
  --jp-mirror-editor-error-color: #f87171; --jp-mirror-editor-tag-color: #f472b6;
  background: #0a0f1c; color: #aab6cb; -webkit-font-smoothing: antialiased;
}
#notebook-container { box-shadow: none; }
div.input_area, .jp-InputArea-editor { background: #0a101d; border: 1px solid #1c2740; border-radius: 12px;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, .04); }
.jp-RenderedHTMLCommon, .rendered_html { font-family: 'Poppins', 'Segoe UI', -apple-system, sans-serif;
  font-weight: 400; color: #aab6cb; line-height: 1.72; font-size: 14.5px; }
.jp-RenderedHTMLCommon :is(h1, h2, h3, h4), .rendered_html :is(h1, h2, h3, h4) {
  font-family: 'Poppins', 'Segoe UI', sans-serif; color: #f1f4f9; font-weight: 600; letter-spacing: -.01em; }
.jp-RenderedHTMLCommon h2, .rendered_html h2 { font-size: 1.85em; margin: .35em 0 .45em; border: 0; }
.jp-RenderedHTMLCommon h4, .rendered_html h4 { display: flex; align-items: center; gap: 12px; margin: 1.9em 0 .7em;
  font-size: 11px; letter-spacing: .24em; text-transform: uppercase; color: #8a97b2; }
.jp-RenderedHTMLCommon h4::before, .rendered_html h4::before { content: ""; width: 3px; height: 12px;
  border-radius: 2px; background: #60a5fa; flex: none; }
.jp-RenderedHTMLCommon h4::after, .rendered_html h4::after { content: ""; flex: 1; height: 1px;
  background: linear-gradient(90deg, rgba(96, 165, 250, .38), rgba(96, 165, 250, .12) 55%, transparent); }
.jp-RenderedHTMLCommon h4 .jp-InternalAnchorLink { display: none; }
.jp-RenderedHTMLCommon :is(b, strong), .rendered_html :is(b, strong) { color: #f1f4f9; font-weight: 500; }
.jp-RenderedHTMLCommon a, .rendered_html a { color: #60a5fa; text-decoration: none;
  border-bottom: 1px solid rgba(96, 165, 250, .25); }
.jp-RenderedHTMLCommon a:hover, .rendered_html a:hover { border-bottom-color: #60a5fa; }
.jp-RenderedHTMLCommon :not(pre) > code, .rendered_html :not(pre) > code {
  font-family: 'JetBrains Mono', Consolas, monospace; color: #f5c987; background: rgba(245, 177, 76, .07);
  border: 1px solid rgba(245, 177, 76, .16); border-radius: 6px; padding: .06em .4em; font-size: .84em; }
.jp-RenderedHTMLCommon pre, .rendered_html pre { background: #070b14; color: #e6ebf5; border: 1px solid #26324c;
  border-radius: 12px; padding: 14px 16px; white-space: pre; overflow-x: auto; font-size: 12.5px;
  box-shadow: 0 18px 30px -18px rgba(0, 0, 0, .9); }
.jp-RenderedHTMLCommon blockquote, .rendered_html blockquote { margin: .9em 0 1.1em; padding: .8em 1.15em;
  color: #c3cde0; border: 1px solid rgba(96, 165, 250, .22); border-radius: 14px;
  background: linear-gradient(90deg, rgba(96, 165, 250, .09), transparent 70%), #0f1729; }
.jp-RenderedHTMLCommon hr, .rendered_html hr { border: 0; height: 1px; margin: 2.4em 0;
  background: linear-gradient(90deg, transparent, #26324c 20%, #26324c 80%, transparent); }
.jp-RenderedHTMLCommon table, .rendered_html table { color: #aab6cb; border-collapse: separate !important;
  border-spacing: 0; border: 1px solid #1c2740; border-radius: 12px; overflow: hidden; font-size: 13px; }
.jp-RenderedHTMLCommon th, .rendered_html th { background: #111a2e !important; color: #8a97b2 !important;
  font-weight: 600; font-size: 11px; letter-spacing: .12em; text-transform: uppercase;
  border-bottom: 1px solid #26324c !important; }
.jp-RenderedHTMLCommon td, .rendered_html td { border-bottom: 1px solid #1c2740 !important; }
.jp-RenderedHTMLCommon tr:last-child td, .rendered_html tr:last-child td { border-bottom: 0 !important; }
.jp-RenderedHTMLCommon tbody tr:hover td, .rendered_html tbody tr:hover td { background: #131d33 !important; }
.jp-OutputArea-output pre, div.output_text pre { color: #c3cde0; }
.dr1-kicker { display: flex; align-items: center; gap: 14px; margin: 26px 0 2px; font-size: 12px;
  font-weight: 600; letter-spacing: .26em; text-transform: uppercase; color: #8a97b2; }
.dr1-kicker .n { font-family: 'JetBrains Mono', Consolas, monospace; letter-spacing: 0; font-weight: 400;
  padding-right: 13px; border-right: 1px solid #26324c; }
.dr1-kicker::after { content: ""; flex: 1; height: 1px; background: linear-gradient(90deg, #1c2740, transparent); }
.dr1-fundamento, .dr1-analise { position: relative; border: 1px solid #1c2740; border-radius: 14px;
  padding: 6px 22px; margin: 10px 0 18px; box-shadow: inset 0 1px 0 rgba(255, 255, 255, .06),
  0 20px 30px -18px rgba(0, 0, 0, .85); }
.dr1-fundamento { background: linear-gradient(135deg, rgba(255, 255, 255, .045), rgba(255, 255, 255, 0) 50%),
  linear-gradient(#0f1729, #0a101d); }
.dr1-analise { border-color: rgba(52, 211, 153, .24); background:
  linear-gradient(90deg, rgba(52, 211, 153, .09), transparent 65%), linear-gradient(#0f1729, #0a101d); }
::selection { color: #0a0f1c; background: #f5b14c; }
:is(.jp-Notebook, #notebook) :is(pre, code) { font-variant-ligatures: none; }
:is(.jp-RenderedHTMLCommon, .rendered_html) pre code { white-space: inherit; background: none; border: 0;
  padding: 0; color: inherit; }
'''


def tema():
    """Aplica o tema escuro ao notebook aberto (JupyterLab ou nbviewer); a saída é só a folha de estilo."""
    display(HTML(f'<style>{TEMA_CSS}</style>'))


def milhar(n):
    return f'{n:,.0f}'.replace(',', '.')


# ------------------------------------------------------------------ blocos visuais
def tabela_html(cabecalho, linhas, legenda=None, alinhar=None):
    """Tabela com cantos arredondados, cabeçalho em caixa alta espaçada e linhas finas."""
    alinhar = alinhar or 'l' + 'r' * (len(cabecalho) - 1)
    al = {'l': 'left', 'r': 'right', 'c': 'center'}
    th = ''.join(f'<th style="text-align:{al[a]};padding:10px 14px;background:#111a2e;color:{ROTULO};'
                 f'font-family:{SANS};font-weight:600;font-size:11px;letter-spacing:.12em;text-transform:uppercase;'
                 f'border-bottom:1px solid {CHIP}">{c}</th>' for c, a in zip(cabecalho, alinhar))
    corpo = ''
    for i, linha in enumerate(linhas):
        borda = '' if i == len(linhas) - 1 else f'border-bottom:1px solid {BORDA};'
        corpo += '<tr>' + ''.join(
            f'<td style="text-align:{al[a]};padding:8px 14px;{borda}color:{CORPO_COR};background:{SUPERFICIE}">{c}</td>'
            for c, a in zip(linha, alinhar)) + '</tr>'
    cap = (f'<caption style="caption-side:bottom;text-align:left;color:{APAGADO};font-size:12px;'
           f'padding-top:8px;font-family:{SANS}">{legenda}</caption>') if legenda else ''
    return (f'<table style="border-collapse:separate;border-spacing:0;margin:6px 0 16px 0;font-size:13px;'
            f'font-family:{SANS};border:1px solid {BORDA};border-radius:12px;overflow:hidden">'
            f'{cap}<thead><tr>{th}</tr></thead><tbody>{corpo}</tbody></table>')


def tabela(cabecalho, linhas, legenda=None, alinhar=None):
    """Tabela HTML compacta, alinhada à esquerda. alinhar: 'l', 'r' ou 'c' por coluna."""
    display(HTML(tabela_html(cabecalho, linhas, legenda, alinhar)))


def cartoes(*itens, cor=AZUL_UI):
    """Faixa de indicadores: cada item é (valor, rótulo). Abre cada exercício com os números principais."""
    display(HTML(cartoes_html(*itens, cor=cor)))


def cartoes_html(*itens, cor=AZUL_UI):
    """Cartões no padrão dos botões do my-links: face com brilho no alto, espessura embaixo e a cor só de
    leve, na borda, na espessura e no valor. O gerador do notebook grava este HTML numa célula de texto."""
    blocos = ''.join(
        f'<div style="flex:1 1 180px;padding:13px 16px 12px;border-radius:14px;'
        f'border:1px solid color-mix(in srgb,{cor} 18%,#222d45);'
        f'background:linear-gradient(135deg,rgba(255,255,255,.07),rgba(255,255,255,.015) 45%,rgba(255,255,255,0) 60%),'
        f'linear-gradient(rgba(23,33,58,.75),rgba(12,19,34,.85));'
        f'box-shadow:inset 0 1px 0 rgba(255,255,255,.12),0 5px 0 color-mix(in srgb,{cor} 10%,#060a12),'
        f'0 6px 0 rgba(0,0,0,.45),0 18px 26px -12px rgba(0,0,0,.85)">'
        f'<div style="font-family:{SANS};font-size:{19 if len(valor) <= 14 else 16}px;font-weight:600;'
        f'color:{TEXTO};line-height:1.3;letter-spacing:-.01em">{valor}</div>'
        f'<div style="display:flex;align-items:center;gap:7px;margin-top:5px;font-family:{MONO};font-size:11.5px;'
        f'color:{APAGADO}"><span style="width:6px;height:6px;border-radius:50%;flex:none;background:{cor};'
        f'box-shadow:0 0 8px {cor}"></span>{rotulo}</div></div>'
        for valor, rotulo in itens)
    return (f'<div style="display:flex;flex-wrap:wrap;gap:14px;margin:10px 0 22px 0;'
            f'font-family:{SANS}">{blocos}</div>')


def janela(titulo, conteudo, rodape=''):
    """Moldura de janela de terminal (três botões e o título em mono), a mesma do perfil."""
    botoes = ''.join(f'<span style="width:9px;height:9px;border-radius:50%;background:{c};opacity:.75"></span>'
                     for c in ('#ff5f57', '#febc2e', '#28c840'))
    return (f'<div style="margin:8px 0 18px 0;border:1px solid {CHIP};border-radius:12px;overflow:hidden;'
            f'background:#070b14;box-shadow:0 22px 34px -20px rgba(0,0,0,.95)">'
            f'<div style="display:flex;align-items:center;gap:7px;padding:9px 14px;background:rgba(255,255,255,.035);'
            f'border-bottom:1px solid {BORDA}">{botoes}<span style="flex:1;text-align:center;margin-right:40px;'
            f'font-family:{MONO};font-size:11.5px;color:{APAGADO}">{titulo}</span></div>{conteudo}{rodape}</div>')


def figura(caminho, legenda, largura=900):
    """Embute a tela do terminal no notebook (fica no .ipynb), numa moldura de janela, com a legenda abaixo."""
    with open(os.path.join(RAIZ, caminho), 'rb') as f:
        dados = base64.b64encode(f.read()).decode()
    numero, _, texto = legenda.partition('. ')
    rodape = (f'<div style="padding:9px 14px 10px;border-top:1px solid {BORDA};font-family:{SANS};font-size:12.5px;'
              f'color:{CORPO_COR}"><span style="font-family:{MONO};color:{AZUL_UI};margin-right:8px">{numero}</span>'
              f'{texto}</div>')
    img = f'<img src="data:image/png;base64,{dados}" style="display:block;width:100%"/>'
    display(HTML(f'<div style="max-width:{largura}px">'
                 f'{janela("andre@bkr: ~/DR1_AT/src", img, rodape)}</div>'))


def tela(numero, parte, legenda):
    """Figura N.P: a tela evidencias/telas/NN-P-*.png, do Exercício N, Tarefa P (a 13 são os testes)."""
    prefixo = f'{numero:02d}-{parte}-'
    caminho = next(f for f in sorted(os.listdir(os.path.join(RAIZ, 'evidencias', 'telas'))) if f.startswith(prefixo))
    figura(f'evidencias/telas/{caminho}', f'Figura {numero}.{parte}. {legenda}')


def codigo(*objetos):
    """Código-fonte das funções e classes, lido do próprio arquivo em src/, numa janela com o intervalo de linhas."""
    for obj in objetos:
        linhas, inicio = inspect.getsourcelines(obj)
        arquivo = os.path.relpath(inspect.getsourcefile(obj), os.path.join(RAIZ, 'src')).replace(os.sep, '/')
        pre = (f'<pre style="margin:0;background:transparent;color:#e6ebf5;padding:14px 16px;font-size:12.5px;'
               f'line-height:1.6;overflow-x:auto;white-space:pre;font-variant-ligatures:none;font-family:{MONO}">'
               f'{realce(textwrap.dedent("".join(linhas)).rstrip())}</pre>')
        display(HTML(janela(f'src/{arquivo} · linhas {inicio}–{inicio + len(linhas) - 1}', pre)))


def realce(fonte):
    """Realce de sintaxe com estilos inline (o pygments já vem com o IPython); sem ele, texto puro."""
    try:
        from pygments import highlight
        from pygments.formatters import HtmlFormatter
        from pygments.lexers import PythonLexer
    except ImportError:
        return html.escape(fonte)
    formatador = HtmlFormatter(style='github-dark', noclasses=True, nowrap=True)
    return highlight(fonte, PythonLexer(), formatador)


def mostrar(nome):
    """Ajusta, grava o gráfico em evidencias/graficos/<nome>.png (usado no README) e exibe."""
    pasta = os.path.join(RAIZ, 'evidencias', 'graficos')
    os.makedirs(pasta, exist_ok=True)
    plt.tight_layout()
    plt.savefig(os.path.join(pasta, nome + '.png'), bbox_inches='tight', pad_inches=0.25)
    plt.show()


def legenda_grafico(texto):
    display(HTML(f'<div style="color:{APAGADO};font-size:12.5px;margin:-4px 0 18px 0;'
                 f'font-family:{SANS}">{texto}</div>'))
