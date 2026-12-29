#!/usr/bin/env python3
"""Mostra uma demo como ela fica no telemóvel e no PC, e aponta problemas técnicos.

    python3 ferramentas/ver.py <slug>

Guarda as folhas em /tmp/ver/<slug>/ (cada folha junta vários ecrãs seguidos da página). Abre-as TODAS
e olha para elas com atenção: o que está feio só se vê a olhar. O mapa da Google pode aparecer vazio aqui.
"""
import functools
import http.server
import json
import os
import re
import sys
import threading

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

VERIFICA = r"""() => {
  const P = [], visivel = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && +s.opacity > .05; };
  const nome = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/)[0] : '');
  const L = document.documentElement.clientWidth;
  if (document.documentElement.scrollWidth > L + 1) {
    const f = [...document.querySelectorAll('body *')].filter(e => visivel(e) && e.getBoundingClientRect().right > L + 1).slice(0, 4).map(nome);
    P.push('desliza para o lado: ' + document.documentElement.scrollWidth + ' px em ' + L + ' (' + f.join(', ') + ')');
  }
  for (const i of document.images) {
    if (i.complete && !i.naturalWidth) P.push('imagem que não abre: ' + i.getAttribute('src'));
    if (!i.hasAttribute('alt')) P.push('imagem sem alt: ' + i.getAttribute('src'));
    if (i.naturalWidth && i.getBoundingClientRect().width > i.naturalWidth * 1.15) P.push('foto esticada para lá do tamanho dela: ' + i.getAttribute('src'));
  }
  const cor = s => { const m = (s.match(/[\d.]+/g) || []).map(Number); return m.length > 3 ? m : [...m, 1]; };
  const lum = c => { const f = c.slice(0, 3).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]; };
  const fraco = [], pequeno = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const vistos = new Set();
  while (w.nextNode()) {
    const t = w.currentNode.textContent.trim(), e = w.currentNode.parentElement;
    if (!t || !e || vistos.has(e) || /^(SCRIPT|STYLE|NOSCRIPT|TITLE)$/.test(e.tagName) || e.closest('svg') || !visivel(e)) continue;
    vistos.add(e);
    const s = getComputedStyle(e), tam = parseFloat(s.fontSize);
    if (tam < 12) pequeno.push('"' + t.slice(0, 28) + '" ' + tam + 'px');
    let b = e, fundo = null;
    while (b) { const q = getComputedStyle(b); if (q.backgroundImage !== 'none') break; const c = cor(q.backgroundColor); if (c[3] > .98) { fundo = c; break; } if (c[3] > .02) break; b = b.parentElement; }
    if (fundo && s.position !== 'fixed') {
      const c = cor(s.color); if (c[3] < .98) continue;
      const a = lum(c), d = lum(fundo), k = (Math.max(a, d) + .05) / (Math.min(a, d) + .05), grande = tam >= 24 || (tam >= 18.6 && +s.fontWeight >= 700);
      if (k < (grande ? 3 : 4.5)) fraco.push('"' + t.slice(0, 28) + '" ' + k.toFixed(1) + ':1');
    }
  }
  if (pequeno.length) P.push('letra com menos de 12px: ' + pequeno.slice(0, 5).join(' · '));
  if (fraco.length) P.push('pouco contraste: ' + fraco.slice(0, 6).join(' · '));
  if (L < 500) {
    const b = [...document.querySelectorAll('a[href],button,select,input')].filter(e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return visivel(e) && r.height < 40 && !(s.display === 'inline' && e.closest('p,li,dd,td,address,footer')); });
    if (b.length) P.push('botões baixos demais para o dedo: ' + b.slice(0, 5).map(e => '"' + e.textContent.trim().slice(0, 22) + '" ' + Math.round(e.getBoundingClientRect().height) + 'px').join(' · '));
  }
  return P;
}"""


