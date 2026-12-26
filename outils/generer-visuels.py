import base64
import html
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "assets" / "profil"
LOGO = RACINE / "assets" / "profil" / "logo-minta-horizontal.webp"

SERIF = "Georgia, 'Noto Serif', 'Times New Roman', serif"
SANS = "'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, 'Roboto Mono', 'DejaVu Sans Mono', monospace"

FOND = "#07090f"
CARTE = "#0d121c"
BORD = "#1c2433"
TEXTE = "#e8ecf3"
DOUX = "#8a94a8"
CYAN = "#00e5ff"
OR = "#ffb700"
ORANGE = "#e8953a"
TEAL = "#3fa3a9"
VERT = "#25d366"
ROSE = "#f472b6"
VIOLET = "#a78bfa"
BLEU = "#60a5fa"

MALI = ("#14b53a", "#fcd116", "#ce1126")

ICONES = {
    "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    "micro": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M8.5 21h7"/>',
    "agents": '<circle cx="12" cy="6" r="2.6"/><circle cx="5.5" cy="17" r="2.6"/><circle cx="18.5" cy="17" r="2.6"/><path d="M10.7 8.2 6.8 14.8M13.3 8.2l3.9 6.6M8.1 17h7.8"/>',
    "whatsapp": '<path d="M4.5 20l1.2-4.1A8.2 8.2 0 1 1 8.6 18.8z"/><path d="M9.2 8.4c.3 2.9 2.6 5.5 6 6.3l1.1-1.6-2-1-.9.8a5 5 0 0 1-2.4-2.4l.8-.9-1-2z"/>',
    "site": '<rect x="3" y="4.5" width="18" height="15" rx="2"/><path d="M3 9h18M6.5 6.8h.01M9 6.8h.01M7 13h6M7 16h4M15.5 12.5h2.5v4h-2.5z"/>',
    "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 15h6M9 18h4"/>',
    "puce": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9.5 9.5h5v5h-5zM9 2.5V6M15 2.5V6M9 18v3.5M15 18v3.5M2.5 9H6M2.5 15H6M18 9h3.5M18 15h3.5"/>',
    "modeles": '<path d="M12 3 3 7.5 12 12l9-4.5z"/><path d="M3 12l9 4.5 9-4.5M3 16.5 12 21l9-4.5"/>',
    "globe": '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.6 2.4 3.8 5.2 3.8 8.5s-1.2 6.1-3.8 8.5c-2.6-2.4-3.8-5.2-3.8-8.5S9.4 5.9 12 3.5z"/>',
    "academie": '<path d="M2.5 9 12 4.5 21.5 9 12 13.5z"/><path d="M6.5 11v5c1.5 1.6 3.4 2.4 5.5 2.4s4-.8 5.5-2.4v-5M21.5 9v5.5"/>',
    "onde": '<path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 10.5v3"/>',
    "affiliation": '<circle cx="8" cy="8" r="3"/><circle cx="17" cy="15.5" r="3"/><path d="M5 20c0-2.6 1.4-4.4 3-5M10.6 9.6l3.9 4.3M14 5.5h5.5V11"/>',
    "bouclier": '<path d="M12 3 4.5 6v5.5c0 4.6 3.1 8.2 7.5 9.5 4.4-1.3 7.5-4.9 7.5-9.5V6z"/><path d="m8.8 12 2.3 2.3 4.3-4.6"/>',
    "cle": '<circle cx="8" cy="15" r="4"/><path d="M10.9 12.1 19 4M15.5 7.5l2.5 2.5M17.5 5.5 20 8"/>',
    "loupe": '<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5.5 5.5M8 10.5h5M10.5 8v5"/>',
    "serveur": '<rect x="4" y="3.5" width="16" height="7" rx="1.6"/><rect x="4" y="13.5" width="16" height="7" rx="1.6"/><path d="M7.5 7h.01M7.5 17h.01M11 7h5.5M11 17h5.5"/>',
    "fusee": '<path d="M12 3c3.5 2 5 5.6 4.5 10.5l-2 2.5h-5l-2-2.5C7 8.6 8.5 5 12 3z"/><circle cx="12" cy="9.5" r="1.6"/><path d="M9.5 16l-2.5 4M14.5 16l2.5 4M12 16v5"/>',
}


def esc(t):
    return html.escape(t, quote=True)


