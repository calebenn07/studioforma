# Adds the Arquitetura & Construtoras and Publicidade pages (PT + EN) to the built site.
# Run from the repo root: python3 tools/add-frentes.py   (safe to run once; it refuses to run twice)
import re, sys, json

CSS = r"""
/* frentes: arquitetura e publicidade */
.fr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(10px,1.6vw,20px)}
.frc{position:relative;display:block;aspect-ratio:4/5;overflow:hidden;background:#13201a;color:#f4f0ea;text-decoration:none}
.frc video,.frc img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.1,1)}
.frc:hover video,.frc:hover img{transform:scale(1.04)}
.frc::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(12,20,16,.82) 0%,rgba(12,20,16,.2) 55%,rgba(12,20,16,0) 75%)}
.frc .fi{position:absolute;inset:auto 0 0 0;z-index:1;padding:clamp(16px,2vw,26px);display:flex;flex-direction:column;gap:6px}
.frc .fi span{font:400 10px/1 var(--mono);letter-spacing:.16em;text-transform:uppercase;color:#a9d6b6}
.frc .fi b{font:400 clamp(26px,2.6vw,38px)/1.05 var(--display)}
.frc .fi i{font-style:normal;font-size:14px;color:rgba(244,240,234,.82)}
@media (max-width:760px){.fr{grid-template-columns:1fr}.frc{aspect-ratio:16/10}}
.xp .sub{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:10px 32px;margin:clamp(48px,6vw,88px) 0 22px;padding-top:22px;border-top:1px solid var(--line)}
.xp .sub h3{font:400 clamp(28px,3.2vw,44px)/1.05 var(--display)}
.xp .sub h3 em{color:var(--bronze)}
.xp .sub p{color:var(--mute);max-width:52ch}
.xv{position:relative;display:block;width:100%;margin:0;padding:0;border:0;overflow:hidden;background:#13201a;color:#f4f0ea;cursor:pointer;text-align:left}
.xv video,.xv img{display:block;width:100%;height:100%;object-fit:cover;transition:transform 1s cubic-bezier(.2,.7,.1,1)}
.xv:hover video{transform:scale(1.03)}
.xv::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(12,20,16,.74) 0%,rgba(12,20,16,0) 48%);pointer-events:none}
.xv .xi{position:absolute;inset:auto 0 0 0;z-index:1;padding:clamp(12px,1.6vw,22px);display:flex;flex-direction:column;gap:5px}
.xv .xi b{font:400 clamp(18px,1.8vw,26px)/1.1 var(--display)}
.xv .xi span{font:400 10px/1.4 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:rgba(244,240,234,.8)}
.xv .pl{position:absolute;top:12px;right:12px;z-index:1;display:inline-flex;align-items:center;gap:7px;font:500 12px/1 var(--body);letter-spacing:.04em;padding:9px 12px;border-radius:999px;background:rgba(12,20,16,.5);backdrop-filter:blur(6px);border:1px solid rgba(244,240,234,.4)}
.xv .pl::before{content:"";width:0;height:0;border-left:8px solid currentColor;border-top:5px solid transparent;border-bottom:5px solid transparent}
.xv .cn{position:absolute;top:12px;left:12px;z-index:1;font:400 9px/1.3 var(--mono);letter-spacing:.12em;text-transform:uppercase;padding:6px 9px;border-radius:999px;background:rgba(244,240,234,.92);color:#14211a;max-width:calc(100% - 140px)}
.xfeat{aspect-ratio:16/9}
.xwide{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(10px,1.6vw,20px)}
.xwide .xv{aspect-ratio:16/9}
.xwide .xv.scope{aspect-ratio:16/9}
.xvert{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(8px,1.2vw,16px)}
.xvert.five{grid-template-columns:repeat(5,minmax(0,1fr))}
.xvert .xv{aspect-ratio:9/16}
.xvert .xv .pl{padding:8px;font-size:0;gap:0}
@media (max-width:1000px){.xwide{grid-template-columns:1fr}.xvert.five{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:760px){.xvert,.xvert.five{grid-template-columns:repeat(2,minmax(0,1fr))}.xv .cn{max-width:calc(100% - 24px)}.xwide .xv .pl,.xfeat .pl{top:auto;bottom:auto}}
.xlist{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid var(--line);margin-top:clamp(48px,6vw,88px)}
.xlist>div{padding:26px 26px 8px 0;display:flex;flex-direction:column;gap:10px;min-width:0}
.xlist>div+div{padding-left:26px;border-left:1px solid var(--line)}
.xlist h3{font-size:clamp(24px,2.4vw,32px)}
.xlist p{color:var(--mute)}
@media (max-width:860px){.xlist{grid-template-columns:1fr}.xlist>div,.xlist>div+div{padding:22px 0;border-left:0;border-bottom:1px solid var(--line)}}
.xend{margin-top:clamp(48px,6vw,88px);padding:clamp(28px,4vw,52px);background:#13201a;color:#eef1ec;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:20px 40px}
.xend h3{font:400 clamp(28px,3.4vw,46px)/1.08 var(--display);max-width:18ch}
.xend h3 em{color:#a9d6b6}
.xend .btn{border-color:#eef1ec;color:#13201a;background:#eef1ec}
.xend .btn:hover{background:#1f5a3e;border-color:#1f5a3e;color:#fff}
.xnote{margin-top:18px;font-size:13px;color:var(--mute);max-width:80ch}
.lb-media.wide{height:auto;aspect-ratio:16/9;width:min(94vw,1500px);max-height:86vh}
"""

