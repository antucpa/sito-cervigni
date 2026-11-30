import os, re, shutil, sys
SC=os.path.dirname(os.path.abspath(__file__))+'/'
OUT=SC+'site/'
sys.path.insert(0,'.')
from icons import I, W, ci, CI
from ritratti import LACAN, DOLTO

TEL='+393518666942'
MAIL=os.environ.get('SITE_CONTACT_EMAIL','REPLACE_WITH_CONTACT_EMAIL')
WA='https://wa.me/393518666942?text=Buongiorno%2C%20vorrei%20richiedere%20un%20primo%20colloquio.'
FB='https://www.facebook.com/DottAntonioCervigni'; IG='https://www.instagram.com/dottantoniocervigni/'; LI='https://www.linkedin.com/in/antonio-cervigni-87541028/'; MAPS='https://share.google/MHg5bbZPF2NxSPYgF'; ORD='https://ordinepsicologilazio.it/albo/antoniocervigni'
logo='<svg width="48" height="60" viewBox="0 0 200 250" aria-hidden="true"><circle cx="100" cy="30" r="9" fill="#B8622B"/><path d="M100 52 V222" stroke="#1F3A3D" stroke-width="14" stroke-linecap="round" fill="none"/><path d="M36 58 C36 150 62 170 100 170 C138 170 164 150 164 58" stroke="#1F3A3D" stroke-width="14" stroke-linecap="round" fill="none"/></svg>'

# Pagine gia' pronte in EN/ES (stesso nome in ogni cartella lingua)
READY=['index.html','chi-sono.html','come-lavoro.html','test-sis.html','formazione.html','psicodramma.html','internazionale.html','contatti.html','grazie.html','privacy.html']

def put(html,pairs):
    for key,ic in pairs: html=html.replace(key,ic+key,1)
    return html
def how(n,cls,key,title,text):
    return '<div class="how%s">'%cls+W[key]+'<div><span class="n">%s</span><h2>%s</h2><p>%s</p></div></div>\n'%(n,title,text)
def sec(x,c): return '<div style="background:%s">'%c+x+'</div>'

# ---------------- CHROME: nav / footer / languages ----------------
LANGS={
 'en':{
  'html_lang':'en',
  'nav':[('index.html','Home'),('chi-sono.html','About me'),('SUB','What I do'),('/scritti.html','Writings (IT)'),('internazionale.html','International activity'),('index.html#faq','FAQ'),('contatti.html','Contact')],
  'sub':[('come-lavoro.html','How I work'),('index.html#percorsi-e-situazioni','Pathways'),('psicodramma.html','Psychodrama'),('test-sis.html','The SIS test'),('formazione.html','Training & supervision')],
  'brand':'Dr. Antonio Cervigni',
 },
 'es':{
  'html_lang':'es',
  'nav':[('index.html','Inicio'),('chi-sono.html','Sobre mí'),('SUB','En qué puedo ayudarte'),('/scritti.html','Escritos (IT)'),('internazionale.html','Actividad internacional'),('index.html#faq','Preguntas frecuentes'),('contatti.html','Contacto')],
  'sub':[('come-lavoro.html','Cómo trabajo'),('index.html#percorsi-e-situazioni','Itinerarios'),('psicodramma.html','Psicodrama'),('test-sis.html','El test SIS'),('formazione.html','Formación y supervisión')],
  'brand':'Dr. Antonio Cervigni',
 },
}

def lang_switch_i18n(cur,lang):
    it_href='../'+cur
    other=[l for l in ('en','es') if l!=lang]
    segs=[f'<a href="{it_href}">IT</a>']
    for l in ('en','es'):
        if l==lang: segs.append(f'<span aria-current="true">{l.upper()}</span>')
        else: segs.append(f'<a href="../{l}/{cur}">{l.upper()}</a>')
    return '<div class="langsw" aria-label="Language">'+' · '.join(segs)+'</div>'

def header_i18n(cur,lang):
    L=LANGS[lang]
    def a(h,t): return f'<a href="{h}"'+(' aria-current="page"' if h==cur else '')+f'>{t}</a>'
    insub=any(h==cur for h,_ in L['sub'])
    desk=''; mob=''
    for h,t in L['nav']:
        if h=='SUB':
            desk+='<div class="dd"><button type="button" class="ddt'+(' cur' if insub else '')+'" aria-haspopup="true">'+t+'<span aria-hidden="true"> ▾</span></button><div class="ddm">'+''.join(a(x,y) for x,y in L['sub'])+'</div></div>'
            mob+='<span class="mh">'+t+'</span>'+''.join(a(x,y).replace('<a ','<a class="ms" ',1) for x,y in L['sub'])
        else:
            desk+=a(h,t); mob+=a(h,t)
    ls=lang_switch_i18n(cur,lang)
    return (f'<header class="hd"><a class="brand" href="index.html" aria-label="{L["brand"]}, home">{logo}<span>{L["brand"]}</span></a>'
            f'<nav class="nav" aria-label="Main menu">{desk}{ls}</nav>'
            f'<details class="mnav"><summary aria-label="Open menu"><span class="bars" aria-hidden="true"></span>Menu</summary><nav aria-label="Main menu">{mob}{ls}</nav></details></header>\n')

FOOTER={
 'en': f'''<footer class="ft"><div class="in">
<div><h3>Dr. Antonio Cervigni</h3><p>Psychologist, psychotherapist, psychodrama practitioner</p><p>Registered with the <a href="{ORD}" target="_blank" rel="noopener">Register of Psychologists of Lazio</a>, no. 15877</p><p><a href="test-sis.html">The SIS test</a> · <a href="formazione.html">Training &amp; supervision</a></p></div>
<div><h3>Practice</h3><p>Contrada Potenza 34, Fraz. Rotelli<br>Pollenza (MC), Italy</p><p><a href="{MAPS}" target="_blank" rel="noopener">How to reach me</a></p></div>
<div><h3>Contact</h3><p><a href="tel:{TEL}">+39 351 866 6942</a></p><p><a href="mailto:{MAIL}">{MAIL}</a></p><p><a href="{FB}">Facebook</a> · <a href="{IG}">Instagram</a> · <a href="{LI}">LinkedIn</a></p><p><a href="privacy.html">Privacy policy</a></p></div>
</div></footer>
<div class="mbar"><a class="btn btn1" href="tel:{TEL}">Call</a><a class="btn btn2" href="{WA}">WhatsApp</a><a class="btn btn2" href="mailto:{MAIL}">Email</a></div>
''',
 'es': f'''<footer class="ft"><div class="in">
<div><h3>Dr. Antonio Cervigni</h3><p>Psicólogo, psicoterapeuta, psicodramatista</p><p>Inscrito en el <a href="{ORD}" target="_blank" rel="noopener">Colegio de Psicólogos del Lazio</a>, n.º 15877</p><p><a href="test-sis.html">El test SIS</a> · <a href="formazione.html">Formación y supervisión</a></p></div>
<div><h3>Consulta</h3><p>Contrada Potenza 34, Fraz. Rotelli<br>Pollenza (MC), Italia</p><p><a href="{MAPS}" target="_blank" rel="noopener">Cómo llegar</a></p></div>
<div><h3>Contacto</h3><p><a href="tel:{TEL}">+39 351 866 6942</a></p><p><a href="mailto:{MAIL}">{MAIL}</a></p><p><a href="{FB}">Facebook</a> · <a href="{IG}">Instagram</a> · <a href="{LI}">LinkedIn</a></p><p><a href="privacy.html">Política de privacidad</a></p></div>
</div></footer>
<div class="mbar"><a class="btn btn1" href="tel:{TEL}">Llamar</a><a class="btn btn2" href="{WA}">WhatsApp</a><a class="btn btn2" href="mailto:{MAIL}">Email</a></div>
''',
}

def hreflang_block(fname):
    base='' if fname=='index.html' else fname
    tags=[f'<link rel="alternate" hreflang="it" href="https://www.antoniocervigni.it/{base}">']
    for l in ('en','es'):
        tags.append(f'<link rel="alternate" hreflang="{l}" href="https://www.antoniocervigni.it/{l}/{fname}">')
    tags.append(f'<link rel="alternate" hreflang="x-default" href="https://www.antoniocervigni.it/{base}">')
    return '\n'.join(tags)+'\n'

def page_i18n(fname,lang,title,desc,body,extra_head=''):
    L=LANGS[lang]
    outdir=OUT+lang+'/'
    os.makedirs(outdir,exist_ok=True)
    html=f'''<!doctype html>
<html lang="{L['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#F6F3EC">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="img/antonio.jpg">
<link rel="canonical" href="https://www.antoniocervigni.it/{lang}/{fname}">
{hreflang_block(fname)}<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" href="icon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="styles.css">
{extra_head}</head>
<body>
{header_i18n(fname,lang)}<main>
{body}</main>
{FOOTER[lang]}<script>document.querySelectorAll('.mnav a').forEach(function(a){{a.addEventListener('click',function(){{a.closest('details').open=false}})}})</script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "899713410b5146bdb18ad4a35535dadb"}}'></script><!-- End Cloudflare Web Analytics -->
<!--Start of Tawk.to Script-->
<script type="text/javascript">
var Tawk_API=Tawk_API||{{}}, Tawk_LoadStart=new Date();
(function(){{
var s1=document.createElement("script"),s0=document.getElementsByTagName("script")[0];
s1.async=true;
s1.src='https://embed.tawk.to/6af773cae8265e3c3e62e6c9/1k7b9ojnq';
s1.charset='UTF-8';
s1.setAttribute('crossorigin','*');
s0.parentNode.insertBefore(s1,s0);
}})();
</script>
<!--End of Tawk.to Script-->
</body>
</html>
'''
    open(outdir+fname,'w',encoding='utf-8').write(html)

