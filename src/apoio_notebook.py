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

# Tema escuro com neon ciano: o mesmo no notebook, nos gráficos e na página do GitHub Pages.
FUNDO, PAINEL, BORDA = '#03070c', '#07111b', '#16405f'
NEON, NEON_2, TEXTO, TEXTO_2, AMBAR = '#2ec8ff', '#8fe3ff', '#d4e8f5', '#93b6cc', '#ffc46b'
TITULO = "'Chakra Petch','Segoe UI',sans-serif"
CORPO = "'IBM Plex Sans','Segoe UI',Roboto,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code',Consolas,Menlo,monospace"

# Paleta categórica dos gráficos sobre o fundo escuro: azul, laranja e verde se distinguem também com daltonismo.
AZUL, LARANJA, VERDE_AGUA = '#38b6ff', '#ff8f52', '#35d9a4'
CINZA, TINTA, TINTA_2, GRADE = '#7d93a8', '#e8f6ff', '#a9c9de', '#163049'


def estilo():
    mpl.rcParams.update({
        'figure.dpi': 120, 'savefig.dpi': 160, 'figure.facecolor': '#060d16', 'axes.facecolor': '#060d16',
        'savefig.facecolor': '#060d16', 'text.color': TINTA, 'axes.titlecolor': TINTA,
        'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.titlesize': 12, 'axes.titleweight': 'bold',
        'axes.titlelocation': 'left', 'axes.edgecolor': GRADE, 'axes.labelcolor': TINTA_2,
        'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'axes.axisbelow': True,
        'grid.color': GRADE, 'grid.linewidth': 0.8, 'xtick.color': TINTA_2, 'ytick.color': TINTA_2,
        'legend.frameon': False, 'legend.labelcolor': TINTA_2, 'lines.linewidth': 2, 'lines.markersize': 7,
    })