def svg(w, h, corps, defs="", style=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
        f"<style>{style}</style><defs>{defs}</defs>{corps}</svg>\n"
    )


def barres(x, y, couleur, n=7, largeur=5, ecart=4, hmax=26, anim=True, cle="b"):
    hauteurs = [0.35, 0.7, 0.5, 1.0, 0.6, 0.85, 0.4, 0.75, 0.55, 0.9, 0.45, 0.65]
    out = []
    for i in range(n):
        h = hmax * hauteurs[i % len(hauteurs)]
        cls = f' class="{cle}" style="animation-delay:-{(i * 0.17) % 1.2:.2f}s"' if anim else ""
        out.append(
            f'<rect{cls} x="{x + i * (largeur + ecart)}" y="{y - h:.1f}" width="{largeur}" height="{h:.1f}" rx="1.5" fill="{couleur}" opacity="{0.55 + 0.45 * hauteurs[i % len(hauteurs)]:.2f}"/>'
        )
    return "".join(out)


STYLE_BARRES = (
    ".b{transform-box:fill-box;transform-origin:50% 100%;animation:p 1.2s ease-in-out infinite}"
    "@keyframes p{0%,100%{transform:scaleY(.45)}50%{transform:scaleY(1)}}"
    "@media (prefers-reduced-motion:reduce){.b{animation:none}}"
)


def icone(x, y, nom, couleur, taille=60):
    s = taille / 24 * 0.62
    d = (taille - 24 * s) / 2
    return (
        f'<rect x="{x}" y="{y}" width="{taille}" height="{taille}" rx="14" fill="{couleur}" fill-opacity="0.12" stroke="{couleur}" stroke-opacity="0.35"/>'
        f'<g transform="translate({x + d:.2f} {y + d:.2f}) scale({s:.3f})" fill="none" stroke="{couleur}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONES[nom]}</g>'
    )


def carte(nom, titre, lignes, couleur, ic, extra="", badge=None, w=560, h=300):
    defs = (
        f'<radialGradient id="g" cx="0.15" cy="0" r="1"><stop offset="0" stop-color="{couleur}" stop-opacity="0.16"/>'
        f'<stop offset="0.6" stop-color="{couleur}" stop-opacity="0"/></radialGradient>'
    )
    corps = [
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="22" fill="{CARTE}" stroke="{BORD}" stroke-width="2"/>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="22" fill="url(#g)"/>',
        icone(32, 32, ic, couleur),
        f'<text x="32" y="138" font-family="{MONO}" font-size="25" font-weight="700" letter-spacing="1.5" fill="{TEXTE}">{esc(titre)}</text>',
    ]
    if badge:
        bw = 18 + len(badge) * 13
        corps.append(
            f'<rect x="{w - 32 - bw}" y="44" width="{bw}" height="36" rx="18" fill="{couleur}" fill-opacity="0.14" stroke="{couleur}" stroke-opacity="0.5"/>'
            f'<text x="{w - 32 - bw / 2}" y="68" text-anchor="middle" font-family="{MONO}" font-size="19" font-weight="700" fill="{couleur}">{esc(badge)}</text>'
        )
    for i, l in enumerate(lignes):
        corps.append(
            f'<text x="32" y="{184 + i * 34}" font-family="{SANS}" font-size="24" fill="{DOUX}">{esc(l)}</text>'
        )
    corps.append(barres(w - 120, h - 30, couleur, n=9, largeur=6, ecart=4, hmax=30))
    corps.append(extra)
    (SORTIE / f"{nom}.svg").write_text(svg(w, h, "".join(corps), defs, STYLE_BARRES), encoding="utf-8")