# ===================== EN CONTENT =====================
hero_en=f'''<div class="wrap" style="padding-top: 48px; padding-bottom: 80px; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 48px"><div style="flex: 1 1 480px; display: flex; flex-direction: column; gap: 28px">
<div class="eyebrow">Psychologist and psychotherapist · Pollenza (MC), Italy</div>
<h1 style="margin: 0; max-width: 860px; font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: clamp(40px, 7vw, 64px); line-height: 1.08">What is hard to put into words can still find a place to be heard.</h1>
<p class="p" style="font-size: 19px">Psychologist, psychotherapist with a psychoanalytic orientation and Freudian psychodrama practitioner. In my practice in Pollenza I see children, adolescents, adults and families. The first meeting is a chance to get to know each other and understand together whether, and how, I can help you.</p>
<div class="btns"><a class="btn btn1" href="contatti.html">Request a first meeting</a><a class="btn btn2" href="tel:{TEL}">Call</a></div>
</div>
<img src="img/antonio.jpg" alt="Antonio Cervigni, psychologist and psychotherapist" style="flex: 0 1 360px; width: 360px; max-width: 100%; aspect-ratio: 4 / 5; object-fit: cover; object-position: center 18%; border-radius: 6px; display: block">
</div>
'''
quotes_en='''<div class="wrap" style="padding-top: 8px; padding-bottom: 24px"><div class="quotes">
<figure>'''+LACAN+'''<div><blockquote>&laquo;Man&#8217;s desire is the desire of the Other.&raquo;</blockquote><figcaption>Jacques Lacan</figcaption></div></figure>
<figure>'''+DOLTO+'''<div><blockquote>&laquo;A child always has an intuition of their own story. If told the truth, that truth builds them.&raquo;</blockquote><figcaption>Fran&ccedil;oise Dolto</figcaption></div></figure>
</div></div>
'''
perc_en='''<div class="wrap">
<h2 class="h2">What I do</h2>
<div class="grid">
<div class="card"><h3>Psychological consultations</h3><p>A space for listening, to work through moments of change, difficulty or confusion, with attention to your own story and your own pace.</p></div>
<div class="card"><h3>Psychoanalytic psychotherapy</h3><p>A more in-depth, Lacanian-oriented path, to understand what keeps repeating and causing pain, and to find movement again.</p></div>
<div class="card"><h3>Children, adolescents and parents</h3><p>Sessions with younger clients, support for parenting, groups for new mothers, and prevention work.</p></div>
<div class="card"><h3>Freudian psychodrama groups</h3><p>Group work where what you can&#8217;t put into words finds a voice on the scene. See below for how it works.</p></div>
<div class="card"><h3>Psychodiagnostic assessment</h3><p>Sessions and tests, in particular the SIS test (Somatic Inkblot Series), in which I trained with Dr. B.L. Dubey.</p></div>
<div class="card"><h3>Work and training</h3><p>Workplace listening desks, work-related stress assessment and team training, using psychodrama techniques.</p></div>
</div>
<p class="p"><a href="come-lavoro.html">Discover how I work</a> &middot; <a href="test-sis.html">The SIS test</a> &middot; <a href="formazione.html">Training &amp; supervision</a> &middot; <a href="psicodramma.html">Discover Freudian psychodrama</a> &middot; <a href="chi-sono.html">Read about my path</a></p>
</div>
'''
perc_en=put(perc_en,[('<h3>Psychological consultations',I['colloqui']),('<h3>Psychoanalytic psychotherapy',I['psicoterapia']),('<h3>Children, adolescents',I['giovani']),('<h3>Freudian psychodrama groups',I['gruppi']),('<h3>Psychodiagnostic assessment',I['psicodiagnosi']),('<h3>Work and training',I['lavoro'])])
intl_h_en='''<div style="background:#F1DFCB"><div class="wrap">
<p class="eyebrow">International activity</p>
<h2 class="h2" style="margin-top:12px">My work beyond borders</h2>
<p class="p">My work doesn&#8217;t stop at the practice door: for years I have brought analytical psychodrama and projective psychology to universities, conferences and scientific societies in several countries. Here are the most recent milestones.</p>
<div class="trio">
<figure><img src="img/p2026-intervento.jpg" alt="Antonio Cervigni speaking at the NACIACP conference, Gautam Buddha University, 2026" loading="lazy"><figcaption>Gautam Buddha University, Greater Noida, April 2026</figcaption></figure>
<figure><img src="img/p2020-intervento.jpg" alt="Antonio Cervigni speaking at the projective psychology conference, SGT University, 2020" loading="lazy"><figcaption>SGT University, 2020</figcaption></figure>
<figure><img src="img/p2024-workshop.jpg" style="object-position:center 8%" alt="Antonio Cervigni at the analytical psychodrama workshop sign, Hindustan Institute, Mathura, 2024" loading="lazy"><figcaption>Hindustan Institute, Mathura, November 2024</figcaption></figure>
</div>
<p><a class="btn btn1" href="internazionale.html">Discover the international activity</a></p>
</div></div>
'''
when_en='''<div class="wrap" id="percorsi-e-situazioni">
<p class="eyebrow">When to come to me</p>
<h2 class="h2" style="margin-top:12px">Situations where I can help</h2>
<p class="p">You don&#8217;t need a precise problem to start: often it begins with a discomfort that doesn&#8217;t have a name yet. These are the situations people most often come to me for, but the list isn&#8217;t closed.</p>
<div class="when">
<div><h3>Adults</h3><ul>
<li>Anxiety, panic attacks, stress and feeling overwhelmed</li>
<li>Sadness, lack of drive, low mood</li>
<li>Fears, phobias and situations one tends to avoid</li>
<li>Recurring thoughts, rituals, a need for control</li>
<li>Insomnia and stress-related physical symptoms</li>
<li>Times of transition: work, separations, bereavement, relocation</li>
<li>Self-esteem, insecurity, perfectionism and guilt</li>
<li>Relationship with food and with one&#8217;s body</li>
<li>Difficult past experiences that still make themselves felt</li>
<li>Important decisions, a sense of emptiness, questions about oneself</li>
</ul></div>
<div><h3>Pre-teens and teenagers</h3><ul>
<li>School difficulties, motivation and study method</li>
<li>Choosing a secondary school or university</li>
<li>Peer relationships, bullying and cyberbullying</li>
<li>Managing emotions and the relationship with parents</li>
<li>Anxiety, sadness, anger and mood swings</li>
<li>Isolation, social withdrawal, school refusal</li>
<li>Relationship with the body, with food and with self-image</li>
<li>Excessive use of phone, social media and video games</li>
<li>Identity, first loves and self-discovery</li>
</ul></div>
<div><h3>Children</h3><ul>
<li>Tantrums, anger, fears and sleep disturbances</li>
<li>Separation anxiety and difficulty letting go of parents</li>
<li>Attention and learning difficulties</li>
<li>Shyness, silence, difficulty with peers</li>
<li>Starting school and moving between school stages</li>
<li>Parents&#8217; separation, bereavement, the birth of a sibling</li>
<li>Eating disturbances, bedwetting, difficulty with toilet training</li>
</ul></div>
<div><h3>Couples</h3><ul>
<li>Recurring conflicts and difficulty communicating</li>
<li>Crises, distance, infidelity and broken trust</li>
<li>Jealousy, emotional dependency, loneliness as a couple</li>
<li>Difficulties with intimacy and sexuality</li>
<li>The birth of a child and the changes it brings to the couple</li>
<li>Separation and life after separation</li>
<li>Finding a new way of being together, or of parting with respect</li>
</ul></div>
<div><h3>Parents and families</h3><ul>
<li>Guidance for parents on how to support their children</li>
<li>Support during difficult moments with a child</li>
<li>Families in crisis, separations and blended families</li>
<li>Bereavement and illness in the family</li>
<li>Conflicts between generations and relationships with elderly parents</li>
<li>Parenting: doubts, exhaustion, a sense of inadequacy</li>
</ul></div>
<div><h3>Work, sport and groups</h3><ul>
<li>Work-related stress, burnout, conflicts within work teams</li>
<li>Workplace listening desks and team training</li>
<li>Performance anxiety and managing pressure, including in sport</li>
<li>Young athletes, parents and coaches</li>
<li>Psychodrama groups for teenagers and adults: staging what is lived out in relationships</li>
<li>To take part, write to me: we&#8217;ll meet and decide together whether the group is right for you: <a href="psicodramma.html">discover psychodrama</a></li>
</ul></div>
</div>
<p class="p" style="margin-top:20px">If you don&#8217;t see yourself in any of these, write to me anyway: we&#8217;ll talk about it together.</p>
<p><a class="btn btn1" href="contatti.html">Request a first meeting</a></p>
</div>
'''
faq_en='''<div class="wrap" id="faq">
<p class="eyebrow">Before writing to me</p>
<h2 class="h2" style="margin-top:12px">The questions I&#8217;m asked most often</h2>
<div class="faq">
<details><summary>How do I know if I need a psychologist?</summary><p>If you feel something is wrong, you may already know it. It can be a symptom you don&#8217;t recognise as your own, one that, like an &laquo;intimate stranger&raquo;, stays by your side every day: anxiety, sadness, a fear, a gesture that repeats itself without your knowing why. You don&#8217;t need a reason that feels &laquo;serious enough&raquo;: if something has been weighing on you for a while, it&#8217;s worth talking about. That&#8217;s exactly what the first meeting is for: understanding together what it&#8217;s about.</p></details>
<details><summary>What happens at the first meeting?</summary><p>We get to know each other. You tell me what brings you to me, in your own words and at your own pace. I listen, explain how I work, and together we see whether and how to continue. I ask for no commitment.</p></details>
<details><summary>How long does a course of therapy last?</summary><p>There&#8217;s no single length that fits everyone. Some situations call for just a few meetings, others for longer work. We decide together, and revisit it as we go.</p></details>
<details><summary>How does it work if the request is about my child?</summary><p>We start with the parents: we talk about it together first, with the parents&#8217; consent, and then I meet the child or young person. Parents keep an important place, but the child&#8217;s own space remains theirs and confidential.</p></details>
<details><summary>Do I need to know how to act, for psychodrama?</summary><p>No, you don&#8217;t need to be an actor or know how to act. In the group, what you live through is staged, through play and with others, and you can start just by watching. I run groups for teenagers and adults in my practice. To take part, write to me, we&#8217;ll meet, talk about it and decide together whether it&#8217;s right for you; then you join the group.</p></details>
<details><summary>Does what I say stay confidential?</summary><p>Yes. Professional secrecy is a binding obligation of my work. In the contact form I only ask for what&#8217;s necessary to reply to you: your story is told in person, in my practice.</p></details>
</div>
<p class="p" style="margin-top:22px">Have another question? Write to me, I&#8217;ll be glad to answer.</p>
<p><a class="btn btn1" href="contatti.html">Write to me</a></p>
</div>
'''
steps_en=f'''<div class="wrap" style="padding-top: 56px; padding-bottom: 56px">
<h2 class="h2">How to make an appointment</h2>
<div class="grid steps">
<div class="card"><b>1</b><h3>Write or call me</h3><p>A short message or a phone call is enough: tell me who you are and what brings you to seek help. If it concerns a child, let&#8217;s first talk about it with the parents.</p></div>
<div class="card"><b>2</b><h3>The first meeting</h3><p>We meet at the practice in Pollenza to get to know each other. You tell your story at your own pace, I listen and explain how I work, with no commitment.</p></div>
<div class="card"><b>3</b><h3>We decide together</h3><p>If the approach convinces you, we define the path together: individual sessions, a psychodrama group, or work with the family.</p></div>
</div>
</div>
'''
steps_en=put(steps_en,[('<b>1</b>',I['passo1']),('<b>2</b>',I['passo2']),('<b>3</b>',I['passo3'])])
band_en=f'''<div style="background:#1F3A3D;color:#F6F3EC"><div class="wrap" style="align-items:flex-start">
<h2 class="h2">Let&#8217;s talk</h2>
<p class="p">If something you&#8217;ve read speaks to you, write or call me. The first meeting is a chance to get to know each other and decide together how to proceed.</p>
<div class="btns"><a class="btn btn2" style="background:#F6F3EC;color:#1F3A3D;border-color:#F6F3EC" href="tel:{TEL}">Call +39 351 866 6942</a><a class="btn btn2" style="border-color:#F6F3EC;color:#F6F3EC" href="{WA}">Write on WhatsApp</a><a class="btn btn2" style="border-color:#F6F3EC;color:#F6F3EC" href="mailto:{MAIL}">Email</a></div>
</div></div>
'''
jsonld_en='<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"Dr. Antonio Cervigni - Psychologist and Psychotherapist","url":"https://www.antoniocervigni.it/en/","description":"Developmental and educational psychologist, psychotherapist, psychodrama practitioner and psychoanalyst in Pollenza (Macerata), Italy.","telephone":"+393518666942","email":"'+MAIL+'","address":{"@type":"PostalAddress","streetAddress":"Contrada Potenza 34, Fraz. Rotelli","addressLocality":"Pollenza","addressRegion":"MC","addressCountry":"IT"},"sameAs":["'+FB+'","'+IG+'","'+LI+'"]}</script>\n'
faq_ld_en='<script type="application/ld+json">{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "How do I know if I need a psychologist?", "acceptedAnswer": {"@type": "Answer", "text": "If you feel something is wrong, you may already know it. It can be a symptom you don\'t recognise as your own that stays with you every day: anxiety, sadness, a fear, a repeating gesture. You don\'t need a reason that feels serious enough: if something has been weighing on you, it\'s worth talking about."}}, {"@type": "Question", "name": "What happens at the first meeting?", "acceptedAnswer": {"@type": "Answer", "text": "We get to know each other. You tell me what brings you to me, in your own words and at your own pace. I listen, explain how I work, and together we see whether and how to continue."}}, {"@type": "Question", "name": "How long does a course of therapy last?", "acceptedAnswer": {"@type": "Answer", "text": "There is no single length that fits everyone. Some situations call for just a few meetings, others for longer work. We decide together."}}, {"@type": "Question", "name": "How does it work if the request is about my child?", "acceptedAnswer": {"@type": "Answer", "text": "We start with the parents, then I meet the child or young person. The child\'s own space remains theirs and confidential."}}, {"@type": "Question", "name": "Do I need to know how to act, for psychodrama?", "acceptedAnswer": {"@type": "Answer", "text": "No, you do not need to be an actor. In the group, what you live through is staged through play and with others."}}, {"@type": "Question", "name": "Does what I say stay confidential?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. Professional secrecy is a binding obligation of my work."}}]}</script>'

page_i18n('index.html',"en","Antonio Cervigni · Psychologist, psychotherapist and psychodrama practitioner · Pollenza (Macerata)","Developmental and educational psychologist, psychotherapist, psychodrama practitioner and psychoanalyst. Practice in Pollenza (Macerata), Italy: pathways for children, adolescents, adults and families.",sec(hero_en,'#F6F3EC')+sec(quotes_en,'#ECE6D9')+sec(perc_en,'#DCE7E0')+sec(when_en,'#E7E9F0')+intl_h_en+sec(steps_en,'#F6F3EC')+sec(faq_en,'#F2E3DC')+band_en,jsonld_en+faq_ld_en)

chi_en='''<div style="background: #ECE6D9"><div class="wrap">
<h1 class="h2">About me</h1>
<p class="p">My name is Antonio Cervigni and I am a developmental and educational psychologist, a psychotherapist with a Lacanian psychoanalytic orientation, and a Freudian psychodrama practitioner. In my practice in Pollenza I meet children, adolescents, adults and families, in individual work and in groups where speech also finds its way through play and the scene.</p>
<p class="p">My path began in clinical work with children, at the Policlinico Umberto I in Rome, and led to Lacanian psychoanalysis and Freudian psychodrama, which I trained in at Macerata with the Centre Paul Lemoine and with ICLES. For more than fifteen years I have practised in Pollenza and I run analytical psychodrama groups.</p>
<p class="p">What ties my work together is speech, and the space in which it can arise: the practice, the group, the scene. That is why I also bring psychodrama outside the practice: into companies, with the psychological listening desk for Cosmari&#8217;s employees and courses for teams and apprentices at Confindustria Macerata and Confartigianato.</p>
<p class="p">I chair the ASD Macerata Boxing Club, and in my work I bring psychology and sport together: training, the group and the confrontation with one&#8217;s own limits are spaces where a person&#8217;s growth becomes visible.</p>
<p class="p">I trained in the <a href="test-sis.html">SIS test (Somatic Inkblot Series)</a> with Dr. B.L. Dubey, president of the Somatic Inkblot Society. Since 2018 I have been the Society&#8217;s Italian manager, now its national director, and editorial consultant for the <i>Journal of Projective Psychology &amp; Mental Health</i>. I have brought analytical psychodrama to India, speaking and leading workshops at clinical psychology conferences, and my involvement keeps growing: in November 2026 I was a guest of the SEPT in Paris, the Soci&eacute;t&eacute; d&#8217;&eacute;tudes du psychodrame pratique et th&eacute;orique, to talk about this very experience. More on the <a href="internazionale.html">International activity</a> page.</p>
<p class="p">During Covid I created and hosted &laquo;Restiamo in contatto&raquo;, a live online programme: twice a week I hosted a fellow psychologist and we discussed topics in psychology. It was very popular.</p>
<p class="p">If you are thinking of asking for help, for yourself or for a child, the first step is simple: write or call me.</p>
<div class="btns"><a href="tel:+393518666942" style="display: inline-block; box-sizing: border-box; min-height: 48px; padding: 12px 28px; border-radius: 4px; font-weight: 500; text-decoration: none; background: #1F3A3D; color: #F6F3EC">Call +39 351 866 6942</a><a href="mailto:''' + MAIL + '''" style="display: inline-block; box-sizing: border-box; min-height: 48px; padding: 12px 28px; border-radius: 4px; font-weight: 500; text-decoration: none; border: 1px solid #1F3A3D">Email me</a></div>
</div></div>
'''
page_i18n('chi-sono.html',"en","About me · Antonio Cervigni, psychologist and psychotherapist","The path and training of Dr. Antonio Cervigni: Lacanian psychoanalysis, Freudian psychodrama, clinical work with children, adolescents and adults, training and international activity.",chi_en+band_en)

