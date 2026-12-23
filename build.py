"""Writes the pages of Wordadia: python build.py. Texts are here; pictures in wordadia/img come from the store pictures of the game."""
import html, os
MAIL = "j.litwin@live.com"; HOME = "https://juliolitwin.github.io/wordadia/"
L = {
 "en": dict(dir="", name="English", title="Wordadia, a word and riddle puzzle", h="Solve the riddle, build the word",
   p="Move the letters between the shelves until every hidden word is built. 500 levels through 25 painted worlds, at your own pace: no clock and no lives. You can play without internet.",
   soon="Coming soon to iPhone and Android", pics="What the game looks like", privacy="Privacy policy", talk="Contact",
   alt=["A level with a riddle and shelves of letters", "The map of three worlds", "A level with surprises on the way", "The daily challenge calendar", "The wardrobe of the companion", "The road of a world with its levels"]),
 "pt": dict(dir="pt", name="Português", title="Wordadia, jogo de palavras e charadas", h="Decifre a charada, monte a palavra",
   p="Mova as letras entre as prateleiras até montar todas as palavras escondidas. São 500 fases em 25 mundos pintados, no seu ritmo: sem relógio e sem vidas. Dá para jogar sem internet.",
   soon="Em breve para iPhone e Android", pics="Como é o jogo", privacy="Política de privacidade", talk="Contato",
   alt=["Uma fase com charada e prateleiras de letras", "O mapa de três mundos", "Uma fase com surpresas pelo caminho", "O calendário do desafio do dia", "O guarda-roupa do companheiro", "O caminho de um mundo com as fases"]),
 "es": dict(dir="es", name="Español", title="Wordadia, juego de palabras y acertijos", h="Descifra el acertijo, forma la palabra",
   p="Mueve las letras entre los estantes hasta formar todas las palabras ocultas. Son 500 niveles en 25 mundos pintados, a tu ritmo: sin reloj y sin vidas. Puedes jugar sin internet.",
   soon="Muy pronto en iPhone y Android", pics="Cómo es el juego", privacy="Política de privacidad", talk="Contacto",
   alt=["Un nivel con acertijo y estantes de letras", "El mapa de tres mundos", "Un nivel con sorpresas en el camino", "El calendario del desafío del día", "El guardarropa del compañero", "El camino de un mundo con sus niveles"]),
}
ADS = "https://policies.google.com/technologies/partner-sites"; GP = "https://policies.google.com/privacy"; AP = "https://www.apple.com/legal/privacy/"; UN = "https://unity.com/legal/privacy-policy"
a = lambda u, t: f'<a href="{u}">{t}</a>'; mail = a("mailto:" + MAIL, MAIL)
P = {
 "pt": ("Política de privacidade do Wordadia", "Em vigor desde 23 de dezembro de 2026", "Em resumo: o jogo não pede cadastro e nós não recebemos o seu nome, e-mail, contatos, fotos ou localização exata. O seu progresso fica no seu aparelho. Os anúncios são do Google, que coleta alguns dados do aparelho para exibi-los.", [
  ("O que fica no seu aparelho", ["Fases, moedas, medalhas e ajustes ficam guardados no próprio aparelho. Se você apagar o jogo, eles são apagados também.", "Se a sua versão do jogo oferecer Google Play Games ou Game Center e você estiver conectado, uma cópia do progresso, os recordes e as medalhas podem ficar na sua conta do Google ou da Apple. Quem cuida desses dados são o Google e a Apple."]),
  ("Anúncios", [f"Os anúncios são exibidos pelo Google AdMob. Para isso, o Google pode coletar o identificador de publicidade do aparelho, o endereço IP (que indica a região aproximada), o modelo e o sistema do aparelho, os anúncios vistos ou tocados e dados de falhas e desempenho. Veja {a(ADS, 'como o Google usa esses dados')} e a {a(GP, 'política de privacidade do Google')}.", "Onde a lei exige, o jogo pergunta antes se você aceita, e você pode mudar a resposta em Ajustes, no botão Privacidade. No iPhone, o sistema também pergunta se o jogo pode rastrear a sua atividade. O jogo funciona igual se você recusar.", "Você também pode apagar ou redefinir o identificador de publicidade nos ajustes do seu aparelho."]),
  ("Compras", [f"As compras são feitas pela App Store ou pelo Google Play. Nós não recebemos os dados do seu cartão, só a confirmação da compra. O componente de compras é da Unity, que pode receber dados técnicos do aparelho e da compra: veja a {a(UN, 'política da Unity')}."]),
  ("Avisos e desafios", ["Os lembretes só aparecem se você permitir e são criados no próprio aparelho.", "O link de desafio que você envia a um amigo leva apenas o idioma, a fase e o seu número de lances. Você escolhe para quem enviar."]),
  ("Crianças", [f"O Wordadia é indicado para maiores de 13 anos e não é dirigido a crianças. Se você acha que uma criança nos enviou dados pessoais, escreva para {mail} e nós apagamos."]),
  ("Seus direitos", [f"Leis como a LGPD, no Brasil, e o GDPR, na Europa, permitem pedir acesso, correção ou exclusão dos seus dados. Como não guardamos dados seus em servidores nossos, normalmente basta apagar o jogo. Para os dados dos anúncios e da sua conta, use os ajustes do Google ou da Apple. Se escrever para nós, usamos o seu e-mail só para responder."]),
  ("Mudanças e contato", [f"Se esta política mudar, a nova versão e a data aparecem nesta página. Dúvidas ou pedidos ao desenvolvedor do Wordadia: {mail}."])]),
 "en": ("Wordadia privacy policy", "In effect since December 23, 2026", "In short: the game asks for no account, and we do not receive your name, email, contacts, photos or exact location. Your progress stays on your device. The ads come from Google, which collects some device data to show them.", [
  ("What stays on your device", ["Levels, coins, medals and settings are kept on the device itself. If you delete the game, they are deleted too.", "If your version of the game offers Google Play Games or Game Center and you are signed in, a copy of your progress, your scores and your medals may be kept in your Google or Apple account. Google and Apple look after that data."]),
  ("Advertisements", [f"Ads are shown by Google AdMob. To do so, Google may collect the device's advertising identifier, the IP address (which gives an approximate region), the device model and system, the ads seen or tapped, and crash and performance data. See {a(ADS, 'how Google uses this data')} and {a(GP, 'Google&rsquo;s privacy policy')}.", "Where the law requires it, the game asks for your consent first, and you can change your answer in Settings, with the Privacy button. On iPhone the system also asks whether the game may track your activity. The game works the same if you refuse.", "You can also delete or reset the advertising identifier in the settings of your device."]),
  ("Purchases", [f"Purchases are made through the App Store or Google Play. We do not receive your card details, only the confirmation of the purchase. The purchase component is made by Unity, which may receive technical data about the device and the purchase: see {a(UN, 'Unity&rsquo;s policy')}."]),
  ("Reminders and challenges", ["Reminders only appear if you allow them, and they are created on the device itself.", "The challenge link you send to a friend carries only the language, the level and your number of moves. You choose who receives it."]),
  ("Children", [f"Wordadia is meant for people aged 13 and over and is not directed at children. If you believe a child has sent us personal data, write to {mail} and we will delete it."]),
  ("Your rights", ["Laws such as the GDPR in Europe and the LGPD in Brazil let you ask for access to your data, or for its correction or deletion. As we keep no data about you on servers of ours, deleting the game is normally enough. For data about ads and your account, use the settings of Google or Apple. If you write to us, we use your email only to answer."]),
  ("Changes and contact", [f"If this policy changes, the new version and its date appear on this page. Questions or requests to the developer of Wordadia: {mail}."])]),
 "es": ("Política de privacidad de Wordadia", "En vigor desde el 23 de diciembre de 2026", "En resumen: el juego no pide registro y nosotros no recibimos tu nombre, correo, contactos, fotos ni ubicación exacta. Tu progreso queda en tu dispositivo. Los anuncios son de Google, que recoge algunos datos del dispositivo para mostrarlos.", [
  ("Lo que queda en tu dispositivo", ["Los niveles, monedas, medallas y ajustes se guardan en el propio dispositivo. Si borras el juego, también se borran.", "Si tu versión del juego ofrece Google Play Games o Game Center y has iniciado sesión, una copia del progreso, tus marcas y tus medallas pueden guardarse en tu cuenta de Google o de Apple. Google y Apple se encargan de esos datos."]),
  ("Anuncios", [f"Los anuncios los muestra Google AdMob. Para ello, Google puede recoger el identificador de publicidad del dispositivo, la dirección IP (que indica la región aproximada), el modelo y el sistema del dispositivo, los anuncios vistos o tocados y datos de fallos y rendimiento. Consulta {a(ADS, 'cómo usa Google estos datos')} y la {a(GP, 'política de privacidad de Google')}.", "Donde la ley lo exige, el juego te pregunta antes si aceptas, y puedes cambiar la respuesta en Ajustes, con el botón Privacidad. En el iPhone, el sistema también pregunta si el juego puede rastrear tu actividad. El juego funciona igual si dices que no.", "También puedes borrar o restablecer el identificador de publicidad en los ajustes de tu dispositivo."]),
  ("Compras", [f"Las compras se hacen en la App Store o en Google Play. No recibimos los datos de tu tarjeta, solo la confirmación de la compra. El componente de compras es de Unity, que puede recibir datos técnicos del dispositivo y de la compra: consulta la {a(UN, 'política de Unity')}."]),
  ("Avisos y desafíos", ["Los recordatorios solo aparecen si los permites y se crean en el propio dispositivo.", "El enlace de desafío que envías a un amigo lleva solo el idioma, el nivel y tu número de movimientos. Tú eliges a quién enviarlo."]),
  ("Menores", [f"Wordadia está pensado para mayores de 13 años y no se dirige a niños. Si crees que un niño nos ha enviado datos personales, escribe a {mail} y los borraremos."]),
  ("Tus derechos", ["Leyes como el RGPD, en Europa, y la LGPD, en Brasil, permiten pedir el acceso, la corrección o la eliminación de tus datos. Como no guardamos datos tuyos en servidores propios, normalmente basta con borrar el juego. Para los datos de los anuncios y de tu cuenta, usa los ajustes de Google o de Apple. Si nos escribes, usamos tu correo solo para responderte."]),
  ("Cambios y contacto", [f"Si esta política cambia, la nueva versión y su fecha aparecerán en esta página. Preguntas o solicitudes al desarrollador de Wordadia: {mail}."])]),
}
CSS = """@font-face{font-family:Fredoka;src:url(/wordadia/fredoka.ttf);font-weight:600;font-display:swap}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}
body{margin:0;background:#1a4896;color:#fff;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
h1,h2,h3,nav,footer,.soon{font-family:Fredoka,"Trebuchet MS",sans-serif;font-weight:600;line-height:1.12}
a{color:inherit}a:focus-visible{outline:3px solid #ffc64a;outline-offset:3px}img{max-width:100%;height:auto;display:block}
.in{max-width:1120px;margin:auto;padding-inline:max(5vw,16px)}
nav{display:flex;flex-wrap:wrap;gap:4px 20px;padding-block:10px}nav a{padding:10px 0;text-decoration:none}nav [aria-current]{color:#ffd566}
.top{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:40px;align-items:center;padding-block:16px 56px}
.top .logo{width:min(320px,70%)}.top h1{font-size:clamp(30px,4vw,44px);margin:24px 0 12px}.top p{margin:0 0 22px;max-width:34em}
.top .hero{border-radius:22px;width:100%}.soon{display:inline-block;background:#ffc64a;color:#4a2500;border-radius:14px;padding:12px 20px}
.pics{background:#0f2f6d;padding-block:44px}.pics h2{margin:0 0 20px;font-size:28px}.pics ul{list-style:none;margin:0;padding:0;display:grid;gap:16px;grid-template-columns:repeat(6,minmax(0,1fr))}.pics img{border-radius:16px}
footer{display:flex;flex-wrap:wrap;gap:4px 24px;padding-block:22px}footer a{padding:10px 0}
.paper{background:#fff8ea;color:#23304f}.paper .in{max-width:760px;padding-block:36px 48px}.paper a{color:#1a4fa8}.paper h1{font-size:clamp(28px,5vw,38px);margin:0 0 6px}.paper h3{font-size:21px;margin:28px 0 6px}.paper p{margin:0 0 12px}.sum{background:#ffe7a8;border-radius:14px;padding:16px 18px;margin-top:16px!important}.paper section+section{border-top:3px solid #f0dcb4;margin-top:48px;padding-top:40px}
.bar{display:flex;flex-wrap:wrap;align-items:center;gap:4px 24px}.bar img{width:120px;margin-block:12px}
@media(max-width:900px){.pics ul{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:760px){.top{grid-template-columns:minmax(0,1fr);gap:20px;padding-bottom:36px}.top .hero{order:-1}.pics ul{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}"""
def page(path, lang, title, desc, body):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True); e = html.escape
    open(path, "w", encoding="utf-8", newline="\n").write(f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title>
<meta name="description" content="{e(desc)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{HOME}img/share.jpg">
<link rel="icon" href="/wordadia/img/icon.png"><link rel="stylesheet" href="/wordadia/style.css"></head>
<body>{body}</body></html>
""")
url = lambda k: "/wordadia/" + (L[k]["dir"] + "/" if L[k]["dir"] else "")
for k, t in L.items():
    langs = "".join(f'<a href="{url(o)}" lang="{o}"{" aria-current=page" if o == k else ""}>{L[o]["name"]}</a>' for o in L)
    pics = "".join(f'<li><img src="/wordadia/img/{k}{i + 1}.webp" width="540" height="960" loading="lazy" alt="{html.escape(x)}"></li>' for i, x in enumerate(t["alt"]))
    page(os.path.join("wordadia", t["dir"], "index.html"), k, t["title"], t["p"], f"""<nav class="in">{langs}</nav>
<main><div class="in top"><div><img class="logo" src="/wordadia/img/logo.webp" alt="Wordadia"><h1>{t["h"]}</h1><p>{t["p"]}</p><span class="soon">{t["soon"]}</span></div><img class="hero" src="/wordadia/img/hero.webp" width="1024" height="500" alt=""></div>
<div class="pics"><div class="in"><h2>{t["pics"]}</h2><ul>{pics}</ul></div></div></main>
<footer class="in"><a href="/wordadia/privacy/#{k}">{t["privacy"]}</a><a href="mailto:{MAIL}">{t["talk"]}: {MAIL}</a></footer>""")
sections = "".join(f'<section id="{k}" lang="{k}"><h1>{t}</h1><p>{d}</p><p class="sum">{s}</p>' + "".join(f"<h3>{h}</h3>" + "".join(f"<p>{x}</p>" for x in ps) for h, ps in parts) + "</section>" for k, (t, d, s, parts) in ((k, P[k]) for k in L))
page("wordadia/privacy/index.html", "en", "Wordadia privacy policy", "Privacy policy of the game Wordadia, in English, Portuguese and Spanish.",
     f'<div class="in bar"><a href="/wordadia/"><img src="/wordadia/img/logo.webp" alt="Wordadia"></a><nav>{"".join(f"""<a href="#{k}" lang="{k}">{L[k]["name"]}</a>""" for k in L)}</nav></div><main class="paper"><div class="in">{sections}</div></main>')
open("wordadia/style.css", "w", encoding="utf-8", newline="\n").write(CSS)
open("index.html", "w", encoding="utf-8", newline="\n").write('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Wordadia</title><meta http-equiv="refresh" content="0;url=/wordadia/"><a href="/wordadia/">Wordadia</a></html>\n')
open("app-ads.txt", "w", newline="\n").write("google.com, pub-3925605413983163, DIRECT, f08c47fec0942fa0\n")
open(".nojekyll", "w").close()