def banniere():
    w, h = 1280, 520
    logo = base64.b64encode(LOGO.read_bytes()).decode()
    defs = (
        '<radialGradient id="a" cx="0.82" cy="0.1" r="0.75"><stop offset="0" stop-color="#7a3b1c" stop-opacity="0.55"/><stop offset="1" stop-color="#7a3b1c" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="c" cx="0.05" cy="1" r="0.7"><stop offset="0" stop-color="#0b4a57" stop-opacity="0.6"/><stop offset="1" stop-color="#0b4a57" stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="{OR}"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>'
        '<pattern id="q" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0v32" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>'
    )
    style = STYLE_BARRES + (
        ".k{animation:k 1.1s steps(1) infinite}@keyframes k{50%{opacity:0}}"
        ".o{transform-box:fill-box;transform-origin:center;animation:o 3s ease-in-out infinite}"
        "@keyframes o{0%,100%{transform:scale(.92);opacity:.55}50%{transform:scale(1.08);opacity:1}}"
    )
    tiers = w / 3
    corps = [
        f'<rect width="{w}" height="{h}" rx="26" fill="{FOND}"/>',
        f'<rect width="{w}" height="{h}" rx="26" fill="url(#q)"/>',
        f'<rect width="{w}" height="{h}" rx="26" fill="url(#a)"/>',
        f'<rect width="{w}" height="{h}" rx="26" fill="url(#c)"/>',
        f'<clipPath id="r"><rect width="{w}" height="{h}" rx="26"/></clipPath>',
        f'<g clip-path="url(#r)">'
        + "".join(f'<rect x="{i * tiers}" width="{tiers + 1}" height="6" fill="{c}"/>' for i, c in enumerate(MALI))
        + "</g>",
        f'<image x="56" y="46" width="301" height="50" href="data:image/webp;base64,{logo}"/>',
        barres(56, 160, OR, n=6, largeur=5, ecart=4, hmax=22),
        f'<text x="118" y="158" font-family="{MONO}" font-size="17" letter-spacing="4" fill="{DOUX}">I NI CE · BIENVENUE · HELLO</text>',
        f'<text x="56" y="246" font-family="{SERIF}" font-size="64" fill="{TEXTE}">Une IA qui parle</text>',
        f'<text x="56" y="322" font-family="{SERIF}" font-size="64" font-style="italic" fill="url(#t)">bambara, français, anglais.</text>',
        f'<text x="56" y="376" font-family="{SANS}" font-size="23" fill="{DOUX}">Mande-IA · chat, appel vocal en direct, mode scène et WhatsApp.</text>',
        f'<text x="56" y="408" font-family="{SANS}" font-size="23" fill="{DOUX}">Conçue et hébergée au Mali par Minta Services.</text>',
    ]
    puces = [("ia.mintaservices.com", CYAN), ("WhatsApp +223 92 27 58 84", VERT), ("Ségou · Mali", OR)]
    x = 56
    for t, c in puces:
        bw = 30 + len(t) * 10.6
        corps.append(
            f'<rect x="{x}" y="440" width="{bw:.0f}" height="40" rx="20" fill="{c}" fill-opacity="0.1" stroke="{c}" stroke-opacity="0.45"/>'
            f'<text x="{x + bw / 2:.0f}" y="466" text-anchor="middle" font-family="{MONO}" font-size="17" fill="{c}">{esc(t)}</text>'
        )
        x += bw + 14
    cx, cy = 1040, 290
    corps.append(f'<circle class="o" cx="{cx}" cy="{cy}" r="150" fill="none" stroke="{CYAN}" stroke-opacity="0.18" stroke-width="2"/>')
    corps.append(f'<circle class="o" style="animation-delay:-1.5s" cx="{cx}" cy="{cy}" r="118" fill="none" stroke="{OR}" stroke-opacity="0.22" stroke-width="2"/>')
    corps.append(f'<circle cx="{cx}" cy="{cy}" r="86" fill="#0a1622" stroke="{CYAN}" stroke-opacity="0.5" stroke-width="2"/>')
    n = 15
    for i in range(n):
        hh = [18, 34, 52, 70, 46, 82, 60, 96, 60, 82, 46, 70, 52, 34, 18][i]
        bx = cx - (n * 9) / 2 + i * 9
        c = CYAN if i % 2 == 0 else OR
        corps.append(
            f'<rect class="b" style="animation-delay:-{(i * 0.13) % 1.2:.2f}s" x="{bx:.1f}" y="{cy - hh / 2:.1f}" width="5" height="{hh}" rx="2.5" fill="{c}"/>'
        )
    corps.append(f'<text x="{cx}" y="{cy + 196}" text-anchor="middle" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{CYAN}">● MANDE-IA PARLE<tspan class="k">_</tspan></text>')
    (SORTIE / "banniere.svg").write_text(svg(w, h, "".join(corps), defs, style), encoding="utf-8")