come_en='''<div class="wrap" style="padding-top: 40px; padding-bottom: 40px">
<p class="eyebrow">My way of working</p>
<h1 class="h2" style="font-size: clamp(36px, 8vw, 52px); margin-top: 12px">How I work</h1>
<p class="p lead" style="font-size: 20px; max-width: 780px; margin-bottom: 56px">The psychoanalysis I practise began with Freud and was renewed by Jacques Lacan. Behind the names lies a simple idea: <strong>each of us is different from everyone else</strong>, and no single recipe works for all. That&#8217;s why I don&#8217;t offer you a method to apply, but <strong>a place to be heard</strong>.</p>
'''+how('1','','persona','A person, not a case',"I don&#8217;t try to fit you into a diagnosis or a manual. Words like anxiety, sadness or anger have <strong>different histories in each of us</strong>. The work begins by asking you to tell, <strong>in your own words and at your own pace</strong>, what brings you to me.")+how('2',' r','sintomo','The symptom has something to say',"Many people arrive with something they feel is foreign to them: anxiety, a recurring thought, a discomfort that has no explanation. It is like <strong>a guest living in your house</strong> without your knowing why. I don&#8217;t treat it only as an enemy to eliminate; I listen to it as <strong>a message no one has yet deciphered</strong>. Understanding what it says often changes the way it is lived.")+how('3','','parola','The word that heals',"When we speak, we always say more than we think we are saying: a hesitation, a slip of the tongue, a phrase that keeps returning, a dream. This is what we call the <strong>unconscious</strong>. It is not a mysterious place; it is <strong>what we know without knowing that we know it</strong>, and it makes itself heard in our words. In sessions I also listen to what your words say without your meaning them to.")+how('4',' r','desiderio','Desire',"We often suffer because we live for what others expect of us. We try to understand <strong>what you truly desire</strong>. Desire arises from a <strong>lack</strong>, and feeling that something is missing is not a flaw: it is what makes us move, love, create. The work is not to fill the gap, but to learn to inhabit it less painfully.")+how('5','','strada','No single recipe',"I don&#8217;t tell you what to do with your life, and I don&#8217;t promise happiness. I accompany you in <strong>finding your own way</strong>. The pace isn&#8217;t the same for everyone: some paths are short, others longer, and <strong>we talk about it together</strong> as we go.")+how('6',' r','studio','In the practice',"I meet adults and adolescents in <strong>sessions</strong>. With children, <strong>play and drawing</strong> are how they tell their story, and that is how I listen to them. In <strong>psychodrama groups</strong> we stage what is hard to put into words. <strong>You don&#8217;t need to know anything about psychoanalysis</strong> to begin: it&#8217;s enough to want to understand what isn&#8217;t working.")+'''<p class="p" style="font-size: 20px; margin-top: 8px">If any of this speaks to you, write or call me.</p>
<div class="btns" style="margin-top: 20px"><a class="btn btn1" href="contatti.html">Request a first meeting</a><a class="btn btn2" href="psicodramma.html">Discover psychodrama</a></div>
</div>
'''
page_i18n('come-lavoro.html',"en","How I work · Antonio Cervigni, psychoanalytically-oriented psychotherapist","How I work: listening, the symptom, the word and desire in psychoanalysis, explained simply by Dr. Antonio Cervigni.",come_en+band_en)

sis_en='''<div class="wrap" style="padding-top: 40px; padding-bottom: 40px">
<p class="eyebrow">Somatic Inkblot Series</p>
<h1 class="h2" style="font-size: clamp(36px, 8vw, 52px); margin-top: 12px">The SIS test: when images speak of the body</h1>
<p class="p lead" style="font-size: 20px; max-width: 780px; margin-bottom: 56px">The SIS, Somatic Inkblot Series, is a <strong>projective test</strong>: a series of blot images, similar to the better-known Rorschach test, that I simply ask you to look at. It was devised by American psychiatrist <strong>Wilfred A. Cassell</strong> and spread around the world thanks to the work of <strong>Dr. B.L. Dubey</strong> and the Somatic Inkblot Society.</p>
'''+how('1','','sis_corpo','What makes it different',"Its images recall the body: shapes that may resemble a face, a heart, an embrace, a wound. Because of this, they easily bring out <strong>what the body carries and that words struggle to name</strong>.")+how('2',' r','sis_svolge','How it works',"You look at the images one at a time and say what you see in them. <strong>There are no right or wrong answers</strong>, and no preparation is needed. It exists in several versions: a set of 20 cards, a set of 62 images, and a video version, which can also be given to a group.")+how('3','','sis_sogno','What it is for',"It helps me get to know you faster and more deeply than questions alone would. But above all, it opens up speech: an image that strikes you works <strong>like a dream</strong>, and from there the telling begins. I use it both for assessment and within the therapeutic process itself.")+how('4',' r','sis_rivista','Why with me',"I trained in the SIS directly with Dr. B.L. Dubey, who is now in Ohio and with whom I remain <strong>in close contact</strong>. I am <strong>the only person in Italy representing the Somatic Inkblot Society</strong>, of which I am national director, and I am editorial consultant for the <i>Journal of Projective Psychology &amp; Mental Health</i>.")+'''<p class="p" style="font-size: 20px; margin-top: 8px">If you want to know more, or are a colleague interested in SIS training, write to me.</p>
<div class="btns" style="margin-top: 20px"><a class="btn btn1" href="contatti.html">Write to me</a><a class="btn btn2" href="formazione.html">Training for colleagues</a><a class="btn btn2" href="internazionale.html">International activity</a></div>
</div>
'''
sis_en=re.sub(r'<p class="p lead"[^>]*>(.*?)</p>', lambda m:'<div class="how r" style="margin-bottom:64px">'+W['sis_tavola']+'<div><p class="lead" style="font-size:20px;line-height:1.65">'+m.group(1)+'</p></div></div>', sis_en, count=1, flags=re.S)
page_i18n('test-sis.html',"en","The SIS test (Somatic Inkblot Series) · Dr. Antonio Cervigni","What the SIS test (Somatic Inkblot Series) is, how it works and what it is for. Antonio Cervigni is the Italian national director of the Somatic Inkblot Society.",sis_en+band_en)

for_en='''<div class="wrap" style="padding-top: 40px; padding-bottom: 40px">
<p class="eyebrow">For colleagues</p>
<h1 class="h2" style="font-size: clamp(36px, 8vw, 52px); margin-top: 12px">Training and supervision</h1>
<p class="p lead" style="font-size: 20px; max-width: 780px; margin-bottom: 56px">Alongside clinical work, I pass on what I have learned to <strong>psychologists, psychotherapists and doctors</strong>, in Italy and abroad.</p>
'''+how('1','','for_supervisione','Supervision groups using psychodrama',"I run supervision groups for <strong>psychologists in training</strong>. Here, the case isn&#8217;t just recounted: <strong>it is staged</strong>. It is a way of learning the profession through experience, not only through theory.")+how('2',' r','for_scena','How it works',"Whoever brings a case chooses a moment of the work with the patient that is puzzling them: a difficult session, a silence, a phrase they don&#8217;t know how to take. The group helps them play it out. Through <strong>role reversal</strong>, the clinician briefly takes the patient&#8217;s place and feels, from the inside, what they couldn&#8217;t see from their own position. Then it is discussed together.")+how('3','','strada','What you learn',"Playing out an encounter reveals what slips away in the telling: <strong>the clinician&#8217;s own position</strong>, what the patient makes them feel, the point where the work got stuck. There are no recipes or judgments to be found: each person finds <strong>their own way of being in the therapeutic relationship</strong>. Cases are presented anonymously, and what happens in the group stays in the group.")+how('4',' r','for_aula','SIS test workshops',"I run <strong>training workshops on the Somatic Inkblot Series</strong>. The first in Italy took place in Pollenza in 2018, together with Dr. B.L. Dubey. <a href=\"test-sis.html\">Discover what the SIS test is</a>.")+how('5','','for_team','Analytical psychodrama workshops',"I lead <strong>demonstration and pre-conference workshops</strong>, like those held at Indian universities, to introduce the method to those who have never encountered it.")+'''<p class="p" style="font-size: 20px; margin-top: 8px">If you would like to join a supervision group, write to me: we&#8217;ll talk and I&#8217;ll explain how it works.</p>
<div class="btns" style="margin-top: 20px"><a class="btn btn1" href="contatti.html">Write to me</a><a class="btn btn2" href="psicodramma.html">Discover psychodrama</a></div>
</div>
'''
page_i18n('formazione.html',"en","Training and supervision for psychologists · Dr. Antonio Cervigni","Supervision groups using psychodrama for psychologists in training, SIS test workshops and analytical psychodrama workshops.",for_en+band_en)

psi_en='''<div style="background: #ECE6D9"><div class="wrap">
<div class="eyebrow">My method</div>
<h1 class="h2">Freudian psychodrama: what it is</h1>
<p class="p">Freudian psychodrama, also called psychoanalytic psychodrama, was born in France with Paul and Eug&eacute;nie Lemoine, students of Lacan. It takes the staging from Moreno&#8217;s psychodrama and puts it in the service of psychoanalysis. It is group work, but the focus always remains on the individual person and their own story.</p>
<div class="cols">
<div><h3 class="h3">How it works</h3><p class="pp">The group is small and led by two therapists. Whoever wishes proposes a scene: a memory, a conflict, a dream, an image. They choose who among those present will play the characters, and the scene is played out, without a script. There is no result to achieve and no advice to receive: it is played, and then one listens to what the play has brought out.</p></div>
<div><h3 class="h3">What sets it apart</h3><p class="pp">Unlike psychodrama that focuses on action and catharsis, here the scene is a way of freely associating with the body and with others. What happens in the play, and in the relationship with those who play it with you, becomes material for psychoanalytic work: the transference, that is, the way you relive in your present relationships those that have marked you.</p></div>
<div><h3 class="h3">Who it is for</h3><p class="pp">For adolescents and adults who wish to work on their own experience, for people in recovery paths, for practitioners and professionals in training and supervision, for actors and work teams. No theatrical talent is needed: what&#8217;s needed is the willingness to engage, at your own pace.</p></div>
</div>
</div></div>
'''
psi_en=put(psi_en,[('<h3 class="h3">How it works',I['scena']),('<h3 class="h3">What sets it apart',I['distingue']),('<h3 class="h3">Who it is for',I['rivolge'])])
dove_en=f'''<div class="wrap">
<h2 class="h2">Where I practise it</h2>
<p class="p">I have run it for years in my practice in Pollenza, for adolescents and adults. I also use it in supervision and in actor training at the Accademia Platafisica in Macerata, and in courses for teams and apprentices at companies and trade associations, to work on communication and stress management. I have also brought analytical psychodrama to training workshops for doctors and psychologists in India.</p>
<h2 class="h2" style="margin-top:40px">Joining a group</h2>
<p class="p">I always run psychodrama groups. If you&#8217;d like to join, write or call me: we&#8217;ll meet, talk about it and decide together whether it&#8217;s right for you; then you join the group.</p>
<div class="btns"><a class="btn btn1" href="{WA}">Write on WhatsApp</a><a class="btn btn2" href="mailto:{MAIL}">Email me</a><a class="btn btn2" href="tel:{TEL}">Call</a><a class="btn btn2" href="internazionale.html">International activity</a></div>
</div>
'''
page_i18n('psicodramma.html',"en","Freudian psychodrama · Antonio Cervigni","What Freudian (psychoanalytic) psychodrama is, how a session works and who it is for. Groups in Pollenza (Macerata) with Dr. Antonio Cervigni.",psi_en+dove_en+band_en)

intl_en='''<div id="internazionale" style="background: #1F3A3D; color: #F6F3EC"><div class="wrap">
<div style="font-size: 14px; letter-spacing: 5px; text-transform: uppercase; color: #E8B48F; font-weight: 500">International activity</div>
<h1 class="h2">From the Marche to India</h1>
<p class="p">I am the Italian national director of the SIS Society (Somatic Inkblot Society), an international scientific society that promotes projective techniques and the <i>Journal of Projective Psychology &amp; Mental Health</i>, for which I am editorial consultant. Since 2018 I have taken part in conferences and workshops in India, bringing analytical psychodrama, and in Italy I help make the Somatic Inkblot Series known: here are the milestones, with some images.</p>
<div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">November 2026</div><div class="tx"><b>Paris (France).</b> Guest of the SEPT, the Soci&eacute;t&eacute; d&#8217;&eacute;tudes du psychodrame pratique et th&eacute;orique, to talk about my experience of psychodrama in India.<div class="gal"><img src="img/p2026-sept-conferenza.jpg" alt="SEPT study day in Paris, November 2026" loading="lazy"><img src="img/p2026-sept-gruppo.jpg" alt="With colleagues from the SEPT in Paris, November 2026" loading="lazy"><img src="img/p2026-sept-casa.jpg" alt="A relaxed moment with SEPT colleagues, Paris, November 2026" loading="lazy"></div></div></div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">April 2026</div><div class="tx"><b>Greater Noida (India).</b> 51st national conference of the Indian Association of Clinical Psychologists (NACIACP) at Gautam Buddha University, April 9-11, dedicated to &laquo;Expanding Horizons of Clinical Psychology in the Era of AI across Healthcare Settings&raquo;. I took part with talks from the podium and in debate with young psychologists.<div class="gal"><img src="img/p2026-intervento.jpg" alt="Antonio Cervigni at the podium of the 51st NACIACP, Gautam Buddha University, April 2026" loading="lazy"><img src="img/p2026-domande.jpg" alt="Antonio Cervigni in dialogue with the audience during the 51st NACIACP" loading="lazy"></div></div></div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">28 Nov &ndash; 1 Dec 2024</div><div class="tx"><b>Mathura and Agra (India).</b> On November 28 I led the pre-conference workshop &laquo;Analytical Psychodrama and Hypnotic Relaxation&raquo; at the Hindustan Institute of Management &amp; Computer Studies in Farah (Mathura), with Dr. B.L. Dubey and Dr. Naveen Gupta. From November 29 to December 1 I took part in the 11th International Conference of the Somatic Inkblot Society (ICSIS 2024), organised by the Institute of Mental Health and Hospital in Agra on &laquo;Use of Projective Tests in Promoting Mental Health&raquo;. In the programme I am listed as psychologist, psychotherapist, psychodrama practitioner, Italian Manager and Editorial Consultant for the SIS.<div class="gal"><img src="img/p2024-workshop.jpg" alt="At the workshop sign for analytical psychodrama in Farah, Mathura, November 2024" loading="lazy"><img src="img/p2024-icsis.jpg" alt="At the banner of the 11th International Conference of the Somatic Inkblot Society, Agra, 2024" loading="lazy"><img src="img/p2024-imh.jpg" alt="Meeting with colleagues of the Institute of Mental Health and Hospital in Agra, November 2024" loading="lazy"></div></div></div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">January 2020</div><div class="tx"><b>Mathura and Gurugram (India).</b> On January 27 I led the workshop &laquo;Role of Psychotherapy in Depression&raquo; at the Hindustan Institute of Management &amp; Computer Studies, in collaboration with the SIS. On January 29 I led the psychodrama workshop at the pre-conference of the International Conference on Projective Psychology (ICPP 2020), at SGT University in Gurugram, organised by the Faculty of Behavioural Sciences with the Somatic Inkblot Society. At the end I received a certificate of appreciation.<div class="gal"><img src="img/p2020-gruppo.jpg" alt="Psychodrama workshop group at ICPP 2020, SGT University" loading="lazy"><img src="img/p2020-cerchio.jpg" alt="Psychodrama circle session during the workshop, January 2020" loading="lazy"><img src="img/p2020-intervento.jpg" alt="Speaking at the podium of ICPP 2020" loading="lazy"><img src="img/p2020-premio.jpg" alt="Receiving a recognition during ICPP 2020" loading="lazy"><img src="img/p2020-attestato.jpg" alt="Certificate of appreciation from SGT University for the psychodrama workshop, January 29, 2020" loading="lazy"><img src="img/p2020-mathura.jpg" alt="Workshop at the Hindustan Institute in Mathura, January 27, 2020" loading="lazy"></div></div></div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">May 2018</div><div class="tx"><b>Pollenza (Italy).</b> Lecturer, with Dr. B.L. Dubey, of the training workshop on the Somatic Inkblot Series for psychologists, psychotherapists and physicians.</div></div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">February 2018</div><div class="tx"><b>Greater Noida (India).</b> 44th NACIACP, in the golden jubilee year of the Indian Association of Clinical Psychologists, at Gautam Buddha University, February 23-25, as Faculty / Resource Person, presenting my study &laquo;Therapeutic Intervention through SIS Imagery: Two Case Studies&raquo;.<div class="gal"><img src="img/p2018-badge.jpg" alt="Faculty / Resource Person badge at the 44th NACIACP, February 2018" loading="lazy"><img src="img/p2018-relatore.jpg" alt="Presentation at the podium of the 44th NACIACP, Gautam Buddha University" loading="lazy"><img src="img/p2018-panel.jpg" alt="Plenary session on obsessive-compulsive disorder at the 44th NACIACP" loading="lazy"><img src="img/p2018-colleghi.jpg" alt="With a colleague at the 44th NACIACP, February 2018" loading="lazy"></div></div></div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">2013</div><div class="tx"><b>Publication.</b> &laquo;Therapeutic intervention through SIS imagery: two case studies&raquo;, in the <i>Journal of Projective Psychology &amp; Mental Health</i>.</div></div>
</div>
</div></div>
<div class="wrap" style="padding-bottom: 96px">
<h2 class="h2">Let&#8217;s talk</h2>
<p class="p">For a first meeting, write or call me: I&#8217;ll reply as soon as possible.</p>
<p class="p">Phone: <a href="tel:+393518666942">+39 351 866 6942</a><br>Email: <a href="mailto:''' + MAIL + '''">''' + MAIL + '''</a><br>Practice: Contrada Potenza 34, Fraz. Rotelli, Pollenza (MC), Italy</p>
<div><a href="https://share.google/MHg5bbZPF2NxSPYgF" target="_blank" rel="noopener" style="display: inline-block; box-sizing: border-box; min-height: 48px; padding: 12px 28px; background: #1F3A3D; color: #F6F3EC; text-decoration: none; border-radius: 4px; font-weight: 500">How to reach me</a></div>
<p class="p" style="display: flex; flex-wrap: wrap; gap: 24px"><a href="https://www.facebook.com/DottAntonioCervigni">Facebook</a><a href="https://www.instagram.com/dottantoniocervigni/">Instagram</a><a href="https://www.linkedin.com/in/antonio-cervigni-87541028/">LinkedIn</a></p>
<p class="p" style="font-size: 14px; color: #4A5F61">Dr. Antonio Cervigni &middot; Psychologist, Psychotherapist, Psychodrama practitioner &middot; Registered with the <a href="https://ordinepsicologilazio.it/albo/antoniocervigni" target="_blank" rel="noopener">Register of Psychologists of Lazio</a>, no. 15877</p>
</div>
'''
page_i18n('internazionale.html',"en","International activity · Dr. Antonio Cervigni","Antonio Cervigni's international activity: conferences, workshops and congresses in India and Europe with the Somatic Inkblot Society and the SEPT.",intl_en)

