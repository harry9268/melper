# -*- coding: utf-8 -*-
"""
Muestra de la web de Melper Distribuciones.
Genera index.html y una ficha por producto a partir de la lista PRODUCTOS.
Uso:  python build.py
En la web final, PRODUCTOS se rellena automáticamente desde los catálogos PDF.
"""
import html, os, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
WA = "34699648163"
EMAIL = "melper.distribuciones@gmail.com"
TEL = "699 64 81 63"

PRODUCTOS = [
    {
        "slug": "hidrolimpiadora-stark-st-150-7",
        "nombre": "Hidrolimpiadora STARK ST 150/7",
        "corto": "ST 150/7",
        "marca": "STARK",
        "linea": "Hidrolimpiadoras",
        "cat": "Eléctricas de agua fría · Doméstica",
        "sectores": ["Doméstico", "Automoción"],
        "img": "img/hidrolimpiadora-st-150-7.webp",
        "resumen": "Hidrolimpiadora eléctrica monofásica de agua fría para uso doméstico: compacta, ergonómica y fácil de transportar.",
        "destacados": [("Presión", "150 bar"), ("Caudal", "7 l/min"), ("Potencia", "3 kW")],
        "secciones": [
            ("Usos", ["Limpieza de patios y entradas", "Limpieza de paredes y mobiliario exterior",
                      "Limpieza de vehículos", "Superficies duras o resistentes al agua"]),
            ("Características", ["Motor monofásico", "Bomba con culata de latón para una mayor durabilidad",
                                 "Caudal optimizado para reducir el consumo de agua",
                                 "Incluye varias boquillas para ajustar el chorro según la superficie",
                                 "Diseño compacto y ligero, fácil de transportar y guardar"]),
        ],
        "specs": [("Alimentación", "1 Ph / 230 V / 50 Hz"), ("Potencia", "3 kW"), ("Presión", "150 bar"),
                  ("Caudal", "7 l/min · 420 l/h"), ("Velocidad bomba", "2800 rpm"), ("Medidas", "440 × 430 × 1002 mm"),
                  ("Peso", "26 kg"), ("Aceite bomba", "10W40 · 0,4 L"), ("Conexión de entrada", "3/4\""),
                  ("Lanza", "400 mm"), ("Manguera", "8 m")],
        "tabla": ("Equipo de serie", ["Descripción", "Referencia"], [
            ("Manguera", "ST150/7-19"), ("Pistola", "ST150/7-18"), ("Boquilla turbo", "ST150/7-10"),
            ("Boquilla acoplamiento rápido 0°", "00040B"), ("Boquilla acoplamiento rápido 15°", "15040"),
            ("Boquilla acoplamiento rápido 25°", "25040"), ("Boquilla acoplamiento rápido 40°", "40040"),
            ("Boquilla de jabón", "60400"), ("Filtro de entrada de agua", "SGHFILTRO")]),
    },
    {
        "slug": "limpia-llantas-stark-vill",
        "nombre": "Limpia llantas STARK VILL",
        "corto": "Limpia llantas",
        "marca": "STARK VILL",
        "linea": "Químicos de limpieza",
        "cat": "Automoción · Limpieza exterior",
        "sectores": ["Automoción", "Industrial"],
        "img": "img/limpia-llantas-spray.webp",
        "img2": "img/limpia-llantas-5l.webp",
        "resumen": "Limpieza en profundidad de todo tipo de llantas: hierro, aluminio, aleaciones y tapacubos de plástico. Espuma controlada con inhibidores de corrosión.",
        "destacados": [("Formatos", "1 L y 5 L"), ("Actuación", "2-3 min"), ("Fabricación", "propia")],
        "secciones": [
            ("Descripción", ["Fórmula de espuma controlada que incorpora inhibidores de corrosión para proteger las superficies durante el lavado",
                             "Apto para llantas de hierro, aluminio, aleaciones y tapacubos de plástico",
                             "Usar con precaución sobre metales ligeros y coloreados (aluminio, estaño, bronce o latón). No usar en aluminio vivo"]),
            ("Modo de uso", ["Pulverizar directamente sobre la superficie a limpiar",
                             "Dejar actuar entre 2 y 3 minutos y aclarar con agua a presión",
                             "Con mucha suciedad, frotar antes del aclarado con una bayeta o cepillo",
                             "No aplicar sobre superficies calientes"]),
        ],
        "specs": [],
        "tabla": ("Formatos disponibles", ["Referencia", "Formato", "Unidades por caja"], [
            ("00039", "1 L", "9"), ("00104", "5 L", "4")]),
    },
    {
        "slug": "motosierra-sportgarden-sg-m-2511s",
        "nombre": "Motosierra SportGarden SG-M 2511S",
        "corto": "SG-M 2511S",
        "marca": "SportGarden",
        "linea": "Forestal",
        "cat": "Motosierras de gasolina",
        "sectores": ["Forestal", "Agrícola", "Jardín"],
        "img": "img/motosierra-sg-m-2511s.webp",
        "resumen": "Motosierra de poda de gasolina, ligera (2,5 kg) y con sistema antivibración y arranque fácil. Espada carving de 12\".",
        "destacados": [("Cilindrada", "25 cc"), ("Espada", "30 cm / 12\""), ("Peso", "2,5 kg")],
        "secciones": [("Características", ["Sistema antivibración", "Arranque fácil", "Motor de gasolina de 2 tiempos"])],
        "specs": [("Motor", "Gasolina · 2 tiempos"), ("Cilindrada", "25 cc"), ("Potencia", "0,9 kW / 9000 rpm"),
                  ("Largo de espada", "Carving 30,48 cm / 12\""), ("Galga", "1/4\" · 0,43"), ("Eslabones", "64"),
                  ("Depósito combustible", "190 ml"), ("Depósito aceite", "140 ml"), ("Peso", "2,5 kg")],
        "tabla": None,
    },
    {
        "slug": "desbrozadora-sportgarden-4t-43",
        "nombre": "Desbrozadora SportGarden 4T 43",
        "corto": "Desbrozadora 4T 43",
        "marca": "SportGarden",
        "linea": "Jardín",
        "cat": "Desbrozadoras de gasolina",
        "sectores": ["Jardín", "Agrícola"],
        "img": "img/desbrozadora-4t-43.webp",
        "resumen": "Desbrozadora con motor de gasolina de 4 tiempos y 42,5 cc. Se entrega con disco, cabezal de hilo y arnés.",
        "destacados": [("Motor", "4 tiempos"), ("Cilindrada", "42,5 cc"), ("Peso", "9,5 kg")],
        "secciones": [("Equipamiento incluido", ["Disco", "Cabezal de hilo", "Arnés"])],
        "specs": [("Motor", "Gasolina · 4 tiempos (TT-142F)"), ("Cilindrada", "42,5 cc"), ("Potencia", "1,56 kW / 7500 rpm"),
                  ("Depósito gasolina", "550 ml"), ("Ø barra", "28 mm"), ("Peso", "9,5 kg"),
                  ("Embalaje", "1850 × 280 × 250 mm")],
        "tabla": None,
    },
]