def tile(cls, key, title, tag, poster, teaser, full, wide, note=None):
    n = f'<span class="cn" data-i="{note}">Filme conceito · sem vínculo oficial com a marca</span>' if note else ''
    return (f'<button type="button" class="xv{cls}" data-full="{full}" data-wide="{1 if wide else 0}">'
            f'<video src="{teaser}" poster="{poster}" muted loop playsinline preload="none"></video>{n}'
            f'<span class="pl" data-i="xpl">Assistir com som</span>'
            f'<span class="xi"><b>{title}</b><span data-i="{key}">{tag}</span></span></button>')

def build(pre):
    m = pre + 'media/x/'
    v = lambda n, k, t, tag, cls='', wide=False, note=None: tile(cls, k, t, tag, m + n + '.jpg', m + n + '-t.mp4', m + n + '.mp4', wide, note)
    cta = lambda k1, k2, h, wa: (f'<div class="xend rv"><h3 data-i="{k1}">{h}</h3>'
        f'<a class="btn xcta" data-wa="{wa}" href="#contato" data-i="{k2}">Pedir orçamento</a></div>')

    arq = f'''<div class="page" data-page="arquitetura">
  <section class="xp" id="arquitetura">
    <div class="wrap">
      <div class="sec-head rv">
        <h2 data-i="xa0">Arquitetura <em>&amp; construtoras</em></h2>
        <p data-i="xa1">Seus renders viram filme. Animação de renders, filmes de lançamento e campanhas para construtoras, incorporadoras e escritórios de arquitetura, antes da obra ficar pronta.</p>
      </div>
      {v("mare", "xa2", "Residencial Maré", "Filme de lançamento · 75 s · 16:9 e 9:16", " xfeat", True)}
      <p class="xnote" data-i="xa3">Projeto conceito, com imagens ilustrativas. Tudo foi feito a partir de renders: sem drone, sem filmagem e sem esperar a obra.</p>
      <div class="sub rv"><h3 data-i="xa4">Campanha <em>surreal</em></h3><p data-i="xa5">Quatro ideias impossíveis para apresentar um projeto: a casa que pousa, a obra que se constrói sozinha. As casas são fictícias.</p></div>
      <div class="xvert rv" data-g="arq-s">
        {v("surreal1", "xa6", "A casa que pousou", "Helena · 17 s")}
        {v("surreal2", "xa7", "Saiu da tela", "Rafael · 12 s")}
        {v("surreal3", "xa8", "A obra que se constrói", "Tomás · 17 s")}
        {v("surreal4", "xa9", "A casa que muda de realidade", "Aiko · 18 s")}
      </div>
      <div class="xlist rv">
        <div><span class="spec" data-i="xb0">A partir dos seus renders</span><h3 data-i="xb1">Animação de renders</h3><p data-i="xb2">As imagens que você já tem ganham câmera, luz do dia e gente vivendo o espaço.</p></div>
        <div><span class="spec" data-i="xb3">30 a 90 s · 16:9 e 9:16</span><h3 data-i="xb4">Filme de lançamento</h3><p data-i="xb5">Roteiro, trilha, letterings e cartela final com a marca do empreendimento.</p></div>
        <div><span class="spec" data-i="xb6">Reels e anúncios</span><h3 data-i="xb7">Cortes para corretores</h3><p data-i="xb8">Versões verticais curtas para Instagram, tráfego pago e WhatsApp da equipe de vendas.</p></div>
      </div>
      {cta("xa10", "xa11", "Mande 1 render. <em>Devolvemos em vídeo.</em>", "arq")}
    </div>
  </section>
</div>
<div class="page" data-page="publicidade">
  <section class="xp" id="publicidade">
    <div class="wrap">
      <div class="sec-head rv">
        <h2 data-i="xp0">Publici<em>dade</em></h2>
        <p data-i="xp1">Comerciais e filmes publicitários feitos com IA: roteiro, elenco, cenário e trilha, sem set e sem câmera. Do conceito ao filme pronto para TV, Reels e anúncio.</p>
      </div>
      <div class="xwide rv" data-g="pub-f">
        {v("renner", "xp2", "Renner · Réveillon", "Filme conceito · 30 s", " scope", True, "xcn")}
        {v("havan", "xp3", "Havan · Natal", "Filme conceito · 30 s", "", True, "xcn")}
        {v("sgB", "xp4", "São Geraldo · Verão", "Filme conceito · 20 s", "", True, "xcn")}
      </div>
      <p class="xnote" data-i="xp5">Filmes conceito criados pelo Studio Forma para mostrar o que dá para fazer. Não são campanhas oficiais e não têm vínculo com as marcas citadas.</p>
      <div class="sub rv"><h3 data-i="xp6">Publicidade <em>absurda</em></h3><p data-i="xp7">A nossa série de campanhas impossíveis, com as modelos virtuais do Studio Forma. Cada vídeo é uma ideia, com fala e legenda.</p></div>
      <div class="xvert five rv" data-g="pub-a">
        {v("abs04", "xp8", "A bolsa do tamanho de um prédio", "Lívia · 19 s")}
        {v("abs02", "xp9", "Quebrando a parede", "Lívia · 21 s")}
        {v("abs03", "xp10", "Apocalipse fashion", "Helena · 21 s")}
        {v("abs05", "xp11", "Saiu do quadro", "Alice · 19 s")}
        {v("abs08", "xp12", "Passarela no oceano", "Alice e Camila · 19 s")}
        {v("abs07", "xp13", "Chuva de roupas", "Camila · 19 s")}
        {v("abs06", "xp14", "Reunião nas nuvens", "Elenco · 23 s")}
        {v("abs01", "xp15", "O manequim contratado", "22 s")}
        {v("casting", "xp16", "Casting impossível", "Elenco · 22 s")}
      </div>
      {cta("xp17", "xp18", "Sua marca merece <em>uma ideia impossível.</em>", "pub")}
    </div>
  </section>
</div>
'''
    home = f'''  <section class="frentes" style="padding-top:clamp(40px,6vw,80px);padding-bottom:0">
    <div class="wrap">
      <div class="sec-head rv"><h2 data-i="xh0">Três <em>frentes</em></h2><p data-i="xh1">Moda, arquitetura e publicidade. A mesma direção de arte, feita com IA.</p></div>
      <div class="fr rv">
        <a class="frc" href="#portfolio"><video src="{m}abs04-t.mp4" poster="{m}abs04.jpg" muted loop playsinline preload="none"></video><span class="fi"><span data-i="xh2">Moda e e-commerce</span><b data-i="xh3">Sua peça na modelo</b><i data-i="xh4">Catálogo, lookbook e vídeo 9:16 →</i></span></a>
        <a class="frc" href="#arquitetura"><video src="{m}mare-t.mp4" poster="{m}mare.jpg" muted loop playsinline preload="none"></video><span class="fi"><span data-i="xh5">Arquitetura e construtoras</span><b data-i="xh6">Renders que viram filme</b><i data-i="xh7">Filmes de lançamento e campanhas →</i></span></a>
        <a class="frc" href="#publicidade"><video src="{m}renner-t.mp4" poster="{m}renner.jpg" muted loop playsinline preload="none"></video><span class="fi"><span data-i="xh8">Publicidade</span><b data-i="xh9">Comerciais com IA</b><i data-i="xh10">Filmes conceito e campanhas impossíveis →</i></span></a>
      </div>
    </div>
  </section>
'''
    return arq, home