# Variáveis do JupyterLab (valem no Lab e na página exportada pelo nbconvert, cujo body é .jp-Notebook) e
# seletores do notebook clássico, usado pelo nbviewer. Sem o tema, os blocos escuros continuam legíveis.
TEMA_CSS = '''
@import url('https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap');
.jp-Notebook, #notebook, #notebook-container {
  --jp-layout-color0: #03070c; --jp-layout-color1: #03070c; --jp-layout-color2: #07111b; --jp-layout-color3: #0b1826;
  --jp-cell-editor-background: #050b12; --jp-cell-editor-active-background: #050b12;
  --jp-cell-editor-border-color: #16405f; --jp-cell-editor-active-border-color: #2ec8ff;
  --jp-content-font-color0: #eef8ff; --jp-content-font-color1: #d4e8f5; --jp-content-font-color2: #93b6cc;
  --jp-content-font-color3: #5f8199; --jp-ui-font-color0: #eef8ff; --jp-ui-font-color1: #d4e8f5;
  --jp-ui-font-color2: #93b6cc; --jp-content-link-color: #5fd4ff;
  --jp-border-color0: #16405f; --jp-border-color1: #16405f; --jp-border-color2: #0f2a40;
  --jp-rendermime-table-row-background: #07111b; --jp-rendermime-table-row-hover-background: #0d2234;
  --jp-rendermime-error-background: #2a0b12;
  --jp-content-font-family: 'IBM Plex Sans', 'Segoe UI', Roboto, sans-serif;
  --jp-code-font-family: 'JetBrains Mono', 'Cascadia Code', Consolas, monospace;
  --jp-cell-inprompt-font-color: #2ec8ff; --jp-cell-outprompt-font-color: #ffc46b;
  --jp-mirror-editor-keyword-color: #ff7ab8; --jp-mirror-editor-variable-color: #d4e8f5;
  --jp-mirror-editor-variable-2-color: #c3a6ff; --jp-mirror-editor-variable-3-color: #7ee6d4;
  --jp-mirror-editor-def-color: #5fd4ff; --jp-mirror-editor-builtin-color: #7ee6d4;
  --jp-mirror-editor-string-color: #a8e27c; --jp-mirror-editor-string-2-color: #a8e27c;
  --jp-mirror-editor-number-color: #ffb86b; --jp-mirror-editor-comment-color: #5d7f96;
  --jp-mirror-editor-operator-color: #ff7ab8; --jp-mirror-editor-punctuation-color: #93b6cc;
  --jp-mirror-editor-property-color: #9bd5ff; --jp-mirror-editor-meta-color: #ff7ab8;
  --jp-mirror-editor-attribute-color: #9bd5ff; --jp-mirror-editor-header-color: #2ec8ff;
  --jp-mirror-editor-quote-color: #a8e27c; --jp-mirror-editor-link-color: #5fd4ff;
  --jp-mirror-editor-error-color: #ff6b6b; --jp-mirror-editor-tag-color: #ff7ab8;
  background: #03070c; color: #d4e8f5;
}
#notebook-container { box-shadow: none; }
div.input_area, .jp-InputArea-editor { background: #050b12; border: 1px solid #16405f; border-radius: 8px; }
.jp-RenderedHTMLCommon, .rendered_html { font-family: 'IBM Plex Sans', 'Segoe UI', Roboto, sans-serif;
  color: #d4e8f5; line-height: 1.68; }
.jp-RenderedHTMLCommon :is(h1, h2, h3, h4), .rendered_html :is(h1, h2, h3, h4) {
  font-family: 'Chakra Petch', 'Segoe UI', sans-serif; color: #2ec8ff; letter-spacing: .4px;
  text-shadow: 0 0 10px rgba(46, 200, 255, .40); }
.jp-RenderedHTMLCommon h2, .rendered_html h2 { font-size: 1.75em; padding-bottom: .35em; margin-top: 1.1em;
  border-bottom: 1px solid #16405f; }
.jp-RenderedHTMLCommon h4, .rendered_html h4 { color: #8fe3ff; text-shadow: none; }
.jp-RenderedHTMLCommon :is(b, strong), .rendered_html :is(b, strong) { color: #eef8ff; }
.jp-RenderedHTMLCommon a, .rendered_html a { color: #5fd4ff; text-decoration: none; }
.jp-RenderedHTMLCommon a:hover, .rendered_html a:hover { text-shadow: 0 0 6px #2ec8ff; }
.jp-RenderedHTMLCommon :not(pre) > code, .rendered_html :not(pre) > code { font-family: 'JetBrains Mono', Consolas, monospace;
  color: #ffc46b; background: rgba(255, 196, 107, .08); border: 1px solid rgba(255, 196, 107, .18);
  border-radius: 4px; padding: .05em .35em; font-size: .88em; }
.jp-RenderedHTMLCommon pre, .rendered_html pre { background: #050b12; color: #d4e8f5; border: 1px solid #16405f;
  border-left: 3px solid #2ec8ff; border-radius: 8px; padding: 12px 14px; white-space: pre; overflow-x: auto; }
.jp-RenderedHTMLCommon blockquote, .rendered_html blockquote { background: rgba(46, 200, 255, .06);
  border-left: 3px solid #2ec8ff; color: #bfe0f2; padding: .55em 1.1em; margin: .9em 0; border-radius: 0 8px 8px 0; }
.jp-RenderedHTMLCommon hr, .rendered_html hr { border: 0; height: 1px; margin: 2em 0;
  background: linear-gradient(90deg, transparent, #2ec8ff, transparent); }
.jp-RenderedHTMLCommon table, .rendered_html table { color: #d4e8f5; }
.jp-OutputArea-output pre, div.output_text pre { color: #cfe6f5; }
.dr1-kicker { font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11.5px; letter-spacing: 3px;
  color: #2ec8ff; text-transform: uppercase; margin: 6px 0 -6px 0; opacity: .9; }
.dr1-fundamento, .dr1-analise { border: 1px solid #16405f; border-radius: 10px; padding: 4px 20px; margin: 10px 0 16px 0; }
.dr1-fundamento { background: rgba(46, 200, 255, .045); }
.dr1-analise { background: linear-gradient(135deg, rgba(53, 217, 164, .07), rgba(7, 17, 27, .6) 45%);
  border-left: 3px solid #35d9a4; }
::selection { background: rgba(46, 200, 255, .30); }
:is(.jp-Notebook, #notebook) :is(pre, code) { font-variant-ligatures: none; }
:is(.jp-RenderedHTMLCommon, .rendered_html) pre code { white-space: inherit; }
'''


def tema():
    """Aplica o tema escuro ao notebook aberto (JupyterLab ou nbviewer); a saída é só a folha de estilo."""
    display(HTML(f'<style>{TEMA_CSS}</style>'))


def milhar(n):
    return f'{n:,.0f}'.replace(',', '.')


# ------------------------------------------------------------------ blocos visuais
ESTILO_TAB = (f'border-collapse:collapse;margin:6px 0 14px 0;font-size:13px;font-family:{CORPO};'
              f'background:{PAINEL};border:1px solid {BORDA}')