LINEAS = [
    ("Químicos de limpieza", "STARK VILL", "Automoción, náutica, agropecuaria, industrial y doméstica. Fabricación propia.",
     "img/automocion.webp", "+30 productos", "limpia-llantas-stark-vill"),
    ("Hidrolimpiadoras", "STARK", "Eléctricas, de gasolina, diésel y fuerza tractor. Agua fría y caliente.",
     "img/hidrolimpiadora-st-150-7.webp", "+50 modelos", "hidrolimpiadora-stark-st-150-7"),
    ("Jardín, forestal y huerta", "SportGarden", "Motosierras, desbrozadoras, cortacéspedes, biotrituradores, motoazadas…",
     "img/motosierra-sg-m-2511s.webp", "+80 máquinas", "motosierra-sportgarden-sg-m-2511s"),
]
SECTORES = ["Automoción", "Agrícola", "Forestal", "Jardín", "Náutico", "Industrial", "Doméstico"]

e = html.escape


def wa(msg):
    return f"https://wa.me/{WA}?text={urllib.parse.quote(msg)}"


ICON_WA = ('<svg viewBox="0 0 24 24" aria-hidden="true" width="20" height="20"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.6 11.6 0 0 0 4.4 3.9c1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.5-.3Z"/></svg>')


def head(title, desc):
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<div class="demo-bar">Muestra de diseño para Melper Distribuciones · contenido provisional</div>
<header class="top">
  <div class="wrap top-in">
    <a class="logo" href="index.html"><span class="logo-mark">M</span><span><strong>MELPER</strong><small>Distribuciones</small></span></a>
    <nav class="nav" aria-label="Principal">
      <a href="index.html#lineas">Productos</a>
      <a href="index.html#sectores">Sectores</a>
      <a href="index.html#recambios">Recambios</a>
      <a href="index.html#contacto">Contacto</a>
    </nav>
    <a class="btn btn-wa btn-sm" href="{wa('Hola Melper, quería hacer una consulta.')}" target="_blank" rel="noopener">{ICON_WA}<span>WhatsApp</span></a>
  </div>