cont_en=f'''<div class="wrap" style="padding-top: 24px">
<h1 class="h2" style="font-size: 52px">Contact</h1>
<p class="p">For a first meeting, write or call me: I&#8217;ll reply as soon as possible. If the request is about a child, please contact me yourself as the parent, and let&#8217;s first talk about it together.</p>
<div class="btns"><a class="btn btn1" href="tel:{TEL}">Call +39 351 866 6942</a><a class="btn btn2" href="{WA}">Write on WhatsApp</a><a class="btn btn2" href="mailto:{MAIL}">Email me</a><a class="btn btn2" href="#modulo">Fill in the form</a></div>
<div class="grid" style="margin-top: 24px">
<div class="card"><h3>Practice</h3><p>Contrada Potenza 34, Fraz. Rotelli<br>Pollenza (MC), Italy</p><p style="margin-top: 14px"><a class="btn btn2" href="{MAPS}" target="_blank" rel="noopener">How to reach me</a></p></div>
<div class="card"><h3>Hours</h3><p>Monday to Friday, by appointment.</p><p style="margin-top: 10px">If you need other times, including Saturday morning, write to me and we&#8217;ll find a solution together.</p></div>
<div class="card"><h3>Contact details</h3><p>Phone: <a href="tel:{TEL}">+39 351 866 6942</a><br>Email: <a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div class="card"><h3>Online</h3><p><a href="{FB}">Facebook</a><br><a href="{IG}">Instagram</a><br><a href="{LI}">LinkedIn</a></p></div>
</div>
</div>
'''
form_en=f'''<div class="wrap" id="modulo" style="padding-top: 24px; padding-bottom: 8px">
<h2 class="h2">Write me a message</h2>
<p class="p">Fill in the form and I&#8217;ll reply as soon as possible. A few lines are enough: we&#8217;ll tell your story in person, at my practice.</p>
<form class="cform" action="https://formsubmit.co/{MAIL}" method="post">
<input type="hidden" name="_subject" value="Request from antoniocervigni.it (EN)">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="_next" value="https://www.antoniocervigni.it/en/grazie.html">
<div><label for="f-nome">First name *</label><input id="f-nome" name="nome" type="text" autocomplete="given-name" required maxlength="80"></div>
<div><label for="f-cognome">Last name *</label><input id="f-cognome" name="cognome" type="text" autocomplete="family-name" required maxlength="80"></div>
<div><label for="f-email">Email *</label><input id="f-email" name="email" type="email" autocomplete="email" required maxlength="120"></div>
<div><label for="f-tel">Phone *</label><input id="f-tel" name="telefono" type="tel" autocomplete="tel" required maxlength="40"></div>
<div class="full"><label for="f-tipo">Type of request *</label><select id="f-tipo" name="tipo" required>
<option value="" selected disabled>Choose&#8230;</option>
<option>Individual session for adults</option>
<option>Session for a teenager</option>
<option>Session for a child</option>
<option>Couples session</option>
<option>Consultation for parents or family</option>
<option>Psychodrama group</option>
<option>Work, training or collaborations</option>
<option>Other</option></select></div>
<div class="full"><label for="f-msg">Message *</label><textarea id="f-msg" name="messaggio" required maxlength="3000"></textarea></div>
<p class="note full">Please don&#8217;t include clinical details or health data in the message: we&#8217;ll talk about that in person, protected by professional secrecy.</p>
<div class="hp" aria-hidden="true"><label>Do not fill in this field<input name="_honey" type="text" tabindex="-1" autocomplete="off"></label></div>
<label class="chk full"><input type="checkbox" name="consenso" value="1" required><span>I have read the <a href="privacy.html" target="_blank" rel="noopener">privacy policy</a> and consent to the processing of my data so that I can be contacted.</span></label>
<div class="full"><button class="btn btn1" type="submit">Send message</button></div>
</form>
</div>
'''
page_i18n('contatti.html',"en","Contact · Antonio Cervigni, psychologist in Pollenza (Macerata)","How to make an appointment with Dr. Antonio Cervigni: phone, email and practice address in Pollenza (Macerata), Italy.",cont_en+form_en+steps_en)

grazie_en=f'''<div class="wrap" style="padding-top: 56px; padding-bottom: 96px; max-width: 760px">
<h1 class="h2" style="font-size: 48px">Message sent</h1>
<p class="p">Thank you, I&#8217;ve received your message and will reply as soon as possible. If it&#8217;s urgent, you can also call me at <a href="tel:{TEL}">+39 351 866 6942</a> or write to me on <a href="{WA}">WhatsApp</a>.</p>
<p style="margin-top: 28px"><a class="btn btn1" href="index.html">Back to the site</a></p>
</div>
'''
page_i18n('grazie.html',"en","Message sent · Antonio Cervigni","Thank you for your message.",grazie_en,'<meta name="robots" content="noindex">')

priv_en=f'''<div class="wrap" style="padding-top: 40px; padding-bottom: 96px">
<h1 style="margin: 0; font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: 52px; line-height: 1.1">Privacy policy</h1>
<p class="p" style="font-size: 14px; color: #4A5F61">Pursuant to Articles 13 and 14 of Regulation (EU) 2016/679 (GDPR). Last updated: 12 November 2026. This is a courtesy translation; the Italian version is the legally binding text.</p>
<h2 class="h2" style="font-size: 28px; margin-top: 16px">Data controller</h2><p class="p">The data controller is Dr. Antonio Cervigni, psychologist and psychotherapist, with practice at Contrada Potenza 34, Fraz. Rotelli, Pollenza (MC), Italy. For any request about your data you can write to <a href="mailto:{MAIL}">{MAIL}</a> or call <a href="tel:{TEL}">+39 351 866 6942</a>.</p><h2 class="h2" style="font-size: 28px; margin-top: 16px">What data I process through the site</h2><p class="p">The site is informational: it has no registrations or restricted areas. It has a contact form, through which I process the data you send me voluntarily: first name, last name, email, phone, type of request and message text. I process the same data if you write or call me to request a first meeting, and the technical browsing data (for example the IP address and access time) that the hosting provider logs to ensure the security and operation of the site.</p><p class="p">Please don&#8217;t include clinical details or particularly sensitive data in your messages: we&#8217;ll talk about that in person, in a setting protected by professional secrecy.</p><h2 class="h2" style="font-size: 28px; margin-top: 16px">Purposes and legal bases</h2><p class="p">I use the data from the form and contact details exclusively to reply to you and, if you wish, to arrange an appointment (Art. 6(1)(b) GDPR: pre-contractual measures requested by the data subject). For the form, I ask you to confirm you have read this notice. Technical logs and aggregate visit statistics are processed for site security and to understand and improve how the site is used (Art. 6(1)(f) GDPR: legitimate interest). I do not use the data for marketing, profiling or automated decisions.</p><h2 class="h2" style="font-size: 28px; margin-top: 16px">Cookies and third-party services</h2><p class="p">This site does not use profiling cookies or advertising tools. To know the aggregate number of visits, it uses Cloudflare Web Analytics (Cloudflare, Inc.), a statistics tool that, according to the provider&#8217;s documentation, does not use cookies or other data stored in the browser and does not identify individual visitors from their IP address or browser: the statistics concern pages visited, country and device type, and cannot be traced back to you. Fonts are hosted on the site itself, so visiting it involves no contact with third-party servers. The site contains links to Facebook, Instagram, LinkedIn, Google Maps, WhatsApp and the online register of the Lazio Order of Psychologists: until you click a link, nothing is transmitted to these services; after clicking, their own notices apply. When you submit the contact form, the data you enter passes through FormSubmit&#8217;s servers, a third-party service that forwards it to my mailbox.</p><h2 class="h2" style="font-size: 28px; margin-top: 16px">Retention</h2><p class="p">Messages sent through the form are forwarded to my mailbox by the FormSubmit service (formsubmit.co), which transmits them to me and may keep them for a short period; they are not stored on the site. Messages and contact details you send me are kept for as long as needed to reply and, if no course of therapy begins, no longer than 12 months. Browsing logs are kept by the hosting provider for the periods set by its own service. If we begin a course of therapy, clinical and administrative data will be processed under a separate notice, which I will give you at the first meeting, in compliance with professional secrecy and the Code of Ethics of Italian Psychologists.</p><h2 class="h2" style="font-size: 28px; margin-top: 16px">Recipients</h2><p class="p">The data is not disclosed or sold. It may be processed by the hosting provider, the email provider, the contact-form forwarding service (FormSubmit) and the statistics provider (Cloudflare) as data processors, and disclosed to authorities only in the cases provided for by law.</p><h2 class="h2" style="font-size: 28px; margin-top: 16px">Your rights</h2><p class="p">You may at any time request access to your data, rectification, erasure, restriction or objection to processing, and data portability (Arts. 15-22 GDPR), by writing to the contact details above. You also have the right to lodge a complaint with the Italian Data Protection Authority (<a href="https://www.garanteprivacy.it" target="_blank" rel="noopener">garanteprivacy.it</a>).</p>
</div>
'''
page_i18n('privacy.html',"en","Privacy policy · Antonio Cervigni","Privacy policy of Dr. Antonio Cervigni's website, psychologist and psychotherapist.",priv_en)

