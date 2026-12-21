#!/usr/bin/env python3
"""Gera index.html da vitrine OFF Oferta Relampago a partir de ofertas.json.
Mantem so os ultimos 3 dias (a partir da data mais recente do JSON).
Uso: python3 gerar_vitrine.py  (na raiz do repo)"""
import json, html, os
from datetime import date, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__))
DIAS_SEMANA = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira",
               "sexta-feira", "sábado", "domingo"]

with open(os.path.join(AQUI, "ofertas.json"), encoding="utf-8") as f:
    ofertas = json.load(f)

ofertas = [o for o in ofertas if o.get("link")]
ofertas.sort(key=lambda o: (o["data"], o["hora"]), reverse=True)
if ofertas:
    ultima = date.fromisoformat(ofertas[0]["data"])
    corte = ultima - timedelta(days=2)
    ofertas = [o for o in ofertas if date.fromisoformat(o["data"]) >= corte]

def banner(data_iso, hoje):
    d = date.fromisoformat(data_iso)
    rotulo = f"{DIAS_SEMANA[d.weekday()]}, {d.strftime('%d/%m')}"
    if data_iso == hoje:
        return f"⚡ Ofertas de hoje — {rotulo}"
    return f"Ofertas de {rotulo}"

def card(o, destaque=False):
    img = o.get("imagem") or ""
    foto = f'<img src="{html.escape(img)}" alt="{html.escape(o["produto"])}" loading="lazy">' if img else ""
    selo = '<span class="selo">Oferta de agora ⚡</span>' if destaque else ""
    de = f'<span class="de">De {html.escape(o["preco_de"])}</span>' if o.get("preco_de") else ""
    desc = f'<span class="desc">{html.escape(o["desconto"])}</span>' if o.get("desconto") else ""
    return f"""<a class="card{' destaque' if destaque else ''}" href="{html.escape(o['link'])}" target="_blank" rel="noopener sponsored">
  {foto}
  <div class="info">
    {selo}
    <h3>{html.escape(o['produto'])}</h3>
    <p class="precos">{de} <strong>por {html.escape(o['preco_por'])}</strong> {desc}</p>
    <span class="botao">Ver a oferta</span>
  </div>
</a>"""

hoje = ofertas[0]["data"] if ofertas else ""
partes, dia_atual = [], None
for i, o in enumerate(ofertas):
    if o["data"] != dia_atual:
        dia_atual = o["data"]
        partes.append(f'<h2 class="banner">{banner(dia_atual, hoje)}</h2>')
    partes.append(card(o, destaque=(i == 0)))

pagina = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>OFF Oferta Relâmpago ⚡</title>
<meta name="description" content="Achadinhos com desconto de verdade. Oferta relâmpago, das 7h às 21h.">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ background: #14100a; color: #fff8ec; font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
  header {{ text-align: center; padding: 28px 16px 8px; }}
  header h1 {{ font-size: 1.9rem; color: #ffc400; letter-spacing: .5px; }}
  header p {{ color: #ffd97a; margin-top: 6px; font-size: 1.02rem; }}
  main {{ max-width: 560px; margin: 0 auto; padding: 8px 14px 24px; }}
  .banner {{ margin: 26px 2px 12px; font-size: 1.12rem; color: #ffb300;
             border-left: 5px solid #ff6d00; padding-left: 10px; }}
  .card {{ display: flex; gap: 14px; background: #211a10; border: 1px solid #3a2d16;
           border-radius: 16px; padding: 12px; margin-bottom: 12px;
           text-decoration: none; color: inherit; }}
  .card.destaque {{ border-color: #ffc400; box-shadow: 0 0 0 1px #ffc400, 0 6px 22px rgba(255,150,0,.25); }}
  .card img {{ width: 104px; height: 104px; object-fit: cover; border-radius: 12px; flex: none; background:#2c2214; }}
  .info {{ display: flex; flex-direction: column; gap: 5px; min-width: 0; }}
  .selo {{ align-self: flex-start; background: linear-gradient(90deg,#ff6d00,#ffc400);
           color: #1a1206; font-weight: 800; font-size: .78rem; padding: 3px 10px; border-radius: 999px; }}
  .info h3 {{ font-size: 1rem; line-height: 1.3; }}
  .precos {{ font-size: .95rem; color: #ffe9bd; }}
  .precos .de {{ color: #b8a888; text-decoration: line-through; }}
  .precos strong {{ color: #ffc400; font-size: 1.12rem; }}
  .desc {{ background: #ff3d00; color: #fff; font-weight: 700; font-size: .8rem;
           padding: 2px 8px; border-radius: 999px; white-space: nowrap; }}
  .botao {{ align-self: flex-start; margin-top: auto; background: linear-gradient(90deg,#ff6d00,#ffc400);
            color: #1a1206; font-weight: 800; padding: 8px 16px; border-radius: 999px; font-size: .92rem; }}
  footer {{ text-align: center; color: #a08c66; font-size: .85rem; padding: 10px 18px 34px; line-height: 1.6; }}
</style>
</head>
<body>
<header>
  <h1>⚡ OFF Oferta Relâmpago</h1>
  <p>Oferta relâmpago, das 7h às 21h</p>
  <p>🛒 Achadinhos com desconto de verdade</p>
</header>
<main>
{chr(10).join(partes)}
</main>
<footer>
  <p>Preços e descontos conferidos na hora da postagem e podem mudar na loja. Confira o valor final antes de comprar.</p>
  <p>#publi · Links de afiliado: comprando por aqui você ajuda o perfil sem pagar nada a mais.</p>
</footer>
</body>
</html>
"""

with open(os.path.join(AQUI, "index.html"), "w", encoding="utf-8") as f:
    f.write(pagina)
print(f"index.html gerado com {len(ofertas)} ofertas")