</header>
"""


FOOT = f"""
<footer class="foot" id="contacto">
  <div class="wrap foot-in">
    <div>
      <a class="logo logo-light" href="index.html"><span class="logo-mark">M</span><span><strong>MELPER</strong><small>Distribuciones</small></span></a>
      <p>Venta y distribución de químicos industriales y domésticos y de maquinaria agrícola, forestal y de jardín para toda Canarias.</p>
      <p class="badge-off">Distribuidor oficial STARK en Canarias</p>
    </div>
    <div>
      <h3>Contacto</h3>
      <ul>
        <li><a href="{wa('Hola Melper, quería hacer una consulta.')}" target="_blank" rel="noopener">WhatsApp {TEL}</a></li>
        <li><a href="tel:+34699648163">Teléfono {TEL}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      </ul>
    </div>
    <div>
      <h3>Productos</h3>
      <ul>
        <li><a href="index.html#lineas">Químicos de limpieza</a></li>
        <li><a href="index.html#lineas">Hidrolimpiadoras</a></li>
        <li><a href="index.html#lineas">Jardín, forestal y huerta</a></li>
        <li><a href="index.html#recambios">Recambios</a></li>
      </ul>
    </div>
  </div>
  <p class="wrap copy">© 2026 Melper Distribuciones · Envíos a todas las islas</p>
</footer>
<a class="wa-float" href="{wa('Hola Melper, quería hacer una consulta.')}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp">{ICON_WA}</a>
<script src="app.js" defer></script>
</body>
</html>
"""


def search_text(p):
    parts = [p["nombre"], p["cat"], p["linea"], p["marca"], " ".join(p["sectores"])]
    parts += [v for _, v in p["destacados"]] + [v for _, v in p["specs"]]
    if p["tabla"]:
        parts += [" ".join(r) for r in p["tabla"][2]]
    return " ".join(parts).lower()


def card(p):
    tags = "".join(f"<li>{e(s)}</li>" for s in p["sectores"])
    return f"""<a class="pcard" href="{p['slug']}.html" data-search="{e(search_text(p))}">
  <div class="pcard-img"><img src="{p['img']}" alt="{e(p['nombre'])}" loading="lazy"></div>
  <div class="pcard-body">
    <p class="pcard-brand">{e(p['marca'])} · {e(p['linea'])}</p>
    <h3>{e(p['nombre'])}</h3>
    <p class="pcard-cat">{e(p['cat'])}</p>
    <ul class="tags">{tags}</ul>
    <span class="pcard-more">Ver ficha →</span>
  </div>