def parcours():
    w, h = 1280, 420
    etapes = [
        ("01", "Tu demandes", ["Texte, voix, photo", "ou PDF, sur le web", "ou WhatsApp"], CYAN, "chat"),
        ("02", "Mande-IA choisit", ["v3 · Rapide · Pro", "ou Souverain", "(Ollama, hors ligne)"], VIOLET, "modeles"),
        ("03", "Agents au travail", ["Historien, Marketing,", "Développeur, Sites,", "Données…"], OR, "agents"),
        ("04", "Réponse en direct", ["Mot à mot à l'écran,", "à voix haute en appel,", "ou dans WhatsApp"], VERT, "onde"),
    ]
    style = STYLE_BARRES + (
        ".f{stroke-dasharray:6 10;animation:f 1s linear infinite}@keyframes f{to{stroke-dashoffset:-16}}"
    )
    corps = [f'<rect width="{w}" height="{h}" rx="26" fill="{FOND}" stroke="{BORD}" stroke-width="2"/>']
    corps.append(f'<text x="48" y="64" font-family="{MONO}" font-size="20" letter-spacing="4" fill="{DOUX}">COMMENT MANDE-IA RÉPOND</text>')
    cw, gap, x0, y0 = 278, 30, 48, 100
    for i, (num, titre, lignes, c, ic) in enumerate(etapes):
        x = x0 + i * (cw + gap)
        corps.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="280" rx="20" fill="{CARTE}" stroke="{c}" stroke-opacity="0.35" stroke-width="2"/>')
        corps.append(icone(x + 24, y0 + 24, ic, c, 56))
        corps.append(f'<text x="{x + cw - 24}" y="{y0 + 62}" text-anchor="end" font-family="{MONO}" font-size="30" font-weight="700" fill="{c}" fill-opacity="0.8">{num}</text>')
        corps.append(f'<text x="{x + 24}" y="{y0 + 132}" font-family="{SANS}" font-size="26" font-weight="700" fill="{TEXTE}">{esc(titre)}</text>')
        for j, l in enumerate(lignes):
            corps.append(f'<text x="{x + 24}" y="{y0 + 176 + j * 32}" font-family="{SANS}" font-size="22" fill="{DOUX}">{esc(l)}</text>')
        if i < len(etapes) - 1:
            ax = x + cw
            corps.append(f'<path class="f" d="M{ax + 2} {y0 + 140}H{ax + gap - 2}" stroke="{c}" stroke-width="3" fill="none"/>')
    (SORTIE / "parcours.svg").write_text(svg(w, h, "".join(corps), "", style), encoding="utf-8")


def tarifs():
    w, h = 1280, 560
    offres = [
        ("GRATUIT", "0", "pour toujours", ["5 questions par jour", "Web et WhatsApp", "Appel 3 min / jour"], DOUX, False),
        ("PRO SEMAINE", "1 000", "FCFA · 7 jours", ["100 questions / jour", "Photos, PDF et voix", "15 min d'appel"], CYAN, False),
        ("PRO MOIS", "3 000", "FCFA · 30 jours", ["100 questions / jour", "Scène : 13 agents", "1 h d'appel"], OR, True),
        ("PRO 3 MOIS", "8 000", "FCFA · 90 jours", ["100 questions / jour", "Tout Mande-IA Pro", "3 h d'appel"], ORANGE, False),
    ]
    defs = f'<linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{OR}" stop-opacity="0.14"/><stop offset="1" stop-color="{OR}" stop-opacity="0"/></linearGradient>'
    corps = [f'<rect width="{w}" height="{h}" rx="26" fill="{FOND}" stroke="{BORD}" stroke-width="2"/>']
    corps.append(f'<text x="48" y="64" font-family="{MONO}" font-size="20" letter-spacing="4" fill="{DOUX}">MANDE-IA · PRIX EN FRANCS CFA</text>')
    cw, gap, x0, y0 = 278, 30, 48, 96
    for i, (nom, prix, unite, lignes, c, vedette) in enumerate(offres):
        x = x0 + i * (cw + gap)
        corps.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="400" rx="20" fill="{CARTE}" stroke="{c if vedette else BORD}" stroke-opacity="{1 if vedette else 1}" stroke-width="{3 if vedette else 2}"/>')
        if vedette:
            corps.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="400" rx="20" fill="url(#v)"/>')
            corps.append(f'<rect x="{x + cw / 2 - 66}" y="{y0 - 16}" width="132" height="32" rx="16" fill="{OR}"/>')
            corps.append(f'<text x="{x + cw / 2}" y="{y0 + 6}" text-anchor="middle" font-family="{MONO}" font-size="15" font-weight="700" fill="#1a1205">POPULAIRE</text>')
        corps.append(f'<text x="{x + 26}" y="{y0 + 46}" font-family="{MONO}" font-size="19" font-weight="700" letter-spacing="2" fill="{c}">{nom}</text>')
        corps.append(f'<text x="{x + 26}" y="{y0 + 132}" font-family="{SERIF}" font-size="64" fill="{TEXTE}">{prix}</text>')
        corps.append(f'<text x="{x + 26}" y="{y0 + 168}" font-family="{SANS}" font-size="20" fill="{DOUX}">{unite}</text>')
        corps.append(f'<path d="M{x + 26} {y0 + 196}H{x + cw - 26}" stroke="{BORD}" stroke-width="2"/>')
        for j, l in enumerate(lignes):
            yy = y0 + 240 + j * 46
            corps.append(f'<path d="M{x + 28} {yy - 7}l6 6 11-12" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')
            corps.append(f'<text x="{x + 56}" y="{yy}" font-family="{SANS}" font-size="21" fill="{TEXTE}" fill-opacity="0.88">{esc(l)}</text>')
    corps.append(f'<text x="{w / 2}" y="{h - 26}" text-anchor="middle" font-family="{SANS}" font-size="19" fill="{DOUX}">Orange Money · Moov Money · Wave · sans renouvellement automatique</text>')
    (SORTIE / "tarifs.svg").write_text(svg(w, h, "".join(corps), defs, ""), encoding="utf-8")


