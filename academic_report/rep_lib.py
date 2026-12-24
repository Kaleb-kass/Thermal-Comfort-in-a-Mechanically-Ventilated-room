#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Single-source report builder.
The text is written once (content_*.py) as a list of blocks; this module numbers it, resolves cross-references and citations
and renders four outputs: PDF (reportlab), HTML (also the source for the Word file), LaTeX and Markdown.

Inline markup in all text:  <i> <b> <sub> <sup> <tt>   [[fig:key]] [[tab:key]] [[eq:key]] [[sec:key]]   [@ref1,ref2]
Plain "<", ">" and "&" may be written as they are."""
import hashlib
import html
import os
import re
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
FIGS = os.path.join(HERE, "figures")
EQD = os.path.join(FIGS, "eq")

DOC, REFS, META, LABEL = [], OrderedDict(), {}, {}
CITE_ORDER = []


# ------------------------------------------------------------------------------------------------ document model
def _add(kind, **kw): DOC.append(dict(kind=kind, **kw))
def H(level, key, title, numbered=True): _add("h", level=level, key=key, title=title, numbered=numbered)
def P(text): _add("p", text=text)
def UL(items): _add("ul", items=items)
def OL(items, labels=None): _add("ol", items=items, labels=labels)
def EQ(key, tex, plain=None): _add("eq", key=key, tex=tex)
def FIG(key, file, caption, width=1.0): _add("fig", key=key, file=file, caption=caption, width=width)
def TAB(key, caption, header, rows, align, widths, note=None, size=8.6): _add("tab", key=key, caption=caption, header=header, rows=rows, align=align, widths=widths, note=note, size=size)
def PB(): _add("pb")
def APPENDIX(): _add("appendix")
def ABSTRACT(text): _add("abstract", text=text)
def KEYWORDS(words): _add("keywords", words=words)
def CONTENTS(): _add("contents")
def NOMEN(symbols, abbreviations): _add("nomen", symbols=symbols, abbreviations=abbreviations)
def REFERENCES(): _add("references")
def REF(key, text): REFS[key] = text


# ------------------------------------------------------------------------------------------------ numbering and cross-references
def number_doc():
    s, app, nf, nt, ne = [0, 0, 0], False, 0, 0, 0
    LABEL.clear()
    for b in DOC:
        k = b["kind"]
        if k == "appendix": app, s = True, [0, 0, 0]
        elif k == "h" and b["numbered"]:
            lv = b["level"]; s[lv - 1] += 1
            for i in range(lv, 3): s[i] = 0
            if app:
                num = chr(64 + s[0]) + "".join("." + str(x) for x in s[1:lv])
                b["num"], b["disp"], word = num, ("Appendix " + num if lv == 1 else num), ("Appendix" if lv == 1 else "Section")
            else:
                num = ".".join(str(x) for x in s[:lv]); b["num"], b["disp"], word = num, num, "Section"
            LABEL["sec:" + b["key"]] = (word, num)
        elif k == "h": b["num"], b["disp"] = "", ""; LABEL["sec:" + b["key"]] = ("", b["title"])
        elif k == "fig": nf += 1; b["num"] = nf; LABEL["fig:" + b["key"]] = ("Figure", str(nf))
        elif k == "tab": nt += 1; b["num"] = nt; LABEL["tab:" + b["key"]] = ("Table", str(nt))
        elif k == "eq": ne += 1; b["num"] = ne; LABEL["eq:" + b["key"]] = ("", f"({ne})")
    CITE_ORDER.clear()
    for t in all_texts():
        for m in re.finditer(r"\[@([^\]]+)\]", t):
            for kk in m.group(1).split(","):
                kk = kk.strip()
                if kk not in CITE_ORDER: CITE_ORDER.append(kk)
    for kk in CITE_ORDER:
        if kk not in REFS: raise KeyError("citation without reference: " + kk)
    for kk in REFS:
        if kk not in CITE_ORDER: raise KeyError("reference never cited: " + kk)


def all_texts():
    for b in DOC:
        k = b["kind"]
        if k in ("p", "abstract"): yield b["text"]
        elif k in ("ul", "ol"): yield from b["items"]
        elif k == "fig": yield b["caption"]
        elif k == "tab":
            yield b["caption"]
            if b["note"]: yield b["note"]
            for c in b["header"]: yield c
            for r in b["rows"]:
                if isinstance(r, dict): yield r["span"]
                elif r != "-": yield from r
        elif k == "h": yield b["title"]
    yield META.get("title", "")


def cnum(key): return CITE_ORDER.index(key) + 1


# ------------------------------------------------------------------------------------------------ inline text conversion
STRICT = True
TOKEN = re.compile(r"</?(?:i|b|sub|sup|tt)>|\[\[(?:fig|tab|eq|sec):[A-Za-z0-9_]+\]\]|\[@[^\]]+\]")

TEXMAP = {"°": r"\textdegree{}", "×": r"\texttimes{}", "−": r"$-$", "–": "--", "—": "---", "‘": "`", "’": "'", "“": "``", "”": "''", "≈": r"$\approx$", "≤": r"$\leq$",
          "≥": r"$\geq$", "±": r"$\pm$", "·": r"$\cdot$", "µ": r"$\mu$", "μ": r"$\mu$", "α": r"$\alpha$", "β": r"$\beta$", "γ": r"$\gamma$", "δ": r"$\delta$", "Δ": r"$\Delta$",
          "ε": r"$\varepsilon$", "η": r"$\eta$", "θ": r"$\theta$", "λ": r"$\lambda$", "ν": r"$\nu$", "ρ": r"$\rho$", "σ": r"$\sigma$", "τ": r"$\tau$", "φ": r"$\varphi$", "Φ": r"$\Phi$",
          "ω": r"$\omega$", "Ω": r"$\Omega$", "κ": r"$\kappa$", "χ": r"$\chi$", "ψ": r"$\psi$", "Σ": r"$\Sigma$", "→": r"$\rightarrow$", "←": r"$\leftarrow$", "↑": r"$\uparrow$", "↓": r"$\downarrow$",
          "√": r"$\surd$", "′": r"$'$", "″": r"$''$", "²": r"\textsuperscript{2}", "³": r"\textsuperscript{3}", "¹": r"\textsuperscript{1}", "ℓ": r"$\ell$", "∂": r"$\partial$", "∑": r"$\sum$",
          "∞": r"$\infty$", "ṁ": r"$\dot{m}$", "…": r"\ldots{}", "•": r"\textbullet{}", "§": r"\S{}", "¶": r"\P{}", "\u00a0": "~", "\u202f": r"\,", "≠": r"$\neq$", "≡": r"$\equiv$",
          "‰": r"\textperthousand{}", "Å": r"\AA{}", "ö": r'\"o', "ä": r'\"a', "ü": r'\"u', "é": r"\'e", "½": r"$\frac{1}{2}$", "∕": "/", "⁄": "/", "÷": r"$\div$", "∝": r"$\propto$",
          "Π": r"$\Pi$", "π": r"$\pi$", "ξ": r"$\xi$", "ζ": r"$\zeta$", "∆": r"$\Delta$", "ṫ": r"$\dot{t}$", "∼": r"$\sim$", "⁻": r"\textsuperscript{$-$}", "ū": r"$\bar{u}$"}
TEXSPECIAL = {"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "$": r"\$", "&": r"\&", "#": r"\#", "^": r"\textasciicircum{}", "_": r"\_", "%": r"\%", "~": r"\textasciitilde{}"}


def _esc(s, fmt):
    if fmt in ("pdf", "html"): return html.escape(s, quote=False)
    if fmt == "tex":
        o = []
        for ch in s:
            if ch in TEXSPECIAL: o.append(TEXSPECIAL[ch])
            elif ch in TEXMAP: o.append(TEXMAP[ch])
            elif ord(ch) > 127: raise ValueError(f"character {ch!r} (U+{ord(ch):04X}) has no LaTeX mapping in: {s[:60]!r}")
            else: o.append(ch)
        return "".join(o)
    if fmt == "md": return s.replace("|", "\\|")
    return s


def _tag(tok, fmt):
    closing = tok.startswith("</"); name = tok.strip("</>")
    if fmt == "pdf":
        if name == "tt": return "</font>" if closing else '<font name="Mono" size="9.2">'
        if name in ("sub", "sup"):
            if closing: return "</sub>" if name == "sub" else "</super>"
            return '<sub rise="24%" size="72%">' if name == "sub" else '<super rise="38%" size="72%">'
        return f"</{name}>" if closing else f"<{name}>"
    if fmt == "html": return f"</{'code' if name == 'tt' else name}>" if closing else f"<{'code' if name == 'tt' else name}>"
    if fmt == "tex":
        cmd = {"i": r"\textit{", "b": r"\textbf{", "sub": r"\textsubscript{", "sup": r"\textsuperscript{", "tt": r"\texttt{"}[name]
        return "}" if closing else cmd
    if fmt == "md":
        if name in ("sub", "sup"): return tok
        return {"i": "*", "b": "**", "tt": "`"}[name]
    raise ValueError(fmt)


def _ref(tok, fmt):
    kind, key = tok[2:-2].split(":")
    if not STRICT and kind + ":" + key not in LABEL: return "the full report"
    word, num = LABEL[kind + ":" + key]; anchor = f"{kind}_{key}"
    if kind == "eq": shown = num
    elif kind == "sec" and not word: shown = num
    else: shown = f"{word}\u00a0{num}"
    if fmt in ("pdf",): return f'<a href="#{anchor}" color="#17457a">{shown}</a>'
    if fmt == "html": return f'<a href="#{anchor}">{shown}</a>'
    if fmt == "md": return shown.replace("\u00a0", " ")
    if fmt == "tex":
        if kind == "eq": return rf"(\ref{{eq:{key}}})"
        return rf"{word}~\ref{{{kind}:{key}}}" if word else rf"\ref{{{kind}:{key}}}"
    raise ValueError(fmt)


def _cite(tok, fmt):
    keys = [k.strip() for k in tok[2:-1].split(",")]
    if fmt == "tex": return rf"\cite{{{','.join(keys)}}}"
    pairs = sorted((cnum(k), k) for k in keys)

    def one(n, k):
        if fmt == "pdf": return f'<a href="#ref_{k}" color="{LINK_BLUE}">{n}</a>'
        if fmt == "html": return f'<a href="#ref_{k}">{n}</a>'
        return str(n)
    parts, i = [], 0
    while i < len(pairs):
        j = i
        while j + 1 < len(pairs) and pairs[j + 1][0] == pairs[j][0] + 1: j += 1
        if j - i >= 2: parts.append(one(*pairs[i]) + "\u2013" + one(*pairs[j]))
        else: parts += [one(*pairs[t]) for t in range(i, j + 1)]
        i = j + 1
    return "[" + ", ".join(parts) + "]"


def inline(text, fmt, keep_nl=False):
    text = text if keep_nl else " ".join(text.split())
    out, pos = [], 0
    for m in TOKEN.finditer(text):
        out.append(_esc(text[pos:m.start()], fmt)); tok = m.group(0); pos = m.end()
        out.append(_ref(tok, fmt) if tok.startswith("[[") else _cite(tok, fmt) if tok.startswith("[@") else _tag(tok, fmt))
    out.append(_esc(text[pos:], fmt)); s = "".join(out)
    if keep_nl:
        br = {"pdf": "<br/>", "html": "<br>", "tex": r"\newline{}", "md": "<br>"}[fmt]
        s = "\n".join(x.strip() for x in s.split("\n")); s = s.replace("\n", br)
    return s


def plain(text):
    t = TOKEN.sub(lambda m: "", text)
    return " ".join(t.split())


def short_title(caption):
    t = plain(caption); i = t.find(". "); return t if i < 0 else t[:i + 1]


# ------------------------------------------------------------------------------------------------ equations as images (PDF / HTML) and as LaTeX
def eq_png(tex):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image as PI
    os.makedirs(EQD, exist_ok=True)
    path = os.path.join(EQD, "eq_" + hashlib.md5(tex.encode()).hexdigest()[:10] + ".png")
    if not os.path.exists(path):
        plt.rcParams.update({"mathtext.fontset": "stix", "font.family": "STIXGeneral"})
        fig = plt.figure(figsize=(0.1, 0.1)); fig.text(0, 0, "$" + tex + "$", fontsize=11.5, color="#111111")
        fig.savefig(path, dpi=300, transparent=True, bbox_inches="tight", pad_inches=0.04); plt.close(fig)
    w, h = PI.open(path).size
    return path, w * 72.0 / 300.0, h * 72.0 / 300.0


# ------------------------------------------------------------------------------------------------ PDF
PAGE_W, PAGE_H = 595.2756, 841.8898
MARG = 70.866                                       # 2.5 cm
TEXTW, TEXTH = PAGE_W - 2 * MARG, PAGE_H - 2 * MARG
LINK_BLUE = "#17457a"


def _setup_fonts():
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    d = "/usr/share/fonts/truetype/liberation2/"
    spec = {"Serif": "LiberationSerif-Regular", "Serif-B": "LiberationSerif-Bold", "Serif-I": "LiberationSerif-Italic", "Serif-BI": "LiberationSerif-BoldItalic",
            "Sans": "LiberationSans-Regular", "Sans-B": "LiberationSans-Bold", "Sans-I": "LiberationSans-Italic", "Sans-BI": "LiberationSans-BoldItalic", "Mono": "LiberationMono-Regular"}
    for n, f in spec.items():
        if n not in pdfmetrics.getRegisteredFontNames(): pdfmetrics.registerFont(TTFont(n, d + f + ".ttf"))
    pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="Serif-B", italic="Serif-I", boldItalic="Serif-BI")
    pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Sans-B", italic="Sans-I", boldItalic="Sans-BI")
    return pdfmetrics


def check_glyphs():
    pm = _setup_fonts(); missing = {}
    for fam in ("Serif", "Serif-B", "Serif-I", "Sans", "Sans-B"):
        cmap = pm.getFont(fam).face.charToGlyph
        for t in all_texts():
            for ch in re.sub(r"<[^>]+>|\[\[[^\]]+\]\]|\[@[^\]]+\]", "", t):
                if ch not in "\n\t " and ord(ch) not in cmap: missing.setdefault(ch, set()).add(fam)
    if missing: raise ValueError("glyphs missing in fonts: " + ", ".join(f"{c!r} U+{ord(c):04X} {sorted(v)}" for c, v in missing.items()))


def build_pdf(path):
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import (BaseDocTemplate, CondPageBreak, Frame, Image, KeepTogether, ListFlowable, ListItem, PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle)
    from reportlab.platypus.tableofcontents import TableOfContents
    from PIL import Image as PI
    _setup_fonts()
    INK, GREY, LIGHT = colors.HexColor("#1a1a1a"), colors.HexColor("#5b6068"), colors.HexColor("#c9ced6")

    def S(name, **kw):
        base = dict(fontName="Serif", fontSize=10.5, leading=14.6, textColor=INK, alignment=TA_JUSTIFY, allowWidows=0, allowOrphans=0)
        base.update(kw); return ParagraphStyle(name, **base)
    ST = dict(
        body=S("body", spaceAfter=6.5),
        abstract=S("abstract", fontSize=10, leading=13.8, spaceAfter=5),
        h1=S("h1", fontName="Sans-B", fontSize=15.5, leading=19.5, spaceBefore=22, spaceAfter=9, alignment=TA_LEFT, keepWithNext=1),
        h2=S("h2", fontName="Sans-B", fontSize=12, leading=15.5, spaceBefore=14, spaceAfter=5.5, alignment=TA_LEFT, keepWithNext=1),
        h3=S("h3", fontName="Sans-B", fontSize=10.5, leading=13.5, spaceBefore=10, spaceAfter=3.5, alignment=TA_LEFT, keepWithNext=1),
        title=S("title", fontName="Sans-B", fontSize=23, leading=28.5, alignment=TA_LEFT, spaceAfter=10),
        meta=S("meta", fontName="Sans", fontSize=9.5, leading=13, textColor=GREY, alignment=TA_LEFT),
        cap=S("cap", fontSize=9.4, leading=12.6, spaceBefore=4, spaceAfter=11, alignment=TA_JUSTIFY),
        tcap=S("tcap", fontSize=9.4, leading=12.6, spaceBefore=9, spaceAfter=4, alignment=TA_LEFT, keepWithNext=1),
        note=S("note", fontSize=8.6, leading=11.3, spaceBefore=3, spaceAfter=10, textColor=GREY, alignment=TA_LEFT),
        eqn=S("eqn", alignment=TA_RIGHT, spaceAfter=0),
        tl=S("tl", fontName="Sans", fontSize=8.6, leading=10.8, alignment=TA_LEFT), tr=S("tr", fontName="Sans", fontSize=8.6, leading=10.8, alignment=TA_RIGHT),
        tc=S("tc", fontName="Sans", fontSize=8.6, leading=10.8, alignment=TA_CENTER),
        ref=S("ref", fontSize=9.6, leading=12.9, leftIndent=22, firstLineIndent=-22, spaceAfter=3.2, alignment=TA_LEFT),
        li=S("li", spaceAfter=3, alignment=TA_JUSTIFY),
        toc0=S("toc0", fontName="Sans-B", fontSize=9.8, leading=13, spaceBefore=4, alignment=TA_LEFT, leftIndent=0, rightIndent=22),
        toc1=S("toc1", fontName="Sans", fontSize=9.3, leading=12, alignment=TA_LEFT, leftIndent=16, rightIndent=22),
        toc2=S("toc2", fontName="Sans", fontSize=8.8, leading=11.4, alignment=TA_LEFT, leftIndent=34, rightIndent=22, textColor=GREY),
        lof=S("lof", fontName="Sans", fontSize=9.0, leading=11.8, alignment=TA_LEFT, leftIndent=0, rightIndent=22),
        nomen_h=S("nomen_h", fontName="Sans-B", fontSize=9.8, leading=12.5, spaceBefore=8, spaceAfter=3, alignment=TA_LEFT),
    )

    class Reg(Paragraph):
        """Paragraph that registers itself (bookmark, outline, contents entry) at the moment it is drawn, so the page number is always right."""
        def __init__(self, text, style, kind, key, label, title, level=0):
            Paragraph.__init__(self, text, style); self._reg = (kind, key, label, title, level)

        def draw(self):
            kind, key, label, title, level = self._reg; c = self.canv; doc = c._doctemplate
            c.bookmarkHorizontal(key, 0, self.height + 6)
            if kind in ("h", "o"): c.addOutlineEntry((label + "  " + plain(title)).strip(), key, level, closed=0 if level == 0 else 1)
            if kind == "h":
                doc.notify("TOCEntry", (level, ((label + "&nbsp;&nbsp;") if label else "") + inline(title, "pdf"), doc.page, key))
            elif kind == "fig": doc.notify("LOFEntry", (0, "<b>" + label + "</b>&nbsp;&nbsp;" + inline(title, "pdf"), doc.page, key))
            elif kind == "tab": doc.notify("LOTEntry", (0, "<b>" + label + "</b>&nbsp;&nbsp;" + inline(title, "pdf"), doc.page, key))
            Paragraph.draw(self)

    class ListOf(TableOfContents):
        def __init__(self, kind):
            TableOfContents.__init__(self); self._kind = kind; self.levelStyles = [ST["lof"]]; self.dotsMinLevel = 0

        def notify(self, kind, stuff):
            if kind == self._kind: self.addEntry(*stuff)

    class FloatBox(KeepTogether):
        """Figure or table that is placed where it fits; if it does not fit in the rest of the page it is deferred to the top of the next page, so that text can fill the gap."""
        def real_height(self, canv, aW):
            from reportlab.platypus.flowables import _listWrapOn
            return _listWrapOn(self._content, aW, canv)[1]

    class Flush(Spacer):
        """Marker: floats that are still waiting must be placed before this point."""
        def __init__(self): Spacer.__init__(self, 0, 0)

    class Doc(BaseDocTemplate):
        def beforeDocument(self): self._deferred = []

        def handle_flowable(self, flowables):
            fr = getattr(self, "frame", None)
            if fr is None: return BaseDocTemplate.handle_flowable(self, flowables)
            if self._deferred and fr._atTop:
                flowables[0:0] = self._deferred; self._deferred = []
            f = flowables[0]
            if isinstance(f, Flush):
                del flowables[0]
                if self._deferred: flowables[0:0] = [PageBreak(), Flush()]
                return
            if isinstance(f, FloatBox):
                if self._deferred or (not fr._atTop and f.real_height(self.canv, fr._getAvailableWidth()) > fr._y - fr._y1p):
                    del flowables[0]; self._deferred.append(f); return
            BaseDocTemplate.handle_flowable(self, flowables)

        def __init__(self, fn):
            BaseDocTemplate.__init__(self, fn, pagesize=(PAGE_W, PAGE_H), leftMargin=MARG, rightMargin=MARG, topMargin=MARG, bottomMargin=MARG,
                                     title=plain(META["title"]), author="", subject=META.get("subject", ""), keywords=", ".join(META.get("keywords", [])), creator="")
            fr = Frame(MARG, MARG, TEXTW, TEXTH, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
            self.addPageTemplates([PageTemplate(id="main", frames=[fr], onPage=self.decor)])

        def decor(self, c, doc):
            c.saveState(); c.setFont("Sans", 8.2); c.setFillColor(GREY)
            if doc.page > 1:
                c.drawString(MARG, PAGE_H - MARG + 20, META["short_title"]); c.setStrokeColor(LIGHT); c.setLineWidth(0.5); c.line(MARG, PAGE_H - MARG + 14, PAGE_W - MARG, PAGE_H - MARG + 14)
            c.drawCentredString(PAGE_W / 2, MARG - 30, str(doc.page)); c.restoreState()

    def P_(text, style="body"): return Paragraph(inline(text, "pdf"), ST[style])

    def eq_flow(b):
        p, w, h = eq_png(b["tex"]); sc = min(1.0, (TEXTW * 0.80) / w)
        t = Table([["", Image(p, width=w * sc, height=h * sc), Paragraph(f'<a name="eq_{b["key"]}"/>({b["num"]})', ST["eqn"])]], colWidths=[TEXTW * 0.07, TEXTW * 0.80, TEXTW * 0.13])
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("ALIGN", (1, 0), (1, 0), "CENTER"), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                               ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
        return t

    def fig_flow(b):
        path = os.path.join(FIGS, b["file"]); iw, ih = PI.open(path).size; w = TEXTW * b["width"]; h = w * ih / iw
        if h > 0.74 * TEXTH: w, h = w * 0.74 * TEXTH / h, 0.74 * TEXTH
        cap = Reg(f'<a name="fig_{b["key"]}"/><font name="Sans-B">Figure {b["num"]}.</font> ' + inline(b["caption"], "pdf"), ST["cap"], "fig", "fig_" + b["key"], f"Figure {b['num']}", short_title(b["caption"]))
        return FloatBox([Image(path, width=w, height=h), cap])

    def tab_flow(b):
        n = len(b["header"]); tw = TEXTW; ws = [tw * x / sum(b["widths"]) for x in b["widths"]]; sz = b["size"]
        sty = {a: ParagraphStyle("t" + a, parent=ST["t" + a], fontSize=sz, leading=sz * 1.26) for a in "lrc"}
        al = list(b["align"])
        data = [[Paragraph("<b>" + inline(h, "pdf", keep_nl=True) + "</b>", sty[a]) for h, a in zip(b["header"], al)]]
        ts = [("LINEABOVE", (0, 0), (-1, 0), 1.0, INK), ("LINEBELOW", (0, 0), (-1, 0), 0.5, INK), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 2.4),
              ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6), ("LEFTPADDING", (0, 0), (-1, -1), 3.5), ("RIGHTPADDING", (0, 0), (-1, -1), 3.5)]
        for r in b["rows"]:
            i = len(data)
            if r == "-": ts.append(("LINEBELOW", (0, i - 1), (-1, i - 1), 0.35, LIGHT)); continue
            if isinstance(r, dict):
                data.append([Paragraph("<b><i>" + inline(r["span"], "pdf") + "</i></b>", sty["l"])] + [""] * (n - 1)); ts += [("SPAN", (0, i), (-1, i)), ("TOPPADDING", (0, i), (-1, i), 5)]; continue
            data.append([Paragraph(inline(c, "pdf", keep_nl=True), sty[a]) for c, a in zip(r, al)])
        ts.append(("LINEBELOW", (0, -1), (-1, -1), 1.0, INK))
        t = Table(data, colWidths=ws, repeatRows=1); t.setStyle(TableStyle(ts))
        cap = Reg(f'<a name="tab_{b["key"]}"/><font name="Sans-B">Table {b["num"]}.</font> ' + inline(b["caption"], "pdf"), ST["tcap"], "tab", "tab_" + b["key"], f"Table {b['num']}", short_title(b["caption"]))
        fl = [cap, t]
        if b["note"]: fl.append(Paragraph(inline(b["note"], "pdf"), ST["note"]))
        else: fl.append(Spacer(1, 9))
        return [FloatBox(fl)]

    def list_flow(b):
        items = [ListItem(Paragraph(inline(x, "pdf"), ST["li"]), leftIndent=18) for x in b["items"]]
        if b["kind"] == "ul": return ListFlowable(items, bulletType="bullet", start="•", leftIndent=18, bulletFontName="Serif", bulletFontSize=10, spaceAfter=4)
        if b.get("labels"):
            rows = [[Paragraph("<b>" + inline(l, "pdf") + "</b>", ST["body"]), Paragraph(inline(x, "pdf"), ST["li"])] for l, x in zip(b["labels"], b["items"])]
            t = Table(rows, colWidths=[30, TEXTW - 30]); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)])); return t
        return ListFlowable(items, bulletType="1", bulletFormat="%s.", bulletFontName="Serif", bulletFontSize=10.5, leftIndent=20, spaceAfter=4)

    def nomen_flow(b):
        out = []
        for head, rows, ws in (("Symbols", b["symbols"], [0.12, 0.70, 0.18]), ("Abbreviations", b["abbreviations"], [0.14, 0.844])):
            out.append(Paragraph(head, ST["nomen_h"]))
            data = [[Paragraph(inline(c, "pdf"), ST["tl"]) for c in r] for r in rows]; cw = [TEXTW * x for x in ws]
            t = Table(data, colWidths=cw); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 1.3), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.3),
                                                                   ("LEFTPADDING", (0, 0), (-1, -1), 2), ("LINEABOVE", (0, 0), (-1, 0), 0.6, INK), ("LINEBELOW", (0, -1), (-1, -1), 0.6, INK)])); out.append(t)
        return out

    story = [Paragraph(inline("Technical report · " + META["date"], "pdf"), ST["meta"]), Spacer(1, 14), Paragraph(inline(META["title"], "pdf"), ST["title"]), Spacer(1, 4)]
    toc, lof, lot = TableOfContents(), ListOf("LOFEntry"), ListOf("LOTEntry")
    toc.levelStyles = [ST["toc0"], ST["toc1"], ST["toc2"]]; toc.dotsMinLevel = 0
    lot.levelStyles = [ST["lof"]]
    n_h1 = 0
    for b in DOC:
        k = b["kind"]
        if k == "abstract":
            story += [Reg("Abstract", ST["h2"], "h", "sec_abstract", "", "Abstract", 0), Paragraph(inline(b["text"], "pdf"), ST["abstract"])]
        elif k == "keywords":
            story.append(Paragraph("<font name=\"Sans-B\" size=\"9\">Keywords:</font> " + inline("; ".join(b["words"]), "pdf"), ST["abstract"])); story.append(PageBreak())
        elif k == "contents":
            story += [Reg("Contents", ST["h1"], "o", "sec_contents", "", "Contents", 0), toc, Spacer(1, 6), Paragraph("List of figures", ST["h2"]), lof, Paragraph("List of tables", ST["h2"]), lot, PageBreak()]
        elif k == "nomen":
            story += [Reg("Nomenclature", ST["h1"], "h", "sec_nomenclature", "", "Nomenclature", 0)] + nomen_flow(b) + [PageBreak()]
        elif k == "h":
            lv = b["level"]; label = b["disp"]; style = ST["h%d" % lv]
            if lv == 1:
                n_h1 += 1; story.append(Flush()); story.append(CondPageBreak(TEXTH * 0.28))
            txt = ((label + "&nbsp;&nbsp;&nbsp;") if label else "") + inline(b["title"], "pdf")
            story.append(Reg(f'<a name="sec_{b["key"]}"/>' + txt, style, "h", "sec_" + b["key"], label, b["title"], lv - 1))
        elif k == "p": story.append(P_(b["text"]))
        elif k in ("ul", "ol"): story.append(list_flow(b))
        elif k == "eq": story.append(eq_flow(b))
        elif k == "fig": story.append(fig_flow(b))
        elif k == "tab": story += tab_flow(b)
        elif k == "pb": story += [Flush(), PageBreak()]
        elif k == "appendix": story += [Flush(), PageBreak()]
        elif k == "references":
            story += [Flush(), CondPageBreak(TEXTH * 0.3), Reg("References", ST["h1"], "h", "sec_references", "", "References", 0)]
            for kk in CITE_ORDER:
                story.append(Paragraph(f'<a name="ref_{kk}"/>[{cnum(kk)}]&nbsp;&nbsp;' + inline(REFS[kk], "pdf"), ST["ref"]))
    story.append(Flush())
    doc = Doc(path); doc.multiBuild(story)


# ------------------------------------------------------------------------------------------------ HTML (also the source for the Word file)
CSS = """
body{font-family:'Liberation Serif','Times New Roman',serif;font-size:11pt;line-height:1.4;max-width:44em;margin:2em auto;color:#1a1a1a}
h1,h2,h3{font-family:'Liberation Sans',Arial,sans-serif;color:#111}
h1{font-size:17pt;margin-top:1.6em} h2{font-size:13pt;margin-top:1.3em} h3{font-size:11pt}
p{text-align:justify;margin:0.5em 0} p.title{font-family:'Liberation Sans',Arial,sans-serif;font-size:22pt;font-weight:bold;text-align:left}
p.meta{font-family:'Liberation Sans',Arial,sans-serif;font-size:9.5pt;color:#555}
p.cap{font-size:9.5pt} p.tcap{font-size:9.5pt;margin-bottom:2pt} p.note{font-size:8.5pt;color:#555}
table.data{border-collapse:collapse;margin:0.3em 0 0.8em 0;font-family:'Liberation Sans',Arial,sans-serif;font-size:8.5pt;width:100%}
table.data th{border-top:1.5pt solid #000;border-bottom:0.75pt solid #000;text-align:left;padding:2pt 4pt;vertical-align:top}
table.data td{padding:2pt 4pt;vertical-align:top}
table.data tr.last td{border-bottom:1.5pt solid #000}
table.eq{width:100%;border-collapse:collapse} td.eqn{text-align:right;width:12%}
div.fig{text-align:center;margin:1em 0 0.4em 0} div.fig img{max-width:100%}
.ref{font-size:10pt;text-indent:-1.8em;margin-left:1.8em;text-align:left}
"""


def build_html(path, for_word=False):
    from PIL import Image as PI
    o = ["<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8">', f"<title>{inline(META['title'], 'html')}</title>", f"<style>{CSS}</style></head><body>"]
    o.append(f'<p class="meta">Technical report · {META["date"]}</p><p class="title">{inline(META["title"], "html")}</p>')
    nref = lambda kk: f'<a name="ref_{kk}"></a>'

    def src(path_rel):
        """Image source: a relative link for the web page, an embedded (resized) picture for the Word file."""
        if not for_word: return path_rel
        import base64, io
        im = PI.open(os.path.join(HERE, path_rel)).convert("RGB")
        if im.size[0] > 1500: im = im.resize((1500, round(im.size[1] * 1500 / im.size[0])), PI.LANCZOS)
        buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
        return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()

    def toc():
        o.append('<h1 id="sec_contents">Contents</h1><p>')
        for b in DOC:
            if b["kind"] == "h" and b["level"] <= 2:
                pad = "&nbsp;" * (6 * (b["level"] - 1)); lab = (b["disp"] + "&nbsp;&nbsp;") if b["disp"] else ""
                o.append(f'{pad}<a href="#sec_{b["key"]}">{lab}{inline(b["title"], "html")}</a><br>')
        o.append("</p>")
    for b in DOC:
        k = b["kind"]
        if k == "abstract": o.append(f'<h2 id="sec_abstract">Abstract</h2><p>{inline(b["text"], "html")}</p>')
        elif k == "keywords": o.append(f'<p><b>Keywords:</b> {inline("; ".join(b["words"]), "html")}</p>')
        elif k == "contents": toc()
        elif k == "nomen":
            o.append('<h1 id="sec_nomenclature">Nomenclature</h1>')
            for head, rows in (("Symbols", b["symbols"]), ("Abbreviations", b["abbreviations"])):
                o.append(f"<h3>{head}</h3><table class='data' border='0' cellpadding='2'>")
                for r in rows: o.append("<tr>" + "".join(f"<td>{inline(c, 'html')}</td>" for c in r) + "</tr>")
                o.append("</table>")
        elif k == "h":
            lv = b["level"]; lab = (b["disp"] + "&nbsp;&nbsp;") if b["disp"] else ""
            o.append(f'<h{lv} id="sec_{b["key"]}"><a name="sec_{b["key"]}"></a>{lab}{inline(b["title"], "html")}</h{lv}>')
        elif k == "p": o.append(f'<p>{inline(b["text"], "html")}</p>')
        elif k == "ul": o.append("<ul>" + "".join(f"<li>{inline(x, 'html')}</li>" for x in b["items"]) + "</ul>")
        elif k == "ol":
            if b.get("labels"): o.append("<table border='0' cellpadding='2'>" + "".join(f"<tr><td valign='top'><b>{inline(l, 'html')}</b></td><td>{inline(x, 'html')}</td></tr>" for l, x in zip(b["labels"], b["items"])) + "</table>")
            else: o.append("<ol>" + "".join(f"<li>{inline(x, 'html')}</li>" for x in b["items"]) + "</ol>")
        elif k == "eq":
            p, w, h = eq_png(b["tex"]); rel = os.path.relpath(p, HERE).replace(os.sep, "/")
            o.append(f'<table class="eq" border="0"><tr><td align="center"><a name="eq_{b["key"]}"></a><img src="{src(rel)}" width="{round(w * 96 / 72)}" height="{round(h * 96 / 72)}"></td><td class="eqn" align="right">({b["num"]})</td></tr></table>')
        elif k == "fig":
            iw, ih = PI.open(os.path.join(FIGS, b["file"])).size; wpx = round(620 * b["width"])
            o.append(f'<div class="fig"><a name="fig_{b["key"]}"></a><img src="{src("figures/" + b["file"])}" width="{wpx}" height="{round(wpx * ih / iw)}"></div><p class="cap"><b>Figure {b["num"]}.</b> {inline(b["caption"], "html")}</p>')
        elif k == "tab":
            ws = [100.0 * x / sum(b["widths"]) for x in b["widths"]]; al = {"l": "left", "r": "right", "c": "center"}
            o.append(f'<p class="tcap"><a name="tab_{b["key"]}"></a><b>Table {b["num"]}.</b> {inline(b["caption"], "html")}</p><table class="data" border="0" cellspacing="0" cellpadding="3" width="100%">')
            o.append("".join(f'<col width="{w:.1f}%">' for w in ws))
            o.append("<tr>" + "".join(f'<th align="{al[a]}" valign="top">{inline(h, "html", keep_nl=True)}</th>' for h, a in zip(b["header"], b["align"])) + "</tr>")
            rows = [r for r in b["rows"] if r != "-"]
            for i, r in enumerate(rows):
                last = " class='last'" if i == len(rows) - 1 else ""
                if isinstance(r, dict): o.append(f'<tr><td colspan="{len(b["header"])}"><b><i>{inline(r["span"], "html")}</i></b></td></tr>')
                else: o.append(f"<tr{last}>" + "".join(f'<td align="{al[a]}" valign="top">{inline(c, "html", keep_nl=True)}</td>' for c, a in zip(r, b["align"])) + "</tr>")
            o.append("</table>")
            if b["note"]: o.append(f'<p class="note">{inline(b["note"], "html")}</p>')
        elif k == "references":
            o.append('<h1 id="sec_references">References</h1>')
            for kk in CITE_ORDER: o.append(f'<p class="ref">{nref(kk)}[{cnum(kk)}]&nbsp;&nbsp;{inline(REFS[kk], "html")}</p>')
    o.append("</body></html>")
    open(path, "w", encoding="utf-8").write("\n".join(o))


# ------------------------------------------------------------------------------------------------ LaTeX
PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{mathptmx}
\usepackage[scaled=0.92]{helvet}
\usepackage{textcomp}
\usepackage[a4paper,margin=2.5cm]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{booktabs,array,longtable}
\usepackage{xcolor}
\usepackage{enumitem}
\usepackage{caption}
\usepackage{titlesec}
\usepackage{fancyhdr}
\usepackage[hidelinks]{hyperref}
\captionsetup{font=small,labelfont={sf,bf},labelsep=period}
\titleformat{\section}{\sffamily\Large\bfseries}{\thesection}{0.8em}{}
\titleformat{\subsection}{\sffamily\large\bfseries}{\thesubsection}{0.8em}{}
\titleformat{\subsubsection}{\sffamily\normalsize\bfseries}{\thesubsubsection}{0.8em}{}
\pagestyle{fancy}\fancyhf{}\fancyhead[L]{\sffamily\footnotesize SHORTTITLE}\fancyfoot[C]{\sffamily\footnotesize\thepage}\renewcommand{\headrulewidth}{0.3pt}
\setlength{\parindent}{0pt}\setlength{\parskip}{0.55em}
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\newcolumntype{R}[1]{>{\raggedleft\arraybackslash}p{#1}}
\newcolumntype{C}[1]{>{\centering\arraybackslash}p{#1}}
"""


def build_tex(path):
    from PIL import Image as PI
    o = [PREAMBLE.replace("SHORTTITLE", inline(META["short_title"], "tex")), r"\begin{document}", r"\sloppy"]
    o.append(rf"\begin{{center}}{{\sffamily\footnotesize Technical report \textperiodcentered{{}} {inline(META['date'], 'tex')}}}\\[1.2em]{{\sffamily\LARGE\bfseries {inline(META['title'], 'tex')}}}\end{{center}}")
    for b in DOC:
        k = b["kind"]
        if k == "abstract": o.append(r"\section*{Abstract}" + "\n" + inline(b["text"], "tex"))
        elif k == "keywords": o.append(r"\par\textbf{Keywords:} " + inline("; ".join(b["words"]), "tex")); o.append(r"\clearpage")
        elif k == "contents": o.append(r"\tableofcontents" + "\n" + r"\listoffigures" + "\n" + r"\listoftables" + "\n" + r"\clearpage")
        elif k == "nomen":
            o.append(r"\section*{Nomenclature}\addcontentsline{toc}{section}{Nomenclature}")
            for head, rows, ws in (("Symbols", b["symbols"], [0.12, 0.66, 0.18]), ("Abbreviations", b["abbreviations"], [0.14, 0.844])):
                spec = "".join(rf"L{{{w * 0.96:.3f}\textwidth}}" for w in ws)
                o.append(rf"\subsection*{{{head}}}" + "\n" + rf"\small\begin{{longtable}}[l]{{{spec}}}\toprule\endhead")
                o.append(" \\\\\n".join(" & ".join(inline(c, "tex") for c in r) for r in rows) + r" \\ \bottomrule\end{longtable}\normalsize")
            o.append(r"\clearpage")
        elif k == "h":
            cmd = {1: "section", 2: "subsection", 3: "subsubsection"}[b["level"]]
            o.append(rf"\{cmd}{'' if b['numbered'] else '*'}{{{inline(b['title'], 'tex')}}}\label{{sec:{b['key']}}}" + ("" if b["numbered"] else rf"\addcontentsline{{toc}}{{{cmd}}}{{{inline(b['title'], 'tex')}}}"))
        elif k == "p": o.append(inline(b["text"], "tex"))
        elif k == "ul": o.append(r"\begin{itemize}[leftmargin=1.6em,itemsep=0.15em,topsep=0.2em]" + "\n" + "\n".join(r"\item " + inline(x, "tex") for x in b["items"]) + "\n" + r"\end{itemize}")
        elif k == "ol":
            if b.get("labels"): o.append(r"\begin{description}[leftmargin=2.8em,labelwidth=2.2em,itemsep=0.15em,topsep=0.2em]" + "\n" + "\n".join(rf"\item[{inline(l, 'tex')}] " + inline(x, "tex") for l, x in zip(b["labels"], b["items"])) + "\n" + r"\end{description}")
            else: o.append(r"\begin{enumerate}[leftmargin=1.8em,itemsep=0.15em,topsep=0.2em]" + "\n" + "\n".join(r"\item " + inline(x, "tex") for x in b["items"]) + "\n" + r"\end{enumerate}")
        elif k == "eq": o.append(rf"\begin{{equation}}\label{{eq:{b['key']}}}" + "\n" + b["tex"] + "\n" + r"\end{equation}")
        elif k == "fig":
            o.append(rf"\begin{{figure}}[tbp]\centering\includegraphics[width={b['width'] * 0.99:.2f}\textwidth,keepaspectratio]{{figures/{b['file']}}}" + "\n" +
                     rf"\caption{{{inline(b['caption'], 'tex')}}}\label{{fig:{b['key']}}}\end{{figure}}")
        elif k == "tab":
            ws = [x / sum(b["widths"]) for x in b["widths"]]; n = len(ws); cmap = {"l": "L", "r": "R", "c": "C"}
            spec = "".join(rf"{cmap[a]}{{\dimexpr {w:.4f}\textwidth-2\tabcolsep\relax}}" for a, w in zip(b["align"], ws))
            t = [r"\begin{table}[tbp]\centering\sffamily\fontsize{8pt}{9.6pt}\selectfont", rf"\caption{{{inline(b['caption'], 'tex')}}}\label{{tab:{b['key']}}}", rf"\begin{{tabular}}{{{spec}}}\toprule"]
            t.append(" & ".join(inline(h, "tex", keep_nl=True) for h in b["header"]) + r" \\ \midrule")
            for r in b["rows"]:
                if r == "-": t.append(r"\addlinespace[2pt]\cmidrule(lr){1-%d}" % n)
                elif isinstance(r, dict): t.append(rf"\multicolumn{{{n}}}{{l}}{{\textbf{{\textit{{{inline(r['span'], 'tex')}}}}}}} \\")
                else: t.append(" & ".join(inline(c, "tex", keep_nl=True) for c in r) + r" \\")
            t.append(r"\bottomrule\end{tabular}")
            if b["note"]: t.append(r"\par\vspace{3pt}\begin{minipage}{0.97\textwidth}\rmfamily\fontsize{8pt}{9.6pt}\selectfont " + inline(b["note"], "tex") + r"\end{minipage}")
            t.append(r"\end{table}"); o.append("\n".join(t))
        elif k == "appendix": o.append(r"\appendix")
        elif k == "pb": o.append(r"\clearpage")
        elif k == "references":
            o.append(r"\section*{References}\addcontentsline{toc}{section}{References}")
            o.append(rf"\begin{{thebibliography}}{{{len(CITE_ORDER)}}}\small")
            for kk in CITE_ORDER: o.append(rf"\bibitem{{{kk}}} " + inline(REFS[kk], "tex"))
            o.append(r"\end{thebibliography}")
    o.append(r"\end{document}")
    open(path, "w", encoding="ascii").write("\n\n".join(o) + "\n")


def lint_tex(path):
    s = open(path, encoding="ascii").read(); errs = []
    body = re.sub(r"(?<!\\)%.*", "", s)
    for env in re.findall(r"\\begin\{([a-z*]+)\}", body):
        if len(re.findall(r"\\begin\{%s\}" % re.escape(env), body)) != len(re.findall(r"\\end\{%s\}" % re.escape(env), body)): errs.append("unbalanced environment " + env)
    depth = 0
    for i, ch in enumerate(body):
        if ch == "{" and (i == 0 or body[i - 1] != "\\"): depth += 1
        elif ch == "}" and (i == 0 or body[i - 1] != "\\"): depth -= 1
        if depth < 0: errs.append("closing brace without opening near: " + body[max(0, i - 50):i + 10]); break
    if depth != 0 and not errs: errs.append(f"unbalanced braces ({depth})")
    labels = set(re.findall(r"\\label\{([^}]+)\}", body)); refs = set(re.findall(r"\\ref\{([^}]+)\}", body))
    errs += ["reference to missing label " + r for r in sorted(refs - labels)]
    bibs = set(re.findall(r"\\bibitem\{([^}]+)\}", body)); cites = set(c.strip() for m in re.findall(r"\\cite\{([^}]+)\}", body) for c in m.split(","))
    errs += ["citation without bibitem " + c for c in sorted(cites - bibs)]
    for f in re.findall(r"\\includegraphics\[[^\]]*\]\{([^}]+)\}", body):
        if not os.path.exists(os.path.join(HERE, f)): errs.append("missing figure file " + f)
    return errs


# ------------------------------------------------------------------------------------------------ Markdown
def build_md(path):
    o = [f"# {inline(META['title'], 'md')}", "", f"*Technical report · {META['date']}*", ""]
    for b in DOC:
        k = b["kind"]
        if k == "abstract": o += ["## Abstract", "", inline(b["text"], "md"), ""]
        elif k == "keywords": o += ["**Keywords:** " + inline("; ".join(b["words"]), "md"), ""]
        elif k == "contents":
            o += ["## Contents", ""]
            for h in DOC:
                if h["kind"] == "h" and h["level"] <= 2: o.append("  " * (h["level"] - 1) + f"- {(h['disp'] + ' ') if h['disp'] else ''}{inline(h['title'], 'md')}")
            o.append("")
        elif k == "nomen":
            o += ["## Nomenclature", ""]
            for head, rows in (("Symbols", b["symbols"]), ("Abbreviations", b["abbreviations"])):
                o += [f"### {head}", "", "| " + " | ".join("" for _ in rows[0]) + " |", "|" + "---|" * len(rows[0])]
                o += ["| " + " | ".join(inline(c, "md") for c in r) + " |" for r in rows] + [""]
        elif k == "h": o += ["#" * (b["level"] + 1) + " " + ((b["disp"] + " ") if b["disp"] else "") + inline(b["title"], "md"), ""]
        elif k == "p": o += [inline(b["text"], "md"), ""]
        elif k == "ul": o += ["- " + inline(x, "md") for x in b["items"]] + [""]
        elif k == "ol":
            if b.get("labels"): o += [f"- **{inline(l, 'md')}** {inline(x, 'md')}" for l, x in zip(b["labels"], b["items"])] + [""]
            else: o += [f"{i}. {inline(x, 'md')}" for i, x in enumerate(b["items"], 1)] + [""]
        elif k == "eq": o += ["$$", b["tex"] + r" \qquad (%d)" % b["num"], "$$", ""]
        elif k == "fig": o += [f"![Figure {b['num']}](figures/{b['file']})", "", f"**Figure {b['num']}.** {inline(b['caption'], 'md')}", ""]
        elif k == "tab":
            o += [f"**Table {b['num']}.** {inline(b['caption'], 'md')}", "", "| " + " | ".join(inline(h, "md", keep_nl=True) for h in b["header"]) + " |",
                  "|" + "|".join({"l": ":---", "r": "---:", "c": ":---:"}[a] for a in b["align"]) + "|"]
            for r in b["rows"]:
                if r == "-": continue
                if isinstance(r, dict): o.append("| " + f"***{inline(r['span'], 'md')}***" + " |" * len(b["header"]))
                else: o.append("| " + " | ".join(inline(c, "md", keep_nl=True) for c in r) + " |")
            o.append("")
            if b["note"]: o += [f"*{inline(b['note'], 'md')}*", ""]
        elif k == "references": o += ["## References", ""] + [f"[{cnum(kk)}] {inline(REFS[kk], 'md')}  " for kk in CITE_ORDER] + [""]
    open(path, "w", encoding="utf-8").write("\n".join(o))