</a>"""


def index():
    lineas = "".join(f"""<a class="line" href="{slug}.html">
  <div class="line-img"><img src="{img}" alt="" loading="lazy"></div>
  <div class="line-body"><p class="line-brand">{e(marca)}</p><h3>{e(t)}</h3><p>{e(d)}</p><span class="line-count">{e(n)}</span></div>
</a>""" for t, marca, d, img, n, slug in LINEAS)
    sect = "".join(f'<button type="button" class="chip" data-sector="{e(s)}">{e(s)}</button>' for s in SECTORES)
    cards = "\n".join(card(p) for p in PRODUCTOS)
    out = head("Melper Distribuciones · Químicos y maquinaria profesional en Canarias",
               "Distribuidor oficial STARK en Canarias: químicos de limpieza, hidrolimpiadoras y maquinaria de jardín, forestal y huerta. Envíos a todas las islas.")
    out += f"""<main>
<section class="hero">
  <div class="wrap hero-in">
    <p class="eyebrow"><span class="dot"></span>Distribuidor oficial STARK en Canarias</p>
    <h1>Químicos y maquinaria profesional, <em>para toda Canarias</em></h1>
    <p class="lead">Productos de limpieza, hidrolimpiadoras y maquinaria de jardín, forestal y huerta. Te asesoramos y te lo enviamos a cualquier isla.</p>
    <form class="search" role="search" action="#productos">
      <label for="q" class="sr">Buscar producto</label>
      <input id="q" type="search" placeholder="Busca un producto, modelo o referencia…" autocomplete="off">
      <button class="btn btn-primary" type="submit">Buscar</button>
    </form>
    <ul class="hero-facts"><li><strong>+200</strong> productos</li><li><strong>3</strong> líneas</li><li><strong>7</strong> islas</li></ul>
  </div>
</section>

<section class="section" id="lineas">
  <div class="wrap">
    <h2>Nuestras líneas de producto</h2>
    <div class="lines">{lineas}</div>
  </div>
</section>

<section class="section section-alt" id="sectores">
  <div class="wrap">
    <h2 id="productos">Productos por sector</h2>
    <p class="sub">Filtra por sector o usa el buscador. En la web final estarán todos los productos de los tres catálogos.</p>
    <div class="chips"><button type="button" class="chip is-on" data-sector="">Todos</button>{sect}</div>
    <div class="grid" id="grid">
{cards}
    </div>
    <p class="empty" id="empty" hidden>No hay productos con ese filtro en la muestra. En la web final aparecerán todos.</p>
  </div>
</section>

<section class="section" id="recambios">
  <div class="wrap rec">
    <div>
      <h2>¿Buscas un recambio?</h2>
      <p class="sub">Dinos la referencia o el modelo de tu máquina y te respondemos con disponibilidad y precio. Recambios para hidrolimpiadoras STARK y maquinaria SportGarden: motores, baterías, cabezales, boquillas, válvulas…</p>
      <ul class="checks"><li>Respuesta rápida por WhatsApp</li><li>Envío a todas las islas</li><li>Te ayudamos a identificar la pieza</li></ul>
    </div>
    <form class="rec-form" id="rec-form">
      <label>Referencia o pieza<input name="ref" required placeholder="Ej.: ST150/7B-24 o válvula de retención"></label>
      <label>Modelo de la máquina<input name="modelo" placeholder="Ej.: STARK ST 150/7"></label>
      <div class="row2">
        <label>Tu nombre<input name="nombre" required placeholder="Nombre o empresa"></label>
        <label>Isla<select name="isla"><option>Tenerife</option><option>Gran Canaria</option><option>Lanzarote</option><option>Fuerteventura</option><option>La Palma</option><option>La Gomera</option><option>El Hierro</option></select></label>
      </div>
      <button class="btn btn-wa" type="submit">{ICON_WA}<span>Consultar recambio por WhatsApp</span></button>
    </form>
  </div>