def cartes():
    carte("carte-chat", "CHAT EN STREAMING", ["La réponse s'écrit mot à mot,", "en bambara, français ou anglais."], CYAN, "chat", badge="LIVE")
    carte("carte-appel", "APPEL VOCAL EN DIRECT", ["Tu parles, Mande-IA écoute,", "réfléchit et te répond à voix haute."], OR, "micro", badge="3 MIN/J")
    carte("carte-scene", "MODE SCÈNE · 13 AGENTS", ["Projeté au mur : Historien,", "Marketing, Développeur, Données…"], VIOLET, "agents", badge="PRO")
    carte("carte-whatsapp", "MANDE-IA SUR WHATSAPP", ["+223 92 27 58 84 : leçons, menus", "et réponses dans WhatsApp."], VERT, "whatsapp")
    carte("carte-sites", "CRÉATEUR DE SITES", ["Ton site vitrine sur", "nom.mintaservices.com, en parlant."], ORANGE, "site")
    carte("carte-fichiers", "PHOTOS ET PDF", ["Envoie une photo ou un document :", "Mande-IA le lit et l'explique."], BLEU, "doc")
    carte("carte-modeles", "CHOIX DU MODÈLE", ["Mande-IA v3, v4, Rapide, Pro,", "ou Souverain qui tourne au Mali."], ROSE, "modeles")
    carte("carte-hors-ligne", "HORS LIGNE · OLLAMA", ["ollama run", "professor-minta/mande-ia.v4"], TEAL, "puce", badge="LLAMA 3.1 8B")

    carte("eco-site", "MINTASERVICES.COM", ["Le site de Minta Services :", "IA, sites web, domaines, VPS."], CYAN, "globe")
    carte("eco-academy", "MINTA ACADEMY", ["Formation en direct, 15 places,", "du 11 au 28 janvier 2027."], OR, "academie", badge="2027")
    carte("eco-data", "DATA-COLLECTIONS", ["Lis des phrases en bambara :", "ta voix apprend à Mande-IA."], VERT, "onde")
    carte("eco-affiliation", "AFFILIATION · 15 %", ["15 % des achats de tes filleuls", "pendant 12 mois, payés en mobile money."], ORANGE, "affiliation", badge="12 MOIS")
    carte("eco-entrepreneuriat", "ENTREPRENEURIAT", ["Accompagner les jeunes maliens", "de l'idée au premier client."], ROSE, "fusee")
    carte("eco-services", "DOMAINES · VPS · E-MAIL", [".com 12 500 FCFA/an, VPS dès", "6 000 FCFA/mois, e-mail pro."], BLEU, "puce")