# ===================== ES CONTENT =====================
hero_es=f'''<div class="wrap" style="padding-top: 48px; padding-bottom: 80px; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 48px"><div style="flex: 1 1 480px; display: flex; flex-direction: column; gap: 28px">
<div class="eyebrow">Psic&oacute;logo y psicoterapeuta &middot; Pollenza (MC), Italia</div>
<h1 style="margin: 0; max-width: 860px; font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: clamp(40px, 7vw, 64px); line-height: 1.08">Lo que cuesta decir con palabras puede encontrar un lugar donde ser escuchado.</h1>
<p class="p" style="font-size: 19px">Psic&oacute;logo, psicoterapeuta de orientaci&oacute;n psicoanal&iacute;tica y psicodramatista freudiano. En mi consulta de Pollenza recibo a ni&ntilde;os, adolescentes, adultos y familias. La primera entrevista sirve para conocernos y entender juntos si, y c&oacute;mo, puedo ayudarte.</p>
<div class="btns"><a class="btn btn1" href="contatti.html">Solicitar una primera entrevista</a><a class="btn btn2" href="tel:{TEL}">Llamar</a></div>
</div>
<img src="img/antonio.jpg" alt="Antonio Cervigni, psic&oacute;logo y psicoterapeuta" style="flex: 0 1 360px; width: 360px; max-width: 100%; aspect-ratio: 4 / 5; object-fit: cover; object-position: center 18%; border-radius: 6px; display: block">
</div>
'''
quotes_es='''<div class="wrap" style="padding-top: 8px; padding-bottom: 24px"><div class="quotes">
<figure>'''+LACAN+'''<div><blockquote>&laquo;El deseo del hombre es el deseo del Otro.&raquo;</blockquote><figcaption>Jacques Lacan</figcaption></div></figure>
<figure>'''+DOLTO+'''<div><blockquote>&laquo;El ni&ntilde;o siempre tiene la intuici&oacute;n de su propia historia. Si se le dice la verdad, esa verdad lo construye.&raquo;</blockquote><figcaption>Fran&ccedil;oise Dolto</figcaption></div></figure>
</div></div>
'''
perc_es='''<div class="wrap">
<h2 class="h2">En qu&eacute; puedo ayudarte</h2>
<div class="grid">
<div class="card"><h3>Consultas psicol&oacute;gicas</h3><p>Un espacio de escucha para atravesar momentos de cambio, dificultad o desorientaci&oacute;n, con atenci&oacute;n a tu historia y a tus propios tiempos.</p></div>
<div class="card"><h3>Psicoterapia psicoanal&iacute;tica</h3><p>Un trabajo m&aacute;s profundo, de orientaci&oacute;n lacaniana, para comprender lo que se repite y hace sufrir, y recuperar el movimiento.</p></div>
<div class="card"><h3>Ni&ntilde;os, adolescentes y padres</h3><p>Entrevistas con los m&aacute;s j&oacute;venes, apoyo a la crianza, grupos para madres primerizas y trabajos de prevenci&oacute;n.</p></div>
<div class="card"><h3>Grupos de psicodrama freudiano</h3><p>Un trabajo de grupo en el que lo que no logras decir con palabras encuentra voz en la escena. M&aacute;s abajo explico c&oacute;mo funciona.</p></div>
<div class="card"><h3>Evaluaci&oacute;n psicodiagn&oacute;stica</h3><p>Entrevistas y pruebas, en particular el test SIS (Somatic Inkblot Series), en el que me form&eacute; con el Dr. B.L. Dubey.</p></div>
<div class="card"><h3>Trabajo y formaci&oacute;n</h3><p>Servicios de escucha psicol&oacute;gica en empresas, evaluaci&oacute;n del estr&eacute;s laboral y formaci&oacute;n de equipos, con t&eacute;cnicas de psicodrama.</p></div>
</div>
<p class="p"><a href="come-lavoro.html">Descubre c&oacute;mo trabajo</a> &middot; <a href="test-sis.html">El test SIS</a> &middot; <a href="formazione.html">Formaci&oacute;n y supervisi&oacute;n</a> &middot; <a href="psicodramma.html">Descubre el psicodrama freudiano</a> &middot; <a href="chi-sono.html">Lee sobre mi trayectoria</a></p>
</div>
'''
perc_es=put(perc_es,[('<h3>Consultas psicológicas',I['colloqui']),('<h3>Psicoterapia psicoanalítica',I['psicoterapia']),('<h3>Niños, adolescentes',I['giovani']),('<h3>Grupos de psicodrama freudiano',I['gruppi']),('<h3>Evaluación psicodiagnóstica',I['psicodiagnosi']),('<h3>Trabajo y formación',I['lavoro'])])
intl_h_es='''<div style="background:#F1DFCB"><div class="wrap">
<p class="eyebrow">Actividad internacional</p>
<h2 class="h2" style="margin-top:12px">Mi trabajo m&aacute;s all&aacute; de las fronteras</h2>
<p class="p">Mi trabajo no se queda en la consulta: desde hace a&ntilde;os llevo el psicodrama anal&iacute;tico y la psicolog&iacute;a proyectiva a universidades, congresos y sociedades cient&iacute;ficas de distintos pa&iacute;ses. Aqu&iacute; tienes las etapas m&aacute;s recientes.</p>
<div class="trio">
<figure><img src="img/p2026-intervento.jpg" alt="Antonio Cervigni interviniendo en la conferencia NACIACP, Gautam Buddha University, 2026" loading="lazy"><figcaption>Gautam Buddha University, Greater Noida, abril de 2026</figcaption></figure>
<figure><img src="img/p2020-intervento.jpg" alt="Antonio Cervigni interviniendo en la conferencia de psicolog&iacute;a proyectiva, SGT University, 2020" loading="lazy"><figcaption>SGT University, 2020</figcaption></figure>
<figure><img src="img/p2024-workshop.jpg" style="object-position:center 8%" alt="Antonio Cervigni ante el cartel del taller de psicodrama anal&iacute;tico, Hindustan Institute, Mathura, 2024" loading="lazy"><figcaption>Hindustan Institute, Mathura, noviembre de 2024</figcaption></figure>
</div>
<p><a class="btn btn1" href="internazionale.html">Descubre la actividad internacional</a></p>
</div></div>
'''
when_es='''<div class="wrap" id="percorsi-e-situazioni">
<p class="eyebrow">Cu&aacute;ndo acudir a m&iacute;</p>
<h2 class="h2" style="margin-top:12px">Las situaciones en las que puedo ayudarte</h2>
<p class="p">No hace falta tener un problema definido para empezar: muchas veces se parte de un malestar que todav&iacute;a no tiene nombre. Estas son las situaciones por las que la gente suele acudir a m&iacute;, pero la lista no es cerrada.</p>
<div class="when">
<div><h3>Adultos</h3><ul>
<li>Ansiedad, ataques de p&aacute;nico, estr&eacute;s y sensaci&oacute;n de estar desbordado</li>
<li>Tristeza, falta de impulso, estado de &aacute;nimo bajo</li>
<li>Miedos, fobias y situaciones que se tiende a evitar</li>
<li>Pensamientos recurrentes, rituales, necesidad de control</li>
<li>Insomnio y s&iacute;ntomas f&iacute;sicos ligados al estr&eacute;s</li>
<li>Momentos de cambio: trabajo, separaciones, duelos, traslados</li>
<li>Autoestima, inseguridad, perfeccionismo y sentimiento de culpa</li>
<li>Relaci&oacute;n con la comida y con el propio cuerpo</li>
<li>Experiencias dif&iacute;ciles del pasado que siguen haci&eacute;ndose sentir</li>
<li>Decisiones importantes, sensaci&oacute;n de vac&iacute;o, preguntas sobre uno mismo</li>
</ul></div>
<div><h3>Preadolescentes y adolescentes</h3><ul>
<li>Dificultades escolares, motivaci&oacute;n y m&eacute;todo de estudio</li>
<li>Elecci&oacute;n de la escuela secundaria o la universidad</li>
<li>Relaciones con los compa&ntilde;eros, acoso escolar y ciberacoso</li>
<li>Gesti&oacute;n de las emociones y de la relaci&oacute;n con los padres</li>
<li>Ansiedad, tristeza, rabia y cambios de humor</li>
<li>Aislamiento, retraimiento social, rechazo escolar</li>
<li>Relaci&oacute;n con el cuerpo, con la comida y con la imagen de s&iacute; mismo</li>
<li>Uso excesivo del m&oacute;vil, redes sociales y videojuegos</li>
<li>Identidad, primeros amores y descubrimiento de s&iacute; mismo</li>
</ul></div>
<div><h3>Ni&ntilde;os</h3><ul>
<li>Rabietas, enfado, miedos y trastornos del sue&ntilde;o</li>
<li>Ansiedad de separaci&oacute;n y dificultad para separarse de los padres</li>
<li>Dificultades de atenci&oacute;n y de aprendizaje</li>
<li>Timidez, silencios, dificultad con los compa&ntilde;eros</li>
<li>Comienzo de la escuela y paso de una etapa a otra</li>
<li>Separaci&oacute;n de los padres, duelos, nacimiento de un hermano</li>
<li>Trastornos de la alimentaci&oacute;n, enuresis, dificultades en el control de esf&iacute;nteres</li>
</ul></div>
<div><h3>Parejas</h3><ul>
<li>Conflictos que se repiten y dificultad para comunicarse</li>
<li>Crisis, distancia, infidelidades y confianza quebrada</li>
<li>Celos, dependencia afectiva, soledad en pareja</li>
<li>Dificultades en la intimidad y en la sexualidad</li>
<li>El nacimiento de un hijo y los cambios en la pareja</li>
<li>Separaci&oacute;n y vida despu&eacute;s de la separaci&oacute;n</li>
<li>Reencontrar una forma de estar juntos, o de separarse con respeto</li>
</ul></div>
<div><h3>Padres y familias</h3><ul>
<li>Orientaci&oacute;n a los padres sobre c&oacute;mo acompa&ntilde;ar a sus hijos</li>
<li>Apoyo en los momentos de dificultad con un hijo</li>
<li>Familias en crisis, separaciones y familias reconstituidas</li>
<li>Duelos y enfermedades en la familia</li>
<li>Conflictos entre generaciones y relaci&oacute;n con los padres mayores</li>
<li>Crianza: dudas, cansancio, sensaci&oacute;n de inadecuaci&oacute;n</li>
</ul></div>
<div><h3>Trabajo, deporte y grupos</h3><ul>
<li>Estr&eacute;s laboral, burnout, conflictos en los equipos de trabajo</li>
<li>Servicios de escucha psicol&oacute;gica y formaci&oacute;n de equipos</li>
<li>Ansiedad de rendimiento y gesti&oacute;n de la presi&oacute;n, tambi&eacute;n en el deporte</li>
<li>J&oacute;venes deportistas, padres y entrenadores</li>
<li>Grupos de psicodrama para adolescentes y adultos: poner en escena lo que se vive en las relaciones</li>
<li>Para participar, escr&iacute;beme: nos encontramos y decidimos juntos si el grupo es para ti: <a href="psicodramma.html">descubre el psicodrama</a></li>
</ul></div>
</div>
<p class="p" style="margin-top:20px">Si no te reconoces en ninguna de estas situaciones, escr&iacute;beme igualmente: hablamos de ello juntos.</p>
<p><a class="btn btn1" href="contatti.html">Solicitar una primera entrevista</a></p>
</div>
'''
faq_es='''<div class="wrap" id="faq">
<p class="eyebrow">Antes de escribirme</p>
<h2 class="h2" style="margin-top:12px">Las preguntas que m&aacute;s me hacen</h2>
<div class="faq">
<details><summary>&iquest;C&oacute;mo s&eacute; si necesito un psic&oacute;logo?</summary><p>Si sientes que algo no va bien, puede que ya lo sepas. Puede ser un s&iacute;ntoma que no reconoces como tuyo y que, como un &laquo;extra&ntilde;o &iacute;ntimo&raquo;, te acompa&ntilde;a cada d&iacute;a: una ansiedad, una tristeza, un miedo, un gesto que se repite sin que sepas por qu&eacute;. No hace falta un motivo &laquo;suficientemente grave&raquo;: si algo te pesa desde hace tiempo, vale la pena hablar de ello. Precisamente para eso sirve la primera entrevista: entender juntos de qu&eacute; se trata.</p></details>
<details><summary>&iquest;Qu&eacute; ocurre en la primera entrevista?</summary><p>Nos conocemos. Me cuentas lo que te trae hasta m&iacute;, con tus propias palabras y a tu propio ritmo. Yo escucho, te explico c&oacute;mo trabajo y vemos juntos si y c&oacute;mo seguir. No te pido ning&uacute;n compromiso.</p></details>
<details><summary>&iquest;Cu&aacute;nto dura un proceso terap&eacute;utico?</summary><p>No hay una duraci&oacute;n igual para todos. Algunas situaciones requieren pocos encuentros, otras un trabajo m&aacute;s largo. Lo decidimos juntos, y lo volvemos a hablar sobre la marcha.</p></details>
<details><summary>&iquest;C&oacute;mo funciona si la consulta es por mi hijo o hija?</summary><p>Se empieza por los padres: hablamos antes juntos, con el consentimiento de los padres, y luego me re&uacute;no con el ni&ntilde;o o el adolescente. Los padres conservan un lugar importante, pero el espacio del hijo sigue siendo suyo y confidencial.</p></details>
<details><summary>&iquest;Para el psicodrama hay que saber actuar?</summary><p>No, no hace falta ser actor ni saber actuar. En el grupo se pone en escena lo que se vive, a trav&eacute;s del juego y con los dem&aacute;s, y se puede empezar incluso solo mirando. Llevo grupos para adolescentes y adultos en mi consulta. Para participar, escr&iacute;beme, nos encontramos, hablamos de ello y decidimos juntos si el proceso es para ti; luego te incorporas al grupo.</p></details>
<details><summary>&iquest;Lo que cuento queda confidencial?</summary><p>S&iacute;. El secreto profesional es una obligaci&oacute;n de mi trabajo. En el formulario de contacto te pido solo lo necesario para responderte: tu historia la cuentas en persona, en mi consulta.</p></details>
</div>
<p class="p" style="margin-top:22px">&iquest;Tienes otra pregunta? Escr&iacute;beme, te respondo con gusto.</p>
<p><a class="btn btn1" href="contatti.html">Escr&iacute;beme</a></p>
</div>
'''
steps_es=f'''<div class="wrap" style="padding-top: 56px; padding-bottom: 56px">
<h2 class="h2">C&oacute;mo pedir cita</h2>
<div class="grid steps">
<div class="card"><b>1</b><h3>Escr&iacute;beme o llama</h3><p>Basta un breve mensaje o una llamada: dime qui&eacute;n eres y qu&eacute; te lleva a buscar ayuda. Si se trata de un hijo, hablemos antes con los padres.</p></div>
<div class="card"><b>2</b><h3>La primera entrevista</h3><p>Nos encontramos en la consulta de Pollenza para conocernos. Cuentas tu historia a tu ritmo, yo escucho y te explico c&oacute;mo trabajo, sin ning&uacute;n compromiso.</p></div>
<div class="card"><b>3</b><h3>Decidimos juntos</h3><p>Si el camino te convence, definimos el proceso: entrevistas individuales, un grupo de psicodrama o un trabajo con la familia.</p></div>
</div>
</div>
'''
steps_es=put(steps_es,[('<b>1</b>',I['passo1']),('<b>2</b>',I['passo2']),('<b>3</b>',I['passo3'])])
band_es=f'''<div style="background:#1F3A3D;color:#F6F3EC"><div class="wrap" style="align-items:flex-start">
<h2 class="h2">Hablemos</h2>
<p class="p">Si te reconoces en algo de lo que has le&iacute;do, escr&iacute;beme o llama. La primera entrevista es un momento para conocernos y decidir juntos c&oacute;mo seguir.</p>
<div class="btns"><a class="btn btn2" style="background:#F6F3EC;color:#1F3A3D;border-color:#F6F3EC" href="tel:{TEL}">Llamar al +39 351 866 6942</a><a class="btn btn2" style="border-color:#F6F3EC;color:#F6F3EC" href="{WA}">Escr&iacute;beme por WhatsApp</a><a class="btn btn2" style="border-color:#F6F3EC;color:#F6F3EC" href="mailto:{MAIL}">Email</a></div>
</div></div>
'''
jsonld_es='<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"Dr. Antonio Cervigni - Psicólogo y Psicoterapeuta","url":"https://www.antoniocervigni.it/es/","description":"Psicólogo del desarrollo y de la educación, psicoterapeuta, psicodramatista y psicoanalista en Pollenza (Macerata), Italia.","telephone":"+393518666942","email":"'+MAIL+'","address":{"@type":"PostalAddress","streetAddress":"Contrada Potenza 34, Fraz. Rotelli","addressLocality":"Pollenza","addressRegion":"MC","addressCountry":"IT"},"sameAs":["'+FB+'","'+IG+'","'+LI+'"]}</script>\n'
faq_ld_es='<script type="application/ld+json">{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "¿Cómo sé si necesito un psicólogo?", "acceptedAnswer": {"@type": "Answer", "text": "Si sientes que algo no va bien, puede que ya lo sepas. Puede ser un síntoma que no reconoces como tuyo: una ansiedad, una tristeza, un miedo, un gesto que se repite. No hace falta un motivo suficientemente grave: si algo te pesa, vale la pena hablar de ello."}}, {"@type": "Question", "name": "¿Qué ocurre en la primera entrevista?", "acceptedAnswer": {"@type": "Answer", "text": "Nos conocemos. Me cuentas lo que te trae hasta mí, con tus propias palabras y a tu propio ritmo. Yo escucho y te explico cómo trabajo."}}, {"@type": "Question", "name": "¿Cuánto dura un proceso terapéutico?", "acceptedAnswer": {"@type": "Answer", "text": "No hay una duración igual para todos. Algunas situaciones requieren pocos encuentros, otras un trabajo más largo."}}, {"@type": "Question", "name": "¿Cómo funciona si la consulta es por mi hijo?", "acceptedAnswer": {"@type": "Answer", "text": "Se empieza por los padres, y luego me reúno con el niño o el adolescente. El espacio del hijo sigue siendo suyo y confidencial."}}, {"@type": "Question", "name": "¿Para el psicodrama hay que saber actuar?", "acceptedAnswer": {"@type": "Answer", "text": "No, no hace falta ser actor. En el grupo se pone en escena lo que se vive, a través del juego y con los demás."}}, {"@type": "Question", "name": "¿Lo que cuento queda confidencial?", "acceptedAnswer": {"@type": "Answer", "text": "Sí. El secreto profesional es una obligación de mi trabajo."}}]}</script>'