def folha(ecras, colunas, largura, destino):
    ims = [Image.open(e).convert("RGB") for e in ecras]
    alto = round(ims[0].height * largura / ims[0].width)
    linhas = -(-len(ims) // colunas)
    o = Image.new("RGB", (min(colunas, len(ims)) * (largura + 14) + 14, linhas * (alto + 34) + 14), (120, 120, 128))
    d = ImageDraw.Draw(o)
    for i, m in enumerate(ims):
        x, y = 14 + i % colunas * (largura + 14), 14 + i // colunas * (alto + 34)
        o.paste(m.resize((largura, alto), Image.LANCZOS), (x, y))
        d.text((x + 4, y + alto + 4), os.path.basename(ecras[i])[:-4], fill=(255, 255, 255))
    o.save(destino)


def main(slug):
    pasta = os.path.join(RAIZ, slug)
    ficheiro = os.path.join(pasta, "index.html")
    if not os.path.isfile(ficheiro):
        sys.exit(f"Não encontro {slug}/index.html")
    saida = f"/tmp/ver/{slug}"
    os.makedirs(saida, exist_ok=True)

    class Mudo(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Mudo, directory=RAIZ))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_port}/{slug}/"
    problemas, folhas = [], []

    html = open(ficheiro, encoding="utf8").read()
    if "noindex" not in html:
        problemas.append("falta o <meta name=\"robots\" content=\"noindex\">")
    if "brotherscode.pro" not in html:
        problemas.append("falta o rodapé da Brothers Code")
    # imagem que aparece quando se manda o link numa mensagem
    og = dict(re.findall(r'<meta property="og:([\w:]+)" content="([^"]*)"', html))
    falta = ["og:" + k for k in ("title", "description", "url", "image", "image:width", "image:height", "image:alt") if not og.get(k)]
    if falta:
        problemas.append("imagem do link: falta " + ", ".join(falta))
    elif og["image"] != f"https://brotherscodepro.github.io/demos/{slug}/img/partilha.jpg":
        problemas.append("imagem do link: o og:image tem de ser o endereço completo de img/partilha.jpg desta demo")
    partilha = os.path.join(pasta, "img", "partilha.jpg")
    if not os.path.isfile(partilha):
        problemas.append("imagem do link: falta img/partilha.jpg (1200×630)")
    else:
        folhas.append(partilha)
        medida, tamanho = Image.open(partilha).size, os.path.getsize(partilha)
        if medida != (1200, 630):
            problemas.append(f"imagem do link: tem {medida[0]}×{medida[1]} e devia ter 1200×630")
        if tamanho > 200 * 1024:
            problemas.append(f"imagem do link: pesa {tamanho // 1024} KB (máximo 200 KB)")
    # a imagem do link não conta, porque a página não a carrega
    peso = sum(os.path.getsize(os.path.join(p, f)) for p, _, fs in os.walk(pasta) for f in fs if f != "partilha.jpg")
    if peso > 900_000:
        problemas.append(f"a página pesa {peso // 1024} KB (tenta ficar abaixo de 900 KB)")

    with sync_playwright() as p:
        b = p.chromium.launch()
        for nome, w, h, escala, movel in (("telemovel", 390, 844, 2, True), ("pc", 1440, 900, 1, False)):
            c = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=escala, is_mobile=movel, has_touch=movel, locale="pt-PT", timezone_id="Europe/Lisbon")
            g = c.new_page()
            g.on("pageerror", lambda e, n=nome: problemas.append(f"{n}: erro de JavaScript: {e}"))
            g.on("requestfailed", lambda r, n=nome: None if "google.com/maps" in r.url or "maps.g" in r.url else problemas.append(f"{n}: não carregou {r.url[:110]}"))
            g.goto(url, wait_until="load")
            g.evaluate("document.fonts.ready")
            g.wait_for_timeout(900)
            ecras = []

            def tira(rotulo):
                f = f"{saida}/{nome}-{rotulo}.png"
                g.screenshot(path=f)
                ecras.append(f)

            tira("topo-1s")
            g.wait_for_timeout(2600)
            tira("topo-4s")  # para se ver o movimento
            total = g.evaluate("document.documentElement.scrollHeight")
            y, n = h - 90, 1
            while y < total - 90 and n < 15:
                g.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})")
                g.wait_for_timeout(850)
                tira(f"{n:02d}")
                y += h - 90
                n += 1
            for x in g.evaluate(VERIFICA):
                problemas.append(f"{nome}: {x}")
            passo = 4 if movel else 2
            for i in range(0, len(ecras), passo * (1 if movel else 2)):
                f = f"{saida}/folha-{nome}-{i // (passo * (1 if movel else 2)) + 1}.png"
                folha(ecras[i:i + passo * (1 if movel else 2)], passo, 440 if movel else 940, f)
                folhas.append(f)
            c.close()
        # telemóvel estreito: só para ver se alguma coisa sai do ecrã
        c = b.new_context(viewport={"width": 340, "height": 700}, is_mobile=True)
        g = c.new_page()
        g.goto(url, wait_until="load")
        g.wait_for_timeout(500)
        larg = g.evaluate("document.documentElement.scrollWidth")
        if larg > 341:
            problemas.append(f"telemóvel estreito (340 px): desliza para o lado ({larg} px)")
        b.close()

    print("Folhas para abrir e ver:")
    for f in folhas:
        print("  " + f)
    print(f"Peso da página: {peso // 1024} KB")
    if problemas:
        print("Problemas a resolver:")
        for x in dict.fromkeys(problemas):
            print("  - " + x)
    else:
        print("Sem problemas técnicos. Agora olha para as folhas.")
    json.dump({"folhas": folhas, "problemas": problemas}, open(f"{saida}/resultado.json", "w"), ensure_ascii=False)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1].strip("/"))