def boite(x, y, w, h, titre, sous, c):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{CARTE}" stroke="{c}" stroke-opacity="0.45" stroke-width="2"/>'
        f'<text x="{x + w / 2}" y="{y + h / 2 - 4}" text-anchor="middle" font-family="{MONO}" font-size="19" font-weight="700" fill="{TEXTE}">{esc(titre)}</text>'
        f'<text x="{x + w / 2}" y="{y + h / 2 + 24}" text-anchor="middle" font-family="{SANS}" font-size="17" fill="{DOUX}">{esc(sous)}</text>'
    )


def architecture():
    w, h = 1280, 700
    style = ".f{stroke-dasharray:6 8;animation:f 1s linear infinite}@keyframes f{to{stroke-dashoffset:-14}}"
    c = [f'<rect width="{w}" height="{h}" rx="26" fill="{FOND}" stroke="{BORD}" stroke-width="2"/>']
    c.append(f'<text x="48" y="64" font-family="{MONO}" font-size="20" letter-spacing="4" fill="{DOUX}">CE QUE JE CONSTRUIS ET ADMINISTRE, DE BOUT EN BOUT</text>')
    entrees = [("Web", "ia.mintaservices.com"), ("WhatsApp", "Cloud API Meta"), ("Mode scène", "/scene projeté"), ("Appel vocal", "WebSocket temps réel")]
    for i, (t, st) in enumerate(entrees):
        c.append(boite(48 + i * 302, 96, 278, 78, t, st, CYAN))
    c.append(f'<path class="f" d="M640 176V214" stroke="{CYAN}" stroke-width="3" fill="none"/>')
    c.append(boite(48, 216, 1184, 78, "DNS Namecheap  →  Nginx  ·  HTTPS Let's Encrypt  ·  proxy WebSocket", "porte d'entrée unique, chiffrée", OR))
    c.append(f'<path class="f" d="M640 296V330" stroke="{OR}" stroke-width="3" fill="none"/>')
    c.append(f'<rect x="48" y="332" width="1184" height="236" rx="18" fill="none" stroke="{TEAL}" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="4 6"/>')
    c.append(f'<text x="72" y="366" font-family="{MONO}" font-size="17" letter-spacing="3" fill="{TEAL}">VPS DIGITALOCEAN · UBUNTU · ADMINISTRÉ AVEC AAPANEL</text>')
    apps = [("Mande-IA", "Node.js · SQLite"), ("Data-Collections", "Node.js · Express"), ("Studio direct", "Node.js · RTMP"), ("Sites + e-mail", "Nginx · serveur mail")]
    for i, (t, st) in enumerate(apps):
        c.append(boite(72 + i * 290, 386, 270, 78, t, st, TEAL))
    c.append(boite(72, 476, 560, 74, "Secrets dans .env, hors Git", "webhooks signés HMAC-SHA256", VERT))
    c.append(boite(648, 476, 560, 74, "Sauvegarde locale chaque nuit", "copie automatique du serveur", VERT))
    bas = [("Tunnels 3x-ui · VLESS", "trafic chiffré", VIOLET), ("IA hors ligne · Ollama", "mande-ia.v4 · Llama 3.1 8B", ROSE), ("API IA", "Claude · Gemini · OpenAI · Djelia", BLEU)]
    for i, (t, st, col) in enumerate(bas):
        c.append(boite(48 + i * 402, 590, 382, 78, t, st, col))
    (SORTIE / "architecture.svg").write_text(svg(w, h, "".join(c), "", style), encoding="utf-8")


def defense():
    carte("def-infra", "INFRA SOUVERAINE", ["VPS administrés avec aaPanel,", "HTTPS partout, tunnels VLESS."], TEAL, "serveur", badge="BUILDER")
    carte("def-iam", "IDENTITÉS ET ACCÈS", ["Connexion déléguée à Google OAuth,", "plutôt que des mots de passe maison."], OR, "cle")
    carte("def-secrets", "SECRETS ET WEBHOOKS", ["Clés dans .env, jamais dans Git ;", "webhooks vérifiés HMAC-SHA256."], VERT, "bouclier", badge="DEFENDER")
    carte("def-osint", "OSINT ÉTHIQUE", ["Maigret pour voir sa propre exposition", "et former à l'hygiène numérique."], VIOLET, "loupe")


if __name__ == "__main__":
    SORTIE.mkdir(parents=True, exist_ok=True)
    banniere()
    parcours()
    tarifs()
    cartes()
    architecture()
    defense()