page_i18n('index.html',"es","Antonio Cervigni · Psicólogo, psicoterapeuta y psicodramatista · Pollenza (Macerata)","Psicólogo del desarrollo y de la educación, psicoterapeuta, psicodramatista y psicoanalista. Consulta en Pollenza (Macerata), Italia: procesos para niños, adolescentes, adultos y familias.",sec(hero_es,'#F6F3EC')+sec(quotes_es,'#ECE6D9')+sec(perc_es,'#DCE7E0')+sec(when_es,'#E7E9F0')+intl_h_es+sec(steps_es,'#F6F3EC')+sec(faq_es,'#F2E3DC')+band_es,jsonld_es+faq_ld_es)

chi_es='''<div style="background: #ECE6D9"><div class="wrap">
<h1 class="h2">Sobre m&iacute;</h1>
<p class="p">Me llamo Antonio Cervigni y soy psic&oacute;logo del desarrollo y de la educaci&oacute;n, psicoterapeuta de orientaci&oacute;n psicoanal&iacute;tica lacaniana y psicodramatista freudiano. En mi consulta de Pollenza recibo a ni&ntilde;os, adolescentes, adultos y familias, en procesos individuales y en grupos donde la palabra tambi&eacute;n encuentra su camino a trav&eacute;s del juego y de la escena.</p>
<p class="p">Mi trayectoria nace de la cl&iacute;nica con ni&ntilde;os, en el Policlinico Umberto I de Roma, y desemboca en el psicoan&aacute;lisis lacaniano y el psicodrama freudiano, que profundic&eacute; en Macerata con el Centro Paul Lemoine y con el ICLES. Desde hace m&aacute;s de quince a&ntilde;os ejerzo en Pollenza y dirijo grupos de psicodrama anal&iacute;tico.</p>
<p class="p">El hilo que une mi trabajo es la palabra y el espacio en que puede nacer: la consulta, el grupo, la escena. Por eso llevo el psicodrama tambi&eacute;n fuera de la consulta: a las empresas, con el servicio de escucha psicol&oacute;gica para los empleados de Cosmari y los cursos para equipos y aprendices de Confindustria Macerata y Confartigianato.</p>
<p class="p">Presido el ASD Macerata Boxing Club y en mi trabajo integro psicolog&iacute;a y deporte: el entrenamiento, el grupo y el enfrentarse al propio l&iacute;mite son espacios donde el crecimiento de una persona se hace visible.</p>
<p class="p">Me form&eacute; en el <a href="test-sis.html">test SIS (Somatic Inkblot Series)</a> con el Dr. B.L. Dubey, presidente de la Somatic Inkblot Society. Desde 2018 soy el responsable italiano, hoy director nacional, de la sociedad y consultor editorial del <i>Journal of Projective Psychology &amp; Mental Health</i>. He llevado el psicodrama anal&iacute;tico a la India, con intervenciones y talleres en congresos de psicolog&iacute;a cl&iacute;nica, y mi compromiso sigue creciendo: en noviembre de 2026 fui invitado en Par&iacute;s por la SEPT, la Soci&eacute;t&eacute; d&#8217;&eacute;tudes du psychodrame pratique et th&eacute;orique, precisamente para contar esta experiencia. Lo cuento en la p&aacute;gina de <a href="internazionale.html">Actividad internacional</a>.</p>
<p class="p">Durante la pandemia cre&eacute; y conduje &laquo;Restiamo in contatto&raquo;, un programa en directo por internet: dos veces por semana invitaba a un colega psic&oacute;logo o una colega psic&oacute;loga para hablar de temas de psicolog&iacute;a. Tuvo mucho seguimiento.</p>
<p class="p">Si est&aacute;s pensando en pedir ayuda, para ti o para un hijo, el primer paso es sencillo: escr&iacute;beme o llama.</p>
<div class="btns"><a href="tel:+393518666942" style="display: inline-block; box-sizing: border-box; min-height: 48px; padding: 12px 28px; border-radius: 4px; font-weight: 500; text-decoration: none; background: #1F3A3D; color: #F6F3EC">Llamar al +39 351 866 6942</a><a href="mailto:''' + MAIL + '''" style="display: inline-block; box-sizing: border-box; min-height: 48px; padding: 12px 28px; border-radius: 4px; font-weight: 500; text-decoration: none; border: 1px solid #1F3A3D">Escr&iacute;beme un email</a></div>
</div></div>
'''
page_i18n('chi-sono.html',"es","Sobre mí · Antonio Cervigni, psicólogo y psicoterapeuta","La trayectoria y la formación del Dr. Antonio Cervigni: psicoanálisis lacaniano, psicodrama freudiano, clínica con niños, adolescentes y adultos, formación y actividad internacional.",chi_es+band_es)

come_es='''<div class="wrap" style="padding-top: 40px; padding-bottom: 40px">
<p class="eyebrow">Mi manera de trabajar</p>
<h1 class="h2" style="font-size: clamp(36px, 8vw, 52px); margin-top: 12px">C&oacute;mo trabajo</h1>
<p class="p lead" style="font-size: 20px; max-width: 780px; margin-bottom: 56px">El psicoan&aacute;lisis que practico nace con Freud y fue renovado por Jacques Lacan. Detr&aacute;s de los nombres hay una idea sencilla: <strong>cada uno de nosotros es distinto de todos los dem&aacute;s</strong>, y ninguna receta vale para todos. Por eso no te propongo un m&eacute;todo para aplicar, sino <strong>un lugar donde ser escuchado</strong>.</p>
'''+how('1','','persona','Una persona, no un caso',"No intento hacerte encajar en un diagn&oacute;stico o en un manual. Palabras como ansiedad, tristeza o rabia tienen <strong>historias distintas en cada uno de nosotros</strong>. El trabajo empieza pidi&eacute;ndote que cuentes, <strong>con tus palabras y a tu propio ritmo</strong>, qu&eacute; te trae hasta m&iacute;.")+how('2',' r','sintomo','El s&iacute;ntoma tiene algo que decir',"Muchas personas llegan con algo que sienten ajeno: una ansiedad, un pensamiento que vuelve, un malestar que no se explica. Es como <strong>un hu&eacute;sped que vive en tu casa</strong> sin que sepas por qu&eacute;. No lo trato solo como un enemigo que eliminar, lo escucho como <strong>un mensaje que nadie ha descifrado todav&iacute;a</strong>. Entender qu&eacute; dice suele cambiar el modo de vivirlo.")+how('3','','parola','La palabra que cura',"Cuando hablamos, siempre decimos algo m&aacute;s de lo que creemos decir: una vacilaci&oacute;n, un lapsus, una frase que vuelve, un sue&ntilde;o. Es lo que llamamos <strong>inconsciente</strong>. No es un lugar misterioso, es <strong>lo que sabemos sin saber que lo sabemos</strong> y que se hace sentir en nuestras palabras. En la consulta tambi&eacute;n escucho lo que tus palabras dicen sin que t&uacute; lo quieras.")+how('4',' r','desiderio','El deseo',"A menudo se sufre porque se vive para lo que los dem&aacute;s esperan de nosotros. Intentamos entender <strong>qu&eacute; es lo que realmente deseas</strong>. El deseo nace de una <strong>falta</strong>, y sentir que algo falta no es un defecto: es lo que nos hace movernos, amar, crear. El trabajo no consiste en llenar el vac&iacute;o, sino en aprender a habitarlo de un modo menos doloroso.")+how('5','','strada','Ninguna receta',"No te digo qu&eacute; hacer con tu vida ni prometo la felicidad. Te acompa&ntilde;o a <strong>encontrar tu propio camino</strong>. Los tiempos no son iguales para todos: algunos procesos son breves, otros m&aacute;s largos, y <strong>lo hablamos juntos</strong> sobre la marcha.")+how('6',' r','studio','En la consulta',"Recibo a adultos y adolescentes en <strong>entrevistas</strong>. Con los ni&ntilde;os, <strong>el juego y el dibujo</strong> son la forma en que cuentan su historia, y as&iacute; los escucho. En los <strong>grupos de psicodrama</strong> ponemos en escena lo que cuesta decir con palabras. <strong>No hace falta saber nada de psicoan&aacute;lisis</strong> para empezar: basta con el deseo de entender qu&eacute; es lo que no funciona.")+'''<p class="p" style="font-size: 20px; margin-top: 8px">Si algo de todo esto te habla, escr&iacute;beme o llama.</p>
<div class="btns" style="margin-top: 20px"><a class="btn btn1" href="contatti.html">Solicitar una primera entrevista</a><a class="btn btn2" href="psicodramma.html">Descubre el psicodrama</a></div>
</div>
'''
page_i18n('come-lavoro.html',"es","Cómo trabajo · Antonio Cervigni, psicoterapeuta de orientación psicoanalítica","Cómo trabajo: la escucha, el síntoma, la palabra y el deseo en el psicoanálisis, explicados de forma sencilla por el Dr. Antonio Cervigni.",come_es+band_es)

sis_es='''<div class="wrap" style="padding-top: 40px; padding-bottom: 40px">
<p class="eyebrow">Somatic Inkblot Series</p>
<h1 class="h2" style="font-size: clamp(36px, 8vw, 52px); margin-top: 12px">El test SIS: cuando las im&aacute;genes hablan del cuerpo</h1>
<p class="p lead" style="font-size: 20px; max-width: 780px; margin-bottom: 56px">El SIS, Somatic Inkblot Series, es una <strong>prueba proyectiva</strong>: una serie de im&aacute;genes de manchas, parecidas a las del m&aacute;s conocido test de Rorschach, que simplemente te pido que mires. Fue ideado por el psiquiatra estadounidense <strong>Wilfred A. Cassell</strong> y se difundi&oacute; en el mundo gracias al trabajo del <strong>Dr. B.L. Dubey</strong> y de la Somatic Inkblot Society.</p>
'''+how('1','','sis_corpo','Qu&eacute; lo hace distinto',"Sus im&aacute;genes evocan el cuerpo: formas que pueden recordar un rostro, un coraz&oacute;n, un abrazo, una herida. Por eso hacen emerger con facilidad <strong>lo que el cuerpo lleva consigo y que la palabra tiene dificultad para nombrar</strong>.")+how('2',' r','sis_svolge','C&oacute;mo se realiza',"Miras las im&aacute;genes una a una y dices qu&eacute; ves en ellas. <strong>No hay respuestas correctas o incorrectas</strong>, y no hace falta ninguna preparaci&oacute;n. Existe en varias versiones: una serie de 20 l&aacute;minas, una de 62 im&aacute;genes y una en v&iacute;deo, que tambi&eacute;n puede proponerse a un grupo.")+how('3','','sis_sogno','Para qu&eacute; sirve',"Me ayuda a conocerte m&aacute;s r&aacute;pido y en mayor profundidad de lo que lograr&iacute;an solo las preguntas. Pero sobre todo abre la palabra: una imagen que te impacta funciona <strong>como un sue&ntilde;o</strong>, y a partir de ah&iacute; se empieza a contar. Por eso lo uso tanto para la evaluaci&oacute;n como dentro del propio proceso terap&eacute;utico.")+how('4',' r','sis_rivista','Por qu&eacute; conmigo',"Me form&eacute; en el SIS directamente con el Dr. B.L. Dubey, que hoy vive en Ohio y con quien sigo <strong>en estrecho contacto</strong>. Soy <strong>el &uacute;nico en Italia que representa a la Somatic Inkblot Society</strong>, de la que soy director nacional, y soy consultor editorial del <i>Journal of Projective Psychology &amp; Mental Health</i>.")+'''<p class="p" style="font-size: 20px; margin-top: 8px">Si quieres saber m&aacute;s, o eres un colega interesado en la formaci&oacute;n sobre el SIS, escr&iacute;beme.</p>
<div class="btns" style="margin-top: 20px"><a class="btn btn1" href="contatti.html">Escr&iacute;beme</a><a class="btn btn2" href="formazione.html">Formaci&oacute;n para colegas</a><a class="btn btn2" href="internazionale.html">Actividad internacional</a></div>
</div>
'''
sis_es=re.sub(r'<p class="p lead"[^>]*>(.*?)</p>', lambda m:'<div class="how r" style="margin-bottom:64px">'+W['sis_tavola']+'<div><p class="lead" style="font-size:20px;line-height:1.65">'+m.group(1)+'</p></div></div>', sis_es, count=1, flags=re.S)
page_i18n('test-sis.html',"es","El test SIS (Somatic Inkblot Series) · Dr. Antonio Cervigni","Qué es el test SIS (Somatic Inkblot Series), cómo se realiza y para qué sirve. Antonio Cervigni es el director nacional italiano de la Somatic Inkblot Society.",sis_es+band_es)