EN = dict(
 nav9="Architecture", nav10="Advertising", xpl="Watch with sound", xcn="Concept film · not affiliated with the brand",
 xa0="Architecture <em>&amp; developers</em>", xa1="Your renders become a film. Render animation, launch films and campaigns for developers, builders and architecture studios, before the building is finished.",
 xa2="Launch film · 75 s · 16:9 and 9:16", xa3="Concept project with illustrative images. Everything was made from renders: no drone, no shoot and no waiting for the build.",
 xa4="Surreal <em>campaign</em>", xa5="Four impossible ideas to present a project: the house that lands, the building that builds itself. The houses are fictional.",
 xa6="Helena · 17 s", xa7="Rafael · 12 s", xa8="Tomás · 17 s", xa9="Aiko · 18 s",
 xb0="From your renders", xb1="Render animation", xb2="The images you already have get camera moves, daylight and people living in the space.",
 xb3="30 to 90 s · 16:9 and 9:16", xb4="Launch film", xb5="Script, music, lettering and an end card with the development's brand.",
 xb6="Reels and ads", xb7="Cuts for sales teams", xb8="Short vertical versions for Instagram, paid ads and the sales team's WhatsApp.",
 xa10="Send us 1 render. <em>We send back a film.</em>", xa11="Ask for a quote",
 xp0="Adverti<em>sing</em>", xp1="Commercials and ad films made with AI: script, cast, set and music, with no set and no camera. From concept to a film ready for TV, Reels and ads.",
 xp2="Concept film · 30 s", xp3="Concept film · 30 s", xp4="Concept film · 20 s",
 xp5="Concept films made by Studio Forma to show what is possible. They are not official campaigns and have no affiliation with the brands shown.",
 xp6="Absurd <em>advertising</em>", xp7="Our series of impossible campaigns, starring Studio Forma's virtual models. One idea per video, with dialogue and subtitles (in Portuguese).",
 xp8="Lívia · 19 s", xp9="Lívia · 21 s", xp10="Helena · 21 s", xp11="Alice · 19 s", xp12="Alice and Camila · 19 s", xp13="Camila · 19 s", xp14="Cast · 23 s", xp15="22 s", xp16="Cast · 22 s",
 xp17="Your brand deserves <em>an impossible idea.</em>", xp18="Ask for a quote",
 xh0="Three <em>fronts</em>", xh1="Fashion, architecture and advertising. The same art direction, made with AI.",
 xh2="Fashion and e-commerce", xh3="Your garment on a model", xh4="Catalog, lookbook and 9:16 video →",
 xh5="Architecture and developers", xh6="Renders that become films", xh7="Launch films and campaigns →",
 xh8="Advertising", xh9="Commercials made with AI", xh10="Concept films and impossible campaigns →",
)