</section>

<section class="section section-dark">
  <div class="wrap why">
    <div><h3>Distribuidor oficial</h3><p>Producto original STARK con garantía y la documentación técnica de cada modelo.</p></div>
    <div><h3>Toda Canarias</h3><p>Servimos a profesionales y particulares en las siete islas.</p></div>
    <div><h3>Asesoramiento</h3><p>Te ayudamos a elegir la máquina o el químico adecuado para tu trabajo.</p></div>
  </div>
</section>
</main>
"""
    return out + FOOT


def ficha(p):
    msg = f"Hola Melper, quería precio y disponibilidad de: {p['nombre']}."
    dest = "".join(f"<div><span>{e(k)}</span><strong>{e(v)}</strong></div>" for k, v in p["destacados"])
    secs = "".join(f"<h2>{e(t)}</h2><ul class='checks'>" + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"
                   for t, items in p["secciones"])
    specs = ""
    if p["specs"]:
        specs = "<h2>Características técnicas</h2><table class='specs'>" + "".join(
            f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in p["specs"]) + "</table>"
    tabla = ""
    if p["tabla"]:
        t, cols, rows = p["tabla"]
        tabla = (f"<h2>{e(t)}</h2><div class='tbl-wrap'><table class='specs specs-cols'><thead><tr>" +
                 "".join(f"<th>{e(c)}</th>" for c in cols) + "</tr></thead><tbody>" +
                 "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")
    img2 = f'<img class="thumb" src="{p["img2"]}" alt="{e(p["nombre"])} garrafa 5 L">' if p.get("img2") else ""
    rel = "\n".join(card(x) for x in PRODUCTOS if x is not p)
    tags = "".join(f"<li>{e(s)}</li>" for s in p["sectores"])
    out = head(f"{p['nombre']} · Melper Distribuciones Canarias", p["resumen"])
    out += f"""<main>
<div class="wrap crumbs"><a href="index.html">Inicio</a> / <a href="index.html#lineas">{e(p['linea'])}</a> / <span>{e(p['corto'])}</span></div>
<section class="wrap product">
  <div class="gallery"><div class="gallery-main"><img src="{p['img']}" alt="{e(p['nombre'])}"></div>{img2}</div>
  <div class="pinfo">
    <p class="pcard-brand">{e(p['marca'])} · {e(p['cat'])}</p>
    <h1>{e(p['nombre'])}</h1>
    <p class="lead">{e(p['resumen'])}</p>
    <div class="dest">{dest}</div>
    <ul class="tags">{tags}</ul>
    <a class="btn btn-wa btn-lg" href="{wa(msg)}" target="_blank" rel="noopener">{ICON_WA}<span>Pedir precio por WhatsApp</span></a>
    <p class="note">Te respondemos con precio, disponibilidad y plazo de envío a tu isla.</p>
  </div>
</section>
<section class="wrap pdetail">
  <div class="prose">{secs}{specs}{tabla}</div>
  <aside class="side">
    <h3>¿Dudas con este producto?</h3>
    <p>Te asesoramos sin compromiso para que elijas el modelo adecuado.</p>
    <a class="btn btn-wa" href="{wa(msg)}" target="_blank" rel="noopener">{ICON_WA}<span>Escribir por WhatsApp</span></a>
    <a class="btn btn-ghost" href="tel:+34699648163">Llamar · {TEL}</a>
  </aside>
</section>
<section class="section section-alt">
  <div class="wrap"><h2>Otros productos</h2><div class="grid">{rel}</div></div>
</section>
</main>
"""
    return out + FOOT


def main():
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(index())
    for p in PRODUCTOS:
        open(os.path.join(HERE, p["slug"] + ".html"), "w", encoding="utf-8").write(ficha(p))
    print("OK:", 1 + len(PRODUCTOS), "páginas")


if __name__ == "__main__":
    main()