for_es='''<div class="wrap" style="padding-top: 40px; padding-bottom: 40px">
<p class="eyebrow">Para colegas</p>
<h1 class="h2" style="font-size: clamp(36px, 8vw, 52px); margin-top: 12px">Formaci&oacute;n y supervisi&oacute;n</h1>
<p class="p lead" style="font-size: 20px; max-width: 780px; margin-bottom: 56px">Junto al trabajo cl&iacute;nico, transmito lo que he aprendido a <strong>psic&oacute;logos, psicoterapeutas y m&eacute;dicos</strong>, en Italia y en el extranjero.</p>
'''+how('1','','for_supervisione','Grupos de supervisi&oacute;n con psicodrama',"Dirijo grupos de supervisi&oacute;n para <strong>psic&oacute;logos en formaci&oacute;n</strong>. Aqu&iacute; el caso no se limita a contarse: <strong>se pone en escena</strong>. Es una manera de aprender el oficio que pasa por la experiencia, no solo por la teor&iacute;a.")+how('2',' r','for_scena','C&oacute;mo se desarrolla',"Quien presenta un caso elige un momento del trabajo con el paciente que le interpela: una sesi&oacute;n dif&iacute;cil, un silencio, una frase que no sabe c&oacute;mo tomar. El grupo le ayuda a representarlo. Con el <strong>cambio de rol</strong>, quien atiende ocupa por un momento el lugar del paciente y siente desde dentro lo que desde su propio lugar no ve&iacute;a. Despu&eacute;s se habla de ello en grupo.")+how('3','','strada','Qu&eacute; se aprende',"Representar un encuentro muestra lo que en el relato se escapa: <strong>la posici&oacute;n de quien atiende</strong>, lo que el paciente le hace sentir, el punto en que el trabajo se detuvo. No se buscan recetas ni juicios: cada uno encuentra <strong>su propio modo de estar en la relaci&oacute;n terap&eacute;utica</strong>. Los casos se presentan de forma an&oacute;nima, y lo que ocurre en el grupo se queda en el grupo.")+how('4',' r','for_aula','Talleres sobre el test SIS',"Dirijo <strong>talleres de formaci&oacute;n sobre la Somatic Inkblot Series</strong>. El primero en Italia se celebr&oacute; en Pollenza en 2018, junto al Dr. B.L. Dubey. <a href=\"test-sis.html\">Descubre qu&eacute; es el test SIS</a>.")+how('5','','for_team','Talleres de psicodrama anal&iacute;tico',"Dirijo <strong>talleres demostrativos y previos a congresos</strong>, como los realizados en universidades de la India, para dar a conocer el m&eacute;todo a quien nunca lo ha encontrado.")+'''<p class="p" style="font-size: 20px; margin-top: 8px">Si quieres participar en un grupo de supervisi&oacute;n, escr&iacute;beme: hablamos y te explico c&oacute;mo funciona.</p>
<div class="btns" style="margin-top: 20px"><a class="btn btn1" href="contatti.html">Escr&iacute;beme</a><a class="btn btn2" href="psicodramma.html">Descubre el psicodrama</a></div>
</div>
'''
page_i18n('formazione.html',"es","Formación y supervisión para psicólogos · Dr. Antonio Cervigni","Grupos de supervisión con psicodrama para psicólogos en formación, talleres sobre el test SIS y talleres de psicodrama analítico.",for_es+band_es)

psi_es='''<div style="background: #ECE6D9"><div class="wrap">
<div class="eyebrow">Mi m&eacute;todo</div>
<h1 class="h2">El psicodrama freudiano: qu&eacute; es</h1>
<p class="p">El psicodrama freudiano, llamado tambi&eacute;n psicoanal&iacute;tico, naci&oacute; en Francia con Paul y Eug&eacute;nie Lemoine, disc&iacute;pulos de Lacan. Retoma del psicodrama de Moreno la puesta en escena y la pone al servicio del psicoan&aacute;lisis. Es un trabajo de grupo, pero la atenci&oacute;n permanece siempre en la persona y en su propia historia.</p>
<div class="cols">
<div><h3 class="h3">C&oacute;mo se desarrolla</h3><p class="pp">El grupo es peque&ntilde;o y est&aacute; conducido por dos terapeutas. Quien lo desea propone una escena: un recuerdo, un conflicto, un sue&ntilde;o, una imagen. Elige entre los presentes a qui&eacute;n interpretar&aacute; a los personajes, y la escena se representa sin gui&oacute;n. No hay un resultado que conseguir ni un consejo que recibir: se juega, y luego se escucha lo que el juego ha hecho emerger.</p></div>
<div><h3 class="h3">Qu&eacute; lo distingue</h3><p class="pp">A diferencia del psicodrama que apuesta por la acci&oacute;n y la catarsis, aqu&iacute; la escena es una manera de asociar libremente con el cuerpo y con los dem&aacute;s. Lo que ocurre en el juego, y en la relaci&oacute;n con quien lo juega contigo, se convierte en material de trabajo psicoanal&iacute;tico: la transferencia, es decir, el modo en que revives en las relaciones presentes aquellas que te marcaron.</p></div>
<div><h3 class="h3">A qui&eacute;n se dirige</h3><p class="pp">A adolescentes y adultos que desean trabajar sobre su propia experiencia, a personas en procesos de recuperaci&oacute;n, a profesionales en formaci&oacute;n y supervisi&oacute;n, a actores y equipos de trabajo. No hacen falta dotes teatrales: hace falta la disposici&oacute;n a implicarse, a tu propio ritmo.</p></div>
</div>
</div></div>
'''
psi_es=put(psi_es,[('<h3 class="h3">Cómo se desarrolla',I['scena']),('<h3 class="h3">Qué lo distingue',I['distingue']),('<h3 class="h3">A quién se dirige',I['rivolge'])])
dove_es=f'''<div class="wrap">
<h2 class="h2">D&oacute;nde lo practico</h2>
<p class="p">Lo llevo desde hace a&ntilde;os en mi consulta de Pollenza, para adolescentes y adultos. Tambi&eacute;n lo uso en la supervisi&oacute;n y en la formaci&oacute;n de actores en la Accademia Platafisica de Macerata, y en cursos para equipos y aprendices de empresas y asociaciones sectoriales, para trabajar la comunicaci&oacute;n y la gesti&oacute;n del estr&eacute;s. Tambi&eacute;n he llevado el psicodrama anal&iacute;tico a talleres de formaci&oacute;n para m&eacute;dicos y psic&oacute;logos en la India.</p>
<h2 class="h2" style="margin-top:40px">C&oacute;mo unirse a un grupo</h2>
<p class="p">Siempre llevo grupos de psicodrama. Si quieres participar, escr&iacute;beme o llama: nos encontramos, hablamos de ello y decidimos juntos si el proceso es para ti; luego te incorporas al grupo.</p>
<div class="btns"><a class="btn btn1" href="{WA}">Escr&iacute;beme por WhatsApp</a><a class="btn btn2" href="mailto:{MAIL}">Escr&iacute;beme un email</a><a class="btn btn2" href="tel:{TEL}">Llamar</a><a class="btn btn2" href="internazionale.html">Actividad internacional</a></div>
</div>
'''
page_i18n('psicodramma.html',"es","Psicodrama freudiano · Antonio Cervigni","Qué es el psicodrama freudiano (psicoanalítico), cómo se desarrolla una sesión y a quién se dirige. Grupos en Pollenza (Macerata) con el Dr. Antonio Cervigni.",psi_es+dove_es+band_es)

intl_es='''<div id="internazionale" style="background: #1F3A3D; color: #F6F3EC"><div class="wrap">
<div style="font-size: 14px; letter-spacing: 5px; text-transform: uppercase; color: #E8B48F; font-weight: 500">Actividad internacional</div>
<h1 class="h2">De las Marcas a la India</h1>
<p class="p">Soy el director nacional italiano de la SIS Society (Somatic Inkblot Society), sociedad cient&iacute;fica internacional que promueve las t&eacute;cnicas proyectivas y la revista <i>Journal of Projective Psychology &amp; Mental Health</i>, de la que soy consultor editorial. Desde 2018 participo en congresos y talleres en la India, donde llevo el psicodrama anal&iacute;tico, y en Italia doy a conocer la Somatic Inkblot Series: estas son las etapas, con algunas im&aacute;genes.</p>
<div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">Noviembre de 2026</div><div class="tx"><b>Par&iacute;s (Francia).</b> Invitado por la SEPT, la Soci&eacute;t&eacute; d&#8217;&eacute;tudes du psychodrame pratique et th&eacute;orique, para hablar de mi experiencia de psicodrama en la India.<div class="gal"><img src="img/p2026-sept-conferenza.jpg" alt="Jornada de estudio de la SEPT en París, noviembre de 2026" loading="lazy"><img src="img/p2026-sept-gruppo.jpg" alt="Con colegas de la SEPT en París, noviembre de 2026" loading="lazy"><img src="img/p2026-sept-casa.jpg" alt="Un momento distendido con colegas de la SEPT, París, noviembre de 2026" loading="lazy"></div></div></div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">Abril de 2026</div><div class="tx"><b>Greater Noida (India).</b> 51&ordf; conferencia nacional de la Indian Association of Clinical Psychologists (NACIACP) en la Gautam Buddha University, 9-11 de abril, dedicada a &laquo;Expanding Horizons of Clinical Psychology in the Era of AI across Healthcare Settings&raquo;. Particip&eacute; con intervenciones desde el estrado y en el debate con j&oacute;venes psic&oacute;logos.<div class="gal"><img src="img/p2026-intervento.jpg" alt="Antonio Cervigni en el estrado de la 51ª NACIACP, Gautam Buddha University, abril de 2026" loading="lazy"><img src="img/p2026-domande.jpg" alt="Antonio Cervigni dialogando con el público durante la 51ª NACIACP" loading="lazy"></div></div></div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">28 nov. &ndash; 1 dic. 2024</div><div class="tx"><b>Mathura y Agra (India).</b> El 28 de noviembre dirig&iacute; el taller previo al congreso &laquo;Analytical Psychodrama and Hypnotic Relaxation&raquo; en el Hindustan Institute of Management &amp; Computer Studies de Farah (Mathura), con el Dr. B.L. Dubey y el Dr. Naveen Gupta. Del 29 de noviembre al 1 de diciembre particip&eacute; en la 11&ordf; International Conference of the Somatic Inkblot Society (ICSIS 2024), organizada por el Institute of Mental Health and Hospital de Agra sobre &laquo;Use of Projective Tests in Promoting Mental Health&raquo;. En el programa figuro como psic&oacute;logo, psicoterapeuta, psicodramatista, Italian Manager y Editorial Consultant de la SIS.<div class="gal"><img src="img/p2024-workshop.jpg" alt="Ante el cartel del taller de psicodrama analítico en Farah, Mathura, noviembre de 2024" loading="lazy"><img src="img/p2024-icsis.jpg" alt="Ante el cartel de la 11ª International Conference of the Somatic Inkblot Society, Agra, 2024" loading="lazy"><img src="img/p2024-imh.jpg" alt="Encuentro con colegas del Institute of Mental Health and Hospital de Agra, noviembre de 2024" loading="lazy"></div></div></div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">Enero de 2020</div><div class="tx"><b>Mathura y Gurugram (India).</b> El 27 de enero dirig&iacute; el taller &laquo;Role of Psychotherapy in Depression&raquo; en el Hindustan Institute of Management &amp; Computer Studies, en colaboraci&oacute;n con la SIS. El 29 de enero dirig&iacute; el taller de psicodrama previo al congreso de la International Conference on Projective Psychology (ICPP 2020), en la SGT University de Gurugram, organizado por la Facultad de Ciencias del Comportamiento junto con la Somatic Inkblot Society. Al final recib&iacute; un certificado de reconocimiento.<div class="gal"><img src="img/p2020-gruppo.jpg" alt="Grupo del taller de psicodrama en el ICPP 2020, SGT University" loading="lazy"><img src="img/p2020-cerchio.jpg" alt="Sesión de psicodrama en círculo durante el taller, enero de 2020" loading="lazy"><img src="img/p2020-intervento.jpg" alt="Intervención en el estrado del ICPP 2020" loading="lazy"><img src="img/p2020-premio.jpg" alt="Recibiendo un reconocimiento durante el ICPP 2020" loading="lazy"><img src="img/p2020-attestato.jpg" alt="Certificado de reconocimiento de la SGT University por el taller de psicodrama, 29 de enero de 2020" loading="lazy"><img src="img/p2020-mathura.jpg" alt="Taller en el Hindustan Institute de Mathura, 27 de enero de 2020" loading="lazy"></div></div></div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">Mayo de 2018</div><div class="tx"><b>Pollenza (Italia).</b> Docente, junto al Dr. B.L. Dubey, del taller de formaci&oacute;n sobre la Somatic Inkblot Series destinado a psic&oacute;logos, psicoterapeutas y m&eacute;dicos.</div></div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">Febrero de 2018</div><div class="tx"><b>Greater Noida (India).</b> 44&ordf; NACIACP, en el a&ntilde;o del jubileo de oro de la Indian Association of Clinical Psychologists, en la Gautam Buddha University, 23-25 de febrero, como Faculty / Resource Person, presentando mi estudio &laquo;Therapeutic Intervention through SIS Imagery: Two Case Studies&raquo;.<div class="gal"><img src="img/p2018-badge.jpg" alt="Acreditación de Faculty / Resource Person en la 44ª NACIACP, febrero de 2018" loading="lazy"><img src="img/p2018-relatore.jpg" alt="Ponencia en el estrado de la 44ª NACIACP, Gautam Buddha University" loading="lazy"><img src="img/p2018-panel.jpg" alt="Sesión plenaria sobre el trastorno obsesivo-compulsivo en la 44ª NACIACP" loading="lazy"><img src="img/p2018-colleghi.jpg" alt="Con un colega en la 44ª NACIACP, febrero de 2018" loading="lazy"></div></div></div>
<div class="row" style="border-color: #3D5C5F"><div class="yr" style="color: #E8B48F">2013</div><div class="tx"><b>Publicaci&oacute;n.</b> &laquo;Therapeutic intervention through SIS imagery: two case studies&raquo;, en el <i>Journal of Projective Psychology &amp; Mental Health</i>.</div></div>
</div>
</div></div>
<div class="wrap" style="padding-bottom: 96px">
<h2 class="h2">Hablemos</h2>
<p class="p">Para una primera entrevista, escr&iacute;beme o llama: te responder&eacute; lo antes posible.</p>
<p class="p">Tel&eacute;fono: <a href="tel:+393518666942">+39 351 866 6942</a><br>Email: <a href="mailto:''' + MAIL + '''">''' + MAIL + '''</a><br>Consulta: Contrada Potenza 34, Fraz. Rotelli, Pollenza (MC), Italia</p>
<div><a href="https://share.google/MHg5bbZPF2NxSPYgF" target="_blank" rel="noopener" style="display: inline-block; box-sizing: border-box; min-height: 48px; padding: 12px 28px; background: #1F3A3D; color: #F6F3EC; text-decoration: none; border-radius: 4px; font-weight: 500">C&oacute;mo llegar</a></div>
<p class="p" style="display: flex; flex-wrap: wrap; gap: 24px"><a href="https://www.facebook.com/DottAntonioCervigni">Facebook</a><a href="https://www.instagram.com/dottantoniocervigni/">Instagram</a><a href="https://www.linkedin.com/in/antonio-cervigni-87541028/">LinkedIn</a></p>
<p class="p" style="font-size: 14px; color: #4A5F61">Dr. Antonio Cervigni &middot; Psic&oacute;logo, Psicoterapeuta, Psicodramatista &middot; Inscrito en el <a href="https://ordinepsicologilazio.it/albo/antoniocervigni" target="_blank" rel="noopener">Colegio de Psic&oacute;logos del Lazio</a>, n.&ordm; 15877</p>
</div>
'''
page_i18n('internazionale.html',"es","Actividad internacional · Dr. Antonio Cervigni","Actividad internacional de Antonio Cervigni: congresos, talleres y conferencias en la India y Europa con la Somatic Inkblot Society y la SEPT.",intl_es)