JS = r"""
// frentes: teaser tiles open the full film, with sound, in the viewer
(function(){
const br=typeof CUR==="undefined"||CUR==="brl";
const WA={arq:"Olá! Quero um orçamento de vídeo para arquitetura / construtora.",pub:"Olá! Quero um orçamento de filme publicitário com IA."};
document.querySelectorAll(".xcta").forEach(a=>{
  if(br){a.href="https://wa.me/5585991081868?text="+encodeURIComponent(WA[a.dataset.wa]);a.target="_blank";a.rel="noopener"}
  else a.href="mailto:calebenogueirastudioforma@gmail.com?subject="+encodeURIComponent(a.dataset.wa==="arq"?"Architecture film quote":"Ad film quote");
});
document.querySelectorAll(".xp").forEach(sec=>{
  const tiles=[...sec.querySelectorAll(".xv")];
  const items=tiles.map(t=>({type:"video",src:t.dataset.full,poster:t.querySelector("video").getAttribute("poster"),wide:t.dataset.wide==="1",snd:true}));
  tiles.forEach((t,i)=>t.addEventListener("click",()=>{tiles.forEach(x=>{const v=x.querySelector("video");v&&v.pause()});visible=items;openLb(i)}));
});
})();
"""

def patch(path, pre, lang):
    s = open(path).read()
    if 'data-page="arquitetura"' in s:
        sys.exit(path + ': already patched')
    arq, home = build(pre)
    rep = [
      ('/* reveal: moves from a visible resting state */', CSS + '\n/* reveal: moves from a visible resting state */'),
      ('      <a href="#campanhas" data-i="nav8">Campanhas</a>\n',
       '      <a href="#campanhas" data-i="nav8">Campanhas</a>\n      <a href="#arquitetura" data-i="nav9">Arquitetura</a>\n      <a href="#publicidade" data-i="nav10">Publicidade</a>\n'),
      ('  <div class="strip" aria-hidden="true"><div class="strip-track" id="strip"></div></div>\n',
       home + '\n  <div class="strip" aria-hidden="true"><div class="strip-track" id="strip"></div></div>\n'),
      ('<div class="page" data-page="modelos">', arq + '<div class="page" data-page="modelos">'),
      ('const PAGES=["inicio","processo","portfolio","campanhas","between-sets",',
       'const PAGES=["inicio","processo","portfolio","campanhas","arquitetura","publicidade","between-sets",'),
      ('document.querySelectorAll(".bsx video,#flow video").forEach(v=>io.observe(v));',
       'document.querySelectorAll(".bsx video,#flow video,.xv video,.frc video").forEach(v=>io.observe(v));'),
      ('function showLb(){const it=visible[lbi];$("#lb-media").innerHTML=it.type==="video"?`<video src="${it.src}" autoplay muted loop playsinline controls></video>`:`<img src="${it.src}" alt="">`}',
       'function showLb(){const it=visible[lbi],b=$("#lb-media");b.classList.toggle("wide",!!it.wide);b.innerHTML=it.type==="video"?`<video src="${it.src}"${it.poster?` poster="${it.poster}"`:""} autoplay ${it.snd?"":"muted "}loop playsinline controls></video>`:`<img src="${it.src}" alt="">`}'),
      ('function closeLb(){$("#lb").hidden=true;$("#lb-media").innerHTML="";',
       'function closeLb(){$("#lb").hidden=true;$("#lb-media").innerHTML="";$("#lb-media").classList.remove("wide");'),
      (' en:{g0:"Packages and prices",', ' en:{' + ','.join(k + ':' + json.dumps(v, ensure_ascii=False) for k, v in EN.items()) + ',g0:"Packages and prices",'),
    ]
    for a, b in rep:
        if s.count(a) != 1:
            sys.exit(f'{path}: expected one match for {a[:70]!r}, found {s.count(a)}')
        s = s.replace(a, b)
    # the last script on the page runs after everything above is defined
    i = s.rfind('</script>')
    s = s[:i] + JS + s[i:]
    if lang == 'pt':
        s = s.replace('content="Sua peça vestida em modelos virtuais. Fotos e vídeos para a sua loja. Peça um look grátis."',
                      'content="Fotos e vídeos com IA para moda, arquitetura e publicidade. Sua peça vestida em modelos virtuais. Peça um look grátis."')
    else:
        s = s.replace('content="Your garment on virtual models. Photos and videos for your store. Ask for a free look."',
                      'content="AI photos and films for fashion, architecture and advertising. Your garment on virtual models. Ask for a free look."')
    open(path, 'w').write(s)
    print('ok', path)

patch('index.html', '', 'pt')
patch('en/index.html', '../', 'en')