def tabela(cabecalho, linhas, legenda=None, alinhar=None):
    """Tabela HTML compacta, alinhada à esquerda. alinhar: 'l', 'r' ou 'c' por coluna."""
    alinhar = alinhar or 'l' + 'r' * (len(cabecalho) - 1)
    al = {'l': 'left', 'r': 'right', 'c': 'center'}
    th = ''.join(f'<th style="text-align:{al[a]};padding:8px 12px;background:#0b2a40;color:{NEON};'
                 f'font-family:{TITULO};font-weight:600;letter-spacing:.4px;border-bottom:1px solid {NEON}">{c}</th>'
                 for c, a in zip(cabecalho, alinhar))
    corpo = ''
    for i, linha in enumerate(linhas):
        fundo = '#091624' if i % 2 else PAINEL
        corpo += '<tr>' + ''.join(
            f'<td style="text-align:{al[a]};padding:6px 12px;border-bottom:1px solid #102c44;color:{TEXTO};'
            f'background:{fundo}">{c}</td>' for c, a in zip(linha, alinhar)) + '</tr>'
    cap = (f'<caption style="caption-side:bottom;text-align:left;color:{TEXTO_2};font-size:12px;'
           f'padding-top:6px">{legenda}</caption>') if legenda else ''
    display(HTML(f'<table style="{ESTILO_TAB}">{cap}<thead><tr>{th}</tr></thead><tbody>{corpo}</tbody></table>'))


def cartoes(*itens):
    """Faixa de indicadores: cada item é (valor, rótulo). Abre cada exercício com os números principais."""
    display(HTML(cartoes_html(*itens)))


def cartoes_html(*itens):
    """HTML da faixa de indicadores; o gerador do notebook o grava direto numa célula de texto."""
    blocos = ''.join(
        f'<div style="flex:1 1 170px;padding:11px 15px;border-radius:10px;border:1px solid {BORDA};'
        f'border-left:3px solid {NEON};background:linear-gradient(135deg,#0b2234,{PAINEL} 70%)">'
        f'<div style="font-family:{TITULO};font-size:{20 if len(valor) <= 14 else 17}px;font-weight:700;'
        f'color:{NEON};line-height:1.25;text-shadow:0 0 8px rgba(46,200,255,.45)">{valor}</div>'
        f'<div style="font-size:12px;color:{TEXTO_2};margin-top:3px">{rotulo}</div></div>'
        for valor, rotulo in itens)
    return (f'<div style="display:flex;flex-wrap:wrap;gap:10px;margin:6px 0 14px 0;'
            f'font-family:{CORPO}">{blocos}</div>')


def figura(caminho, legenda, largura=900):
    """Embute a tela do terminal no notebook (fica no .ipynb) com a legenda abaixo."""
    with open(os.path.join(RAIZ, caminho), 'rb') as f:
        dados = base64.b64encode(f.read()).decode()
    display(HTML(f'<figure style="margin:8px 0 18px 0"><img src="data:image/png;base64,{dados}" '
                 f'style="max-width:{largura}px;width:100%;border-radius:8px;border:1px solid {BORDA};'
                 f'box-shadow:0 0 18px rgba(46,200,255,.16)"/><figcaption style="color:{TEXTO_2};'
                 f'font-size:12px;margin-top:6px;font-family:{CORPO}">{legenda}</figcaption></figure>'))


def tela(numero, parte, legenda):
    """Figura N.P: a tela evidencias/telas/NN-P-*.png, do Exercício N, Tarefa P (a 13 são os testes)."""
    prefixo = f'{numero:02d}-{parte}-'
    caminho = next(f for f in sorted(os.listdir(os.path.join(RAIZ, 'evidencias', 'telas'))) if f.startswith(prefixo))
    figura(f'evidencias/telas/{caminho}', f'Figura {numero}.{parte}. {legenda}')


def codigo(*objetos):
    """Código-fonte das funções e classes, lido do próprio arquivo em src/, com o intervalo de linhas."""
    for obj in objetos:
        linhas, inicio = inspect.getsourcelines(obj)
        arquivo = os.path.relpath(inspect.getsourcefile(obj), os.path.join(RAIZ, 'src')).replace(os.sep, '/')
        display(HTML(f'<div style="font-size:11px;color:{TEXTO_2};margin-top:4px;font-family:{MONO}">'
                     f'<span style="color:{NEON}">▸</span> src/{arquivo} · linhas {inicio}–{inicio + len(linhas) - 1}'
                     f'</div><pre style="background:#050b12;color:#e6edf3;border:1px solid {BORDA};'
                     f'border-left:3px solid {NEON};padding:12px 14px;border-radius:8px;font-size:12px;'
                     f'line-height:1.55;overflow-x:auto;white-space:pre;font-variant-ligatures:none;font-family:{MONO}">'
                     f'{realce(textwrap.dedent("".join(linhas)).rstrip())}</pre>'))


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
    plt.savefig(os.path.join(pasta, nome + '.png'), bbox_inches='tight')
    plt.show()


def legenda_grafico(texto):
    display(HTML(f'<div style="color:{TEXTO_2};font-size:12px;margin:-4px 0 16px 0;font-family:{CORPO}">{texto}</div>'))