cont_es=f'''<div class="wrap" style="padding-top: 24px">
<h1 class="h2" style="font-size: 52px">Contacto</h1>
<p class="p">Para una primera entrevista, escr&iacute;beme o llama: te responder&eacute; lo antes posible. Si la consulta es por un hijo, contacta t&uacute; como padre o madre y hablemos antes juntos.</p>
<div class="btns"><a class="btn btn1" href="tel:{TEL}">Llamar al +39 351 866 6942</a><a class="btn btn2" href="{WA}">Escr&iacute;beme por WhatsApp</a><a class="btn btn2" href="mailto:{MAIL}">Escr&iacute;beme un email</a><a class="btn btn2" href="#modulo">Rellena el formulario</a></div>
<div class="grid" style="margin-top: 24px">
<div class="card"><h3>Consulta</h3><p>Contrada Potenza 34, Fraz. Rotelli<br>Pollenza (MC), Italia</p><p style="margin-top: 14px"><a class="btn btn2" href="{MAPS}" target="_blank" rel="noopener">C&oacute;mo llegar</a></p></div>
<div class="card"><h3>Horario</h3><p>De lunes a viernes, con cita previa.</p><p style="margin-top: 10px">Si necesitas otros horarios, incluido el s&aacute;bado por la ma&ntilde;ana, escr&iacute;beme y buscaremos una soluci&oacute;n juntos.</p></div>
<div class="card"><h3>Contacto</h3><p>Tel&eacute;fono: <a href="tel:{TEL}">+39 351 866 6942</a><br>Email: <a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div class="card"><h3>En l&iacute;nea</h3><p><a href="{FB}">Facebook</a><br><a href="{IG}">Instagram</a><br><a href="{LI}">LinkedIn</a></p></div>
</div>
</div>
'''
form_es=f'''<div class="wrap" id="modulo" style="padding-top: 24px; padding-bottom: 8px">
<h2 class="h2">Escr&iacute;beme un mensaje</h2>
<p class="p">Rellena el formulario y te responder&eacute; lo antes posible. Bastan pocas l&iacute;neas: tu historia la contamos en persona, en mi consulta.</p>
<form class="cform" action="https://formsubmit.co/{MAIL}" method="post">
<input type="hidden" name="_subject" value="Solicitud desde antoniocervigni.it (ES)">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="_next" value="https://www.antoniocervigni.it/es/grazie.html">
<div><label for="f-nome">Nombre *</label><input id="f-nome" name="nome" type="text" autocomplete="given-name" required maxlength="80"></div>
<div><label for="f-cognome">Apellidos *</label><input id="f-cognome" name="cognome" type="text" autocomplete="family-name" required maxlength="80"></div>
<div><label for="f-email">Email *</label><input id="f-email" name="email" type="email" autocomplete="email" required maxlength="120"></div>
<div><label for="f-tel">Tel&eacute;fono *</label><input id="f-tel" name="telefono" type="tel" autocomplete="tel" required maxlength="40"></div>
<div class="full"><label for="f-tipo">Tipo de consulta *</label><select id="f-tipo" name="tipo" required>
<option value="" selected disabled>Elige&#8230;</option>
<option>Entrevista individual para adultos</option>
<option>Entrevista para un adolescente</option>
<option>Entrevista para un ni&ntilde;o</option>
<option>Entrevista de pareja</option>
<option>Consulta para padres o familia</option>
<option>Grupo de psicodrama</option>
<option>Trabajo, formaci&oacute;n o colaboraciones</option>
<option>Otro</option></select></div>
<div class="full"><label for="f-msg">Mensaje *</label><textarea id="f-msg" name="messaggio" required maxlength="3000"></textarea></div>
<p class="note full">No escribas en el mensaje detalles cl&iacute;nicos o datos de salud: hablaremos de ello en persona, con la protecci&oacute;n del secreto profesional.</p>
<div class="hp" aria-hidden="true"><label>No rellenes este campo<input name="_honey" type="text" tabindex="-1" autocomplete="off"></label></div>
<label class="chk full"><input type="checkbox" name="consenso" value="1" required><span>He le&iacute;do la <a href="privacy.html" target="_blank" rel="noopener">pol&iacute;tica de privacidad</a> y consiento el tratamiento de mis datos para ser contactado.</span></label>
<div class="full"><button class="btn btn1" type="submit">Enviar mensaje</button></div>
</form>
</div>
'''
page_i18n('contatti.html',"es","Contacto · Antonio Cervigni, psicólogo en Pollenza (Macerata)","Cómo pedir cita con el Dr. Antonio Cervigni: teléfono, email y dirección de la consulta en Pollenza (Macerata), Italia.",cont_es+form_es+steps_es)

grazie_es=f'''<div class="wrap" style="padding-top: 56px; padding-bottom: 96px; max-width: 760px">
<h1 class="h2" style="font-size: 48px">Mensaje enviado</h1>
<p class="p">Gracias, he recibido tu mensaje y te responder&eacute; lo antes posible. Si es urgente, tambi&eacute;n puedes llamarme al <a href="tel:{TEL}">+39 351 866 6942</a> o escribirme por <a href="{WA}">WhatsApp</a>.</p>
<p style="margin-top: 28px"><a class="btn btn1" href="index.html">Volver al sitio</a></p>
</div>
'''
page_i18n('grazie.html',"es","Mensaje enviado · Antonio Cervigni","Gracias por tu mensaje.",grazie_es,'<meta name="robots" content="noindex">')

priv_es=f'''<div class="wrap" style="padding-top: 40px; padding-bottom: 96px">
<h1 style="margin: 0; font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: 52px; line-height: 1.1">Pol&iacute;tica de privacidad</h1>
<p class="p" style="font-size: 14px; color: #4A5F61">De conformidad con los art&iacute;culos 13 y 14 del Reglamento (UE) 2016/679 (RGPD). &Uacute;ltima actualizaci&oacute;n: 12 de noviembre de 2026. Esta es una traducci&oacute;n de cortes&iacute;a; el texto en italiano es el jur&iacute;dicamente vinculante.</p>
<h2 class="h2" style="font-size: 28px; margin-top: 16px">Responsable del tratamiento</h2><p class="p">El responsable del tratamiento es el Dr. Antonio Cervigni, psic&oacute;logo y psicoterapeuta, con consulta en Contrada Potenza 34, Fraz. Rotelli, Pollenza (MC), Italia. Para cualquier consulta sobre tus datos puedes escribir a <a href="mailto:{MAIL}">{MAIL}</a> o llamar al <a href="tel:{TEL}">+39 351 866 6942</a>.</p><h2 class="h2" style="font-size: 28px; margin-top: 16px">Qu&eacute; datos trato a trav&eacute;s del sitio</h2><p class="p">El sitio es informativo: no tiene registros ni &aacute;reas reservadas. Tiene un formulario de contacto, mediante el cual trato los datos que me env&iacute;as voluntariamente: nombre, apellidos, email, tel&eacute;fono, tipo de consulta y texto del mensaje. Trato los mismos datos si me escribes o me llamas para pedir una primera entrevista, y los datos t&eacute;cnicos de navegaci&oacute;n (por ejemplo, la direcci&oacute;n IP y la hora de acceso) que el proveedor de alojamiento registra en sus propios registros para garantizar la seguridad y el funcionamiento del sitio.</p><p class="p">Te pido que no escribas en los mensajes detalles cl&iacute;nicos o datos especialmente sensibles: hablaremos de ello en persona, en un contexto protegido por el secreto profesional.</p><h2 class="h2" style="font-size: 28px; margin-top: 16px">Finalidades y bases jur&iacute;dicas</h2><p class="p">Uso los datos del formulario y los datos de contacto exclusivamente para responderte y, si lo deseas, concertar una cita (art. 6.1.b RGPD: medidas precontractuales solicitadas por el interesado). Para el formulario te pido que confirmes haber le&iacute;do esta pol&iacute;tica. Los registros t&eacute;cnicos y las estad&iacute;sticas agregadas de visitas se tratan por motivos de seguridad del sitio y para entender y mejorar su uso (art. 6.1.f RGPD: inter&eacute;s leg&iacute;timo). No uso los datos para marketing, elaboraci&oacute;n de perfiles o decisiones automatizadas.</p><h2 class="h2" style="font-size: 28px; margin-top: 16px">Cookies y servicios de terceros</h2><p class="p">Este sitio no utiliza cookies de seguimiento ni herramientas publicitarias. Para conocer de forma agregada el n&uacute;mero de visitas, usa Cloudflare Web Analytics (Cloudflare, Inc.), una herramienta estad&iacute;stica que, seg&uacute;n la documentaci&oacute;n del proveedor, no utiliza cookies ni otros datos guardados en el navegador y no identifica a los visitantes individuales a partir de su direcci&oacute;n IP o navegador: las estad&iacute;sticas se refieren a p&aacute;ginas visitadas, pa&iacute;s y tipo de dispositivo, y no permiten identificarte. Las fuentes tipogr&aacute;ficas est&aacute;n alojadas en el propio sitio, por lo que la visita no implica contacto con servidores de terceros. El sitio contiene enlaces a Facebook, Instagram, LinkedIn, Google Maps, WhatsApp y al registro en l&iacute;nea del Colegio de Psic&oacute;logos del Lazio: hasta que no haces clic en un enlace no se transmite nada a estos servicios; despu&eacute;s del clic se aplican sus propias pol&iacute;ticas. Al enviar el formulario de contacto, los datos que introduces pasan por los servidores de FormSubmit, un servicio de terceros que los reenv&iacute;a a mi correo.</p><h2 class="h2" style="font-size: 28px; margin-top: 16px">Conservaci&oacute;n</h2><p class="p">Los mensajes enviados desde el formulario son reenviados a mi correo por el servicio FormSubmit (formsubmit.co), que me los transmite y puede conservarlos durante un breve per&iacute;odo; no se guardan en el sitio. Los mensajes y los datos de contacto que me env&iacute;as se conservan durante el tiempo necesario para responder y, si no se inicia un proceso terap&eacute;utico, no m&aacute;s de 12 meses. Los registros de navegaci&oacute;n los conserva el proveedor de alojamiento durante los plazos previstos por su propio servicio. Si iniciamos un proceso terap&eacute;utico, los datos cl&iacute;nicos y administrativos se tratar&aacute;n con una pol&iacute;tica separada, que te entregar&eacute; en la primera entrevista, respetando el secreto profesional y el C&oacute;digo Deontol&oacute;gico de los Psic&oacute;logos Italianos.</p><h2 class="h2" style="font-size: 28px; margin-top: 16px">Destinatarios</h2><p class="p">Los datos no se difunden ni se venden. Pueden ser tratados por el proveedor de alojamiento, el proveedor de correo electr&oacute;nico, el servicio de reenv&iacute;o del formulario de contacto (FormSubmit) y el proveedor de las estad&iacute;sticas (Cloudflare) como encargados del tratamiento, y comunicados a las autoridades solo en los casos previstos por la ley.</p><h2 class="h2" style="font-size: 28px; margin-top: 16px">Tus derechos</h2><p class="p">Puedes solicitar en cualquier momento el acceso a tus datos, la rectificaci&oacute;n, la supresi&oacute;n, la limitaci&oacute;n o la oposici&oacute;n al tratamiento, y la portabilidad de los datos (arts. 15-22 RGPD), escribiendo a los datos de contacto indicados arriba. Tambi&eacute;n tienes derecho a presentar una reclamaci&oacute;n ante la Autoridad Italiana de Protecci&oacute;n de Datos (<a href="https://www.garanteprivacy.it" target="_blank" rel="noopener">garanteprivacy.it</a>).</p>
</div>
'''
page_i18n('privacy.html',"es","Política de privacidad · Antonio Cervigni","Política de privacidad del sitio web del Dr. Antonio Cervigni, psicólogo y psicoterapeuta.",priv_es)

print('ES pages built')

# ---------------- Duplicate shared assets into en/ and es/ ----------------
for lang in ('en','es'):
    dst=OUT+lang+'/'
    os.makedirs(dst,exist_ok=True)
    for name in ('styles.css','favicon.svg','favicon.ico','icon-192.png','apple-touch-icon.png'):
        src=OUT+name
        if os.path.exists(src): shutil.copyfile(src,dst+name)
    src_img=OUT+'img'; dst_img=dst+'img'
    if os.path.exists(src_img):
        if os.path.exists(dst_img): shutil.rmtree(dst_img)
        shutil.copytree(src_img,dst_img)
print('assets duplicated into en/ and es/')
