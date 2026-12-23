"""All the words on the site. Edit here, then run build.py."""
import os

SITE_PATH = '/Portfolio'
SITE = 'https://gearborn.github.io' + SITE_PATH
EMAIL = os.environ.get('CONTACT_EMAIL', '')
LINKEDIN = 'https://www.linkedin.com/in/corey-hanley-11bba82b'
IMDB = 'https://www.imdb.com/name/nm6005858/'
MIDPOINT = 'https://cormhan.github.io/MidPoint/'
GEARBORN = 'https://gearborn.github.io/GearBorn-Demo/'

ATEP = 'Assistant to the Executive Producer and Social Media Coordinator'

# The order here is the order of the "next" links. art is an image name, or None.
CASES = [
 dict(slug='terrestrial', title='Terrestrial', job='Executive Producer', art='terrestrial', alt='Terrestrial theatrical poster, with the cast in a grid of old television screens',
  desc='Corey Hanley is an Executive Producer of Terrestrial, the independent feature directed by Steve Pink.',
  lede='A darkly comic science fiction thriller from director Steve Pink, and my most significant producing credit.',
  facts=[('My role', 'Executive Producer'), ('Director', 'Steve Pink'), ('Writers', 'Samuel Johnson and Connor Diedrich'), ('Festival premiere', 'Fantasia'), ('Distributor', 'Aero Films')],
  body='''<h2>The film</h2><p>Jermaine Fowler, James Morosini, Pauline Chalamet, Edy Modica, Rob Yang and Brendan Hunt star. Terrestrial premiered at the Fantasia International Film Festival in Montréal, and Aero Films released it in theaters in the US and Canada.</p>'''),
 dict(slug='the-cw', title='The CW', job='Coordinator, Development', art='logo-cw', logo=1, alt='The CW logo',
  desc='Development at The CW: The Winchesters, Walker: Independence, Gotham Knights and Wild Cards.',
  lede='I helped the network’s development team keep a slate of shows moving, from first pitch to delivery.',
  facts=[('My role', 'Coordinator, Development'), ('Shows during my time there', 'The Winchesters, Walker: Independence, Gotham Knights, Wild Cards')],
  body='''<h2>Keeping a slate on track</h2><p>A network show passes through many hands. I was a point of contact between creative, business affairs, production, post, events, marketing and our outside partners, and I kept the trackers that showed where each project stood.</p>
<h2>Notes and acquisitions</h2><p>I gave notes on outlines, drafts and cuts. I also assessed international and domestic series the network was thinking of acquiring, looking at both the creative and the data, to help inform buying decisions.</p>
<p>I later worked on Wild Cards again from the studio side, at Blink49 Studios.</p>'''),
 dict(slug='generation', title='Genera+ion', job=ATEP, art='generation', alt='Genera+ion poster: the young cast lying together on a striped blanket',
  desc='How Corey Hanley reorganized on-set video playback for the HBO Max series Genera+ion.',
  lede='Teenagers live on their phones, so the show did too. I made sure those screens were ready before the camera rolled.',
  facts=[('My role', ATEP), ('Network', 'HBO Max')],
  gal=[('gen-screen-1', 'A character holds a phone showing a group chat and a photo captioned Does this work? y or n?', 'A group chat'), ('gen-screen-2', 'A character types a caption over a photo on her phone', 'A story being captioned'), ('gen-screen-3', 'A phone showing a social media post from the account boandarrow_', 'A character’s feed')],
  galh='Screens from the show',
  body='''<h2>The delays</h2><p>The texts, posts and feeds in Genera+ion were played back on real phones during the take. When a screen wasn’t built correctly, or hadn’t been approved, the crew had to wait. Some of those waits ran for hours.</p>
<h2>What changed</h2><p>I took over video playback and moved the work earlier. I ran the department’s meetings, set deadlines, managed the creation of each asset and took approvals straight to the showrunners. Screens arrived on set approved and ready to shoot, and the long delays came down.</p>
<h2>Outside the show</h2><p>I also worked with the cast on photo and video for HBO Max’s marketing team, posted for the show’s social accounts, and was part of its mural campaign in New York.</p>'''),
 dict(slug='and-just-like-that', title='And Just Like That…', job=ATEP, art='ajlt', alt='And Just Like That poster with Cynthia Nixon, Sarah Jessica Parker and Kristin Davis',
  desc='Brand partnerships, key art shoots and social media for And Just Like That on HBO Max.',
  lede='A famous show came back, and a lot of people needed something from its set. I helped connect them.',
  facts=[('My role', ATEP), ('Network', 'HBO Max')],
  body='''<h2>Between the set and the studio</h2><p>I moved marketing and social media requests between production and the HBO teams in development, production, finishing, marketing, legal, publicity and events. I also organized key art shoots.</p>
<h2>Brands on screen</h2><p>I arranged a furniture shoot with West Elm, and worked with Starbucks to clear a scene and use one of its locations.</p>
<h2>Social</h2><p>I helped create the Instagram account dedicated to the show’s costumes, and gathered cast photos and video on set for the marketing team.</p>'''),
 dict(slug='disney-bundle', title='The Disney+ bundle', job='Marketing Asset Coordinator, Disney+', art='logo-disney', logo=1, alt='Disney+ logo',
  desc='Asset management for the Disney+, Hulu and ESPN+ bundle campaign, and marketing on more than 20 Disney+ series.',
  lede='One offer, three brands. I led asset management on the campaign for the Disney+, Hulu and ESPN+ bundle.',
  facts=[('My role', 'Marketing Asset Coordinator'), ('Company', 'Disney+')],
  body='''<h2>Three brands, one set of files</h2><p>A joint campaign only works if everyone is using the right version. I brought asset systems from several Disney brands together, so vendors and internal teams could get what they needed more easily.</p>
<h2>Beyond the bundle</h2><p>I supported print and video advertising for Disney+ and its shows, and coordinated social and localization needs on more than 20 series.</p>'''),
 dict(slug='the-man-who-calculated-death', title='The Man Who Calculated Death', job='Cover art and asset delivery', art='podcast', alt='Cover art for the podcast The Man Who Calculated Death',
  desc='Corey Hanley created the cover art for The Man Who Calculated Death, a 2025 Webby Honoree documentary podcast.',
  lede='A documentary podcast about a family and its wartime past needed one image to carry it. I made the cover.',
  facts=[('My role', 'Cover art and asset delivery, as Manager of Development and Production'), ('Company', 'Discount Sushi, Jon Cryer’s production company'), ('Distribution', 'Licensed by Wondery+ and Amazon'), ('Recognition for the show', '2025 Webby Honoree, Documentary')],
  body='''<h2>Making the cover</h2><p>I hired designers to explore several concepts and developed the ideas with them. Then I finished the final artwork myself in Photoshop. It went on to run on a billboard in Times Square.</p>
<h2>Trailers and launch</h2><p>I managed the final assets and delivery for the audio and video trailers, and the video trailer ran on Prime Video. The trailer launched at number one on the podcast charts, and the series launched in the top 20 for history.</p>'''),
 dict(slug='intel', title='Intel', job='Designer and builder, for Blink49 Studios', art=None,
  desc='An internal market-intelligence platform Corey Hanley designed and built for a television development team.',
  lede='Development teams run on knowing what everyone else is making. I built one place to find out.',
  facts=[('My role', 'Designer and builder'), ('Made for', 'Blink49 Studios, internal use'), ('Access', 'Private. Its screens and data aren’t shown here')],
  body='''<h2>The opportunity</h2><p>Tracking the television market usually means reading the trade press each day and copying what matters into a spreadsheet. Submissions and scripts often live somewhere else again. It’s useful work, but it takes time away from reading and developing.</p>
<h2>What I built</h2><p>Intel gathers industry news into a searchable grid of projects, people, dates and status. It also gives each incoming submission a draft logline and summary, which can be read aloud. It began with scripted television, and I widened it to other parts of the business as the volume of information grew.</p>
<h2>Smaller tools for the same team</h2><p>I’ve also made a tool that shows what changed between two script drafts, one that prepares submission emails, and a form that gives deal memos the same structure every time.</p>'''),
 dict(slug='midpoint', title='MidPoint', job='Creator', art='midpoint', app=1, alt='MidPoint app: two neighborhoods chosen, a slider for who travels further, and a map of ranked meeting spots',
  desc='MidPoint is a web app by Corey Hanley that finds a fair place to meet for a meal in Los Angeles.',
  lede='Two people, opposite sides of Los Angeles, one lunch. MidPoint finds the fair place to meet.',
  facts=[('My role', 'Creator, designer and developer'), ('Status', 'Live')], link=(MIDPOINT, 'Open MidPoint'),
  body='''<h2>A real assistant’s problem</h2><p>Assistants all over Los Angeles book lunches between people who work far apart. Halfway on a map isn’t always halfway in practice, especially with a mountain range in between.</p>
<h2>How it works</h2><p>Choose two neighborhoods. MidPoint works out which areas suit both people, then ranks places to eat, with filters for reservations, parking and price. A slider labeled “Who wears the pants” decides who travels further. Feedback from other assistants helps shape it.</p>'''),
 dict(slug='gearborn', title='GearBorn', job='Creator and writer', art='gearborn', wide=1, alt='GearBorn key art: a bee motorcycle, a red pickup and a pink rabbit car racing out of a neon city',
  desc='GearBorn is an original world by Corey Hanley about young racers and living, evolving cars. Play the browser demo.',
  lede='An original world about young racers and the living, evolving vehicles they bond with.',
  facts=[('My role', 'Creator, writer and game developer'), ('Playable now', 'Browser demo'), ('In development', 'The full game'), ('Possible later', 'Comic, toys and series')], link=(GEARBORN, 'Play the demo'),
  gal=[('gearborn-menu', 'GearBorn main menu with story mode, garage and training', 'Main menu'), ('gearborn-forge', 'The Forge, a grid of collectible vehicles', 'The Forge, where new vehicles are unlocked'), ('gearborn-race', 'A top-down race with five vehicles at the finish line', 'A race')],
  galh='From the game',
  body='''<h2>The world</h2><p>GearBorn are vehicles with minds of their own. They’re born, not built, and they evolve as they learn to trust the racer beside them. The story follows Mylo Ziggs, an 18-year-old trying to become a top racer, through a circuit of cities that each have their own style and champion.</p>
<h2>Where it stands</h2><p>I wrote the story bible and I’m building the game. It has a story mode, races, training, and a garage for upgrades. I’ve planned the world so it could grow into a comic, a toy line or a series, but the game comes first.</p>'''),
]
BY = {c['slug']: c for c in CASES}

CREDITS = [('Executive Producer', 'Terrestrial', 'terrestrial'),
 (ATEP, 'Genera+ion', 'generation'),
 (ATEP, 'And Just Like That…', 'and-just-like-that'),
 ('Assistant to the Executive Producer', 'Dune: Prophecy', None),
 ('Coordinator, Development', 'The Winchesters', 'the-cw'), ('Coordinator, Development', 'Walker: Independence', 'the-cw'),
 ('Coordinator, Development', 'Gotham Knights', 'the-cw'),
 ('Coordinator, then Assistant, Development', 'Wild Cards', 'the-cw'),
 ('Assistant, Development', 'Meatballs', None),
 ('Cover art and asset delivery', 'The Man Who Calculated Death', 'the-man-who-calculated-death')]

# id, name, promise, description, what you can ask for, message subject, message starter
SERVICES = [
 ('websites', 'Websites', 'You run your business. I’ll take care of your website.',
  'You talk to me, in plain language, and I handle the design, the writing, the technical setup and the launch. If you already have a site that’s out of date, I can rebuild it or bring it up to date.',
  ['Personal and portfolio sites', 'Small business sites', 'Redesigns of older sites', 'Single landing pages', 'Updates and maintenance', 'Help with domains and hosting'],
  'Website project', 'Hi Corey,\n\nI need help with a website.\n\nWhat I do:\nMy current site, if I have one:\nWhat I would like it to do:\nWhen I need it:\n'),
 ('writers', 'Consulting for writers', 'An honest read from someone who works in development.',
  'I consult with writers through Stage 32, a community that connects unrepresented writers with industry executives. I can tell you how your script or pitch comes across from the other side of the table, and help you make the materials clearer.',
  ['Script notes', 'Pitch feedback', 'Pitch decks and one-sheets', 'Loglines and synopses'],
  'Consulting for writers', 'Hi Corey,\n\nI am a writer and I would like help with a project.\n\nThe project:\nWhat I have so far (script, pitch, outline):\nWhat I need:\n'),
 ('tools', 'Custom tools', 'Give the repetitive part of the job to something built for it.',
  'If your week includes copying between spreadsheets, retyping the same document or chasing a status, a small custom tool can often do it. I’ll look at how you work now and build only what you need.',
  ['Replacements for unwieldy spreadsheets', 'Trackers and dashboards', 'Document and email preparation', 'Simple automation of office tasks'],
  'Custom tool', 'Hi Corey,\n\nThere is a task I would like to make easier.\n\nThe task:\nHow we do it now:\nWho uses it:\n'),
]
STEPS = [('We talk', 'You tell me what you need. No technical knowledge required.'), ('I send a plan', 'You get a clear scope and a price before any work starts.'),
 ('I build it', 'I design and make it.'), ('We review', 'We go through it together.'), ('It goes live', 'I launch it and provide the support we agreed.')]

ASKS = [('A role in film or television', 'Development, production or creative roles', 'Career opportunity', 'Hi Corey,\n\nI am getting in touch about a role.\n\nCompany:\nPosition:\n'),
 ('Help with a script or pitch', 'Notes, feedback and pitch materials for writers', SERVICES[1][5], SERVICES[1][6]),
 ('A website', 'A new site, a redesign or updates', SERVICES[0][5], SERVICES[0][6]),
 ('A custom tool', 'Trackers, documents and everyday office tasks', SERVICES[2][5], SERVICES[2][6]),
 ('A creative collaboration', 'GearBorn, MidPoint, party games or an idea of yours', 'Collaboration', 'Hi Corey,\n\n'),
 ('Something else', 'Questions and introductions', 'Hello', 'Hi Corey,\n\n')]

RESUME = [
 ('Assistant, Development', 'Blink49 Studios, Los Angeles', 'April 2025 to present', ['Create pitch decks, visual presentations and development materials for international scripted projects', 'Track pipelines, scripts and submissions across several territories', 'Research IP, writers and market trends in the US, Canada, the UK and Australia', 'Coordinate between internal teams and writers, producers and executives', 'Designed and built internal tools for market tracking, draft comparison and submissions']),
 ('Manager of Development and Production', 'Discount Sushi, Jon Cryer’s production company, Burbank', 'August 2023 to November 2024', ['Sourced books, articles and formats for television adaptation, and tracked market trends', 'Created pitch decks, one-sheets and presentation materials for TV and podcasts', 'Built talent lists and supported packaging through outreach to agents and managers', 'Created the cover art and managed final asset delivery for The Man Who Calculated Death, licensed by Wondery+ and Amazon', 'Supported option agreements and partnerships']),
 ('Coordinator, Development', 'The CW, Burbank', 'May 2022 to February 2023', ['Coordinated developing shows from idea to delivery across creative, business affairs, production, post and marketing', 'Gave notes on outlines, drafts and cuts', 'Maintained development trackers and project grids', 'Analyzed international and domestic acquisitions to inform buying decisions']),
 (ATEP, 'HBO Max, Los Angeles and New York', 'September 2020 to April 2022', ['Worked on Genera+ion, And Just Like That… and, as Assistant to the Executive Producer, Dune: Prophecy in pre-production', 'Oversaw on-set video playback, including asset development, approvals and delivery, reducing hours-long delays', 'Coordinated marketing and social media between production and HBO executive teams', 'Gave feedback on drafts and cuts, working directly with showrunners']),
 ('Marketing Asset Coordinator', 'Disney+, Burbank', 'November 2019 to September 2020', ['Supported print and video campaigns, with social and localization needs on more than 20 series', 'Led asset management on the Disney+, Hulu and ESPN+ bundle campaign']),
]

JOBS = [('Blink49 Studios', 'Assistant, Development', 'I create pitch decks and development materials for international scripted projects, track submissions and scripts across several territories, and research books, writers and trends in the US, Canada, the UK and Australia.'),
 ('Discount Sushi', 'Manager of Development and Production', 'At Jon Cryer’s production company I looked for books, articles and formats to adapt, built talent lists, reached out to agents and managers, and supported option agreements. I also made pitch materials for television and podcasts.'),
 ('The CW', 'Coordinator, Development', 'I coordinated shows from idea to delivery, gave notes on outlines, drafts and cuts, and assessed series the network was considering buying.'),
 ('HBO Max', ATEP, 'I worked on three series. I ran on-set video playback, connected production with HBO’s marketing teams, and gave feedback on drafts and cuts. For Dune: Prophecy I compared tax incentives for filming in Europe, Canada, Australia and New Zealand.'),
 ('Disney+', 'Marketing Asset Coordinator', 'I supported campaigns across more than 20 series and led asset management for the Disney+, Hulu and ESPN+ bundle.'),
 ('One Race and Nicholas Sparks Productions', 'Development', 'My earlier development experience, at the companies of Vin Diesel and Nicholas Sparks.')]


def portrait():
    """Save a photo as assets/img/portrait.jpg (or .png, .webp) and rebuild. Until then a monogram holds the space."""
    here = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'img')
    for ext in ('webp', 'jpg', 'jpeg', 'png'):
        if os.path.exists(f'{here}/portrait.{ext}'):
            return f'<div class="portrait"><img src="[[/assets/img/portrait.{ext}]]" alt="Corey Hanley"></div>'
    return '<div class="portrait" aria-hidden="true">CH</div>'


def build(page, img, mail, ld, address):
    urls = []

    def add(path, *a, **k):
        urls.append(path)
        page(path, *a, **k)

    def roll(items, still=None):
        o = ''
        for r, t, s in items:
            inner = f'<span class="r">{r}</span><span class="t">{t}</span>'
            i = f' data-still="{still[s]}"' if still and s in still else ''
            o += f'<li><a href="[[/work/{s}/]]"{i}>{inner}</a></li>' if s else f'<li><div>{inner}</div></li>'
        return f'<ul class="credits">{o}</ul>'

    person = {'@context': 'https://schema.org', '@type': 'Person', 'name': 'Corey Hanley', 'url': SITE+'/', 'jobTitle': 'Television and film development', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Los Angeles', 'addressRegion': 'CA'}, 'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'Washington University in St. Louis'}, 'sameAs': [LINKEDIN, IMDB]}

    # HOME
    order = ['terrestrial', 'generation', 'and-just-like-that', 'the-man-who-calculated-death']
    home = [CREDITS[0], CREDITS[1], CREDITS[2], ('Coordinator, Development', 'The CW', 'the-cw'), ('Marketing Asset Coordinator', 'The Disney+ bundle', 'disney-bundle'), CREDITS[9]]
    art = {s: i for i, s in enumerate(order)}
    add('/', 'Corey Hanley, television and film development in Los Angeles', 'Corey Hanley works in television and film development in Los Angeles. Executive Producer of Terrestrial, with experience at The CW, HBO Max, Disney+ and Blink49 Studios. Also available for websites, custom tools and consulting for writers.', f'''
<section class="hero"><div class="wrap"><div>
<h1>I help good stories get made.</h1>
<p class="lede">I’m Corey Hanley. I’ve spent ten years in television and film, across development, production and marketing. I also design websites and practical tools for people who’d rather not do it themselves.</p>
<div class="acts"><a class="btn" href="[[/entertainment/]]">See my experience</a><a class="btn line" href="[[/services/]]">Hire me for a project</a></div>
</div><figure><a href="[[/work/terrestrial/]]">{img('terrestrial', 'Terrestrial theatrical poster', '(max-width:700px) 260px, 400px', True)}</a><figcaption>Terrestrial, directed by Steve Pink. I’m an Executive Producer.</figcaption></figure></div></section>
<section class="rooms" aria-label="Where I’ve worked"><div class="wrap"><p class="soft">I’ve worked at</p><ul><li>Blink49 Studios</li><li>Discount Sushi</li><li>The CW</li><li>HBO Max</li><li>Disney+</li><li>One Race</li><li>Nicholas Sparks Productions</li></ul></div></section>
<section class="dark"><div class="wrap band"><h2>Selected credits</h2>
<div class="roll"><div class="stills" aria-hidden="true">{''.join(img(BY[s]['art'], '', '(max-width:980px) 220px, 300px', cls='on' if i == 0 else '') for i, s in enumerate(order))}</div>
{roll(home, art)}</div>
<div class="acts"><a class="btn pale" href="[[/work/]]">See selected work</a></div></div></section>
<section class="wrap band"><div class="split"><h2>Need something made?</h2><p class="lede">I’m available for selected outside projects. You deal directly with me from the first conversation to the finished work.</p></div>
<ul class="rows inset">{''.join(f'<li><h3><a href="[[/services/]]#{i}">{t}</a></h3><p>{h}</p></li>' for i, t, h, *_ in SERVICES)}</ul></section>
<section class="mist"><div class="wrap band"><div class="wideimg"><a href="[[/work/gearborn/]]">{img('gearborn', BY['gearborn']['alt'], '(max-width:1320px) 92vw, 1200px')}</a></div>
<div class="split inset"><h2>Things of my own</h2><div class="stack"><p class="lede">Outside work I’m building GearBorn, an original world of living cars with a game you can play now. I also made MidPoint, an app that finds a fair place to meet for lunch.</p><p><a href="[[/ventures/]]">See my ventures</a></p></div></div></div></section>''',
        extra=ld(person)+ld({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Corey Hanley', 'url': SITE+'/'}))

    # ENTERTAINMENT
    add('/entertainment/', 'Film and television experience | Corey Hanley', 'Development, production and marketing experience at Blink49 Studios, Discount Sushi, The CW, HBO Max and Disney+, with credits and résumé.', f'''
<section class="wrap band"><h1>Film and television</h1><div class="split inset"><div class="acts flush"><a class="btn" href="[[/resume/]]">Read my résumé</a><a class="btn line" href="{IMDB}">IMDb</a><a class="btn line" href="{LINKEDIN}">LinkedIn</a></div>
<div class="stack"><p class="lede">I’m a development professional who has also worked on set and in marketing. I find material, work with writers, build the pitch, and understand what happens to a show after someone says yes.</p>
<p>During my career, the companies I’ve worked for have sold shows to ABC, NBC, CBS, FOX, Freeform, HBO, The CW, Disney+ and Bell Media.</p></div></div></section>
<section class="dark"><div class="wrap band"><h2>Credits</h2><div class="inset narrow">{roll(CREDITS)}</div></div></section>
<section class="wrap band"><h2>Experience</h2><p class="soft" style="margin-top:12px">Most recent first. Dates are on my <a href="[[/resume/]]">résumé</a>.</p>
<div class="rows inset">{''.join(f'<section><div><h3>{c}</h3><p class="job">{j}</p></div><p>{d}</p></section>' for c, j, d in JOBS)}</div></section>
<section class="mist"><div class="wrap band split"><h2>Education</h2><p class="lede">Washington University in St. Louis, Olin Business School. Bachelor of Science in Business Administration, with a major in Marketing and a minor in Writing.</p></div></section>''', extra=ld(person))

    # WORK INDEX
    def tile(s, line, cls=''):
        c = BY[s]
        u = f'[[/work/{s}/]]'
        kind = 'logo wide' if c.get('logo') else 'app wide' if c.get('app') else 'word wide' if not c['art'] else 'wide' if c.get('wide') else 'tall'
        pic = f'<a class="pic {kind}" href="{u}" tabindex="-1" aria-hidden="true">' + (img(c['art'], '', '(max-width:700px) 92vw, 600px') if c['art'] else 'Intel') + '</a>'
        return f'<article class="tile {cls}">{pic}<h3><a href="{u}">{c["title"]}</a></h3><p class="job">{c["job"]}</p><p>{line}</p></article>'
    add('/work/', 'Selected work | Corey Hanley', 'Case studies from film, television, podcasts and software: Terrestrial, The CW, Genera+ion, And Just Like That, Disney+, Intel, MidPoint and GearBorn.', f'''
<section class="wrap band"><h1>Selected work</h1></section>
<section class="dark"><div class="wrap band lead"><a href="[[/work/terrestrial/]]" tabindex="-1" aria-hidden="true">{img('terrestrial', '', '(max-width:700px) 92vw, 460px', True)}</a><div class="stack"><h2><a href="[[/work/terrestrial/]]">Terrestrial</a></h2><p class="lede">An independent feature from director Steve Pink. I’m an Executive Producer.</p><p><a href="[[/work/terrestrial/]]">Read about Terrestrial</a></p></div></div></section>
<section class="wrap band"><h2>Television, podcasts and marketing</h2><div class="tiles inset">
{tile('generation', 'Getting every phone screen ready before the camera rolled.')}{tile('and-just-like-that', 'Partnerships, key art shoots and social media.')}{tile('the-man-who-calculated-death', 'The cover that ran in Times Square.')}
{tile('the-cw', 'Development on a network slate.', 'half')}{tile('disney-bundle', 'Three brands sharing one campaign.', 'half')}</div></section>
<section class="mist"><div class="wrap band"><h2>Software and original projects</h2><div class="tiles inset">
{tile('gearborn', 'An original world, and a game you can play now.')}{tile('midpoint', 'A fair place to meet for lunch in Los Angeles.')}{tile('intel', 'One place for a development team to follow the market.')}</div></div></section>''', og='terrestrial')

    # CASE STUDIES
    for i, c in enumerate(CASES):
        n = CASES[(i+1) % len(CASES)]
        wide, a_ = c.get('wide'), c['art']
        side = '' if wide or not a_ else f'<div>{img(a_, c["alt"], "(max-width:700px) 300px, 420px", True, "mark" if c.get("logo") else "")}</div>'
        flow = '' if c['slug'] != 'intel' else '''<section class="dark"><div class="wrap band"><h2>How it fits together</h2><div class="flow" role="img" aria-label="Diagram: industry news, submissions and documents feed into Intel, which provides a searchable grid, draft summaries and reading aloud"><ul><li>Industry news</li><li>Submissions</li><li>Scripts and documents</li></ul><span></span><div class="hub">Intel</div><span></span><ul><li>A searchable market grid</li><li>Draft loglines and summaries</li><li>Submissions read aloud</li></ul></div></div></section>'''
        gal = '' if 'gal' not in c else f'<section class="mist"><div class="wrap band"><h2>{c["galh"]}</h2><div class="gal inset">' + ''.join(f'<figure>{img(a, b)}<figcaption>{d}</figcaption></figure>' for a, b, d in c['gal']) + '</div></div></section>'
        link = f'<div class="acts"><a class="btn" href="{c["link"][0]}">{c["link"][1]}</a></div>' if 'link' in c else ''
        add(f'/work/{c["slug"]}/', f'{c["title"]} | Corey Hanley', c['desc'], f'''
<section class="wrap case-head {'' if side else 'solo'}"><div><h1>{c['title']}</h1><p class="lede">{c['lede']}</p>{link}</div>{side}</section>
{f'<div class="wrap wideimg">{img(a_, c["alt"], "(max-width:1320px) 92vw, 1200px", True)}</div>' if wide else ''}
<section class="wrap band split"><dl class="facts">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in c['facts'])}</dl><div class="prose">{c['body']}</div></section>
{flow}{gal}<div class="next"><div class="wrap"><a href="[[/work/{n['slug']}/]]">Next: {n['title']}</a><a href="[[/work/]]">All selected work</a></div></div>''', og=c['slug'])

    # SERVICES
    add('/services/', 'Websites, consulting for writers and custom tools | Corey Hanley', 'Website design for small businesses and professionals, script and pitch consulting for writers, and custom tools for everyday work. You deal directly with Corey Hanley in Los Angeles.', f'''
<section class="wrap band"><h1>Tell me what you need. I’ll take it from there.</h1><p class="lede inset">I help small businesses and independent professionals with websites and practical tools, and writers with their scripts and pitches. You work directly with me, and I’ll explain everything in plain language.</p><div class="acts"><a class="btn" href="{mail('Project inquiry')}">Discuss your project</a></div></section>
<section class="wrap tail"><div class="rows">{''.join(f"""<section id="{i}"><h2>{t}</h2><div><p class="lede">{h}</p><p style="margin-top:16px">{d}</p><ul class="gets">{''.join(f'<li>{x}</li>' for x in g)}</ul><div class="acts"><a class="btn line" href="{mail(s, b)}">Request a quote</a></div></div></section>""" for i, t, h, d, g, s, b in SERVICES)}</div></section>
<section class="mist"><div class="wrap band"><h2>How we’ll work together</h2><ol class="steps">{''.join(f'<li><div><h3>{a}</h3><p>{b}</p></div></li>' for a, b in STEPS)}</ol></div></section>
<section class="wrap band split"><h2>Good to know</h2><div class="stack"><p>I work full time in television. Outside projects depend on my availability, and I don’t take on anything that competes with my job. I’ll be clear about both before we begin.</p><p>I designed and built this website. For other examples of what I make, see <a href="[[/work/midpoint/]]">MidPoint</a> and <a href="[[/work/gearborn/]]">GearBorn</a>.</p></div></section>''',
        extra=''.join(ld({'@context': 'https://schema.org', '@type': 'Service', 'name': t, 'description': h, 'provider': {'@type': 'Person', 'name': 'Corey Hanley', 'url': SITE+'/'}}) for _, t, h, *_ in SERVICES))

    # VENTURES
    add('/ventures/', 'Ventures: GearBorn, MidPoint and party games | Corey Hanley', 'Independent projects by Corey Hanley: the GearBorn game and story world, the MidPoint app, and party games played on a TV and phones.', f'''
<section class="wrap band"><h1>Ventures</h1><p class="lede inset">Projects I own and make in my own time. If one of them interests you as a partner, publisher or player, I’d like to hear from you.</p></section>
<section class="wideimg">{img('gearborn', BY['gearborn']['alt'], '100vw', True)}</section>
<section class="wrap band split"><div><h2>GearBorn</h2><div class="acts"><a class="btn" href="{GEARBORN}">Play the demo</a><a class="btn line" href="[[/work/gearborn/]]">Read about GearBorn</a></div></div>
<div class="stack"><p class="lede">An original story world about young racers who bond with living, evolving vehicles. I created it, wrote its story bible and develop the game.</p><p>A demo is playable now in a browser. The full game is in development. A comic, toys and a series are ideas for later.</p></div></section>
<section class="mist"><div class="wrap band venture"><div class="shot">{img('midpoint', BY['midpoint']['alt'])}</div><div><h2>MidPoint</h2><p class="lede" style="margin-top:20px">Enter two Los Angeles neighborhoods and get a ranked list of fair places to meet for a meal. Made by an assistant, for assistants.</p><p style="margin-top:16px">It’s live now.</p><div class="acts"><a class="btn" href="{MIDPOINT}">Open MidPoint</a><a class="btn line" href="[[/work/midpoint/]]">Read about MidPoint</a></div></div></div></section>
<section class="wrap band"><div class="rows"><section><h2>Party games</h2><div><p class="lede">A set of games for a room full of people. The TV is the board, and everyone plays from their own phone.</p><p style="margin-top:16px">There’s nothing to install and no controllers to find. I’ve built several games with live multiplayer, and I’m happy to give a demonstration.</p><div class="acts"><a class="btn line" href="{mail('Party games demo')}">Ask for a demo</a></div></div></section>
<section><h2>Cutout Studio</h2><div><p class="lede">Removes the background from a picture, right in the browser, with a brush for fixing the edges by hand.</p></div></section></div></section>''', og='gearborn')

    # ABOUT
    add('/about/', 'About Corey Hanley', 'Corey Hanley is a Los Angeles development professional with a marketing degree, a background in sports writing and a long memory for television.', '''
<section class="wrap band"><h1>About me</h1><div class="split inset"><div><p class="pull">I like stories that have comedy and heart. I’ve also seen an unusual amount of television.</p>[PORTRAIT]</div>
<div class="prose"><h2>Television first</h2><p>I grew up on Scrubs, The O.C., Parks and Recreation and Arrested Development. I can talk about Ted Lasso, but I’m just as happy to talk about The Knights of Prosperity. Much of what I’ve worked on has been about young adults, coming of age and the big moments in a life.</p>
<h2>Sports before that</h2><p>My first interest was sports business. I interned with the Washington Nationals, the Philadelphia Soul, Georgetown University and the Legg Mason tennis tournament, and I covered the Orioles as a Featured Columnist for Bleacher Report. I’m a New York Giants fan.</p>
<h2>Business and writing</h2><p>I studied marketing at Washington University’s Olin Business School, with a minor in writing. I’ve since worked in development, on set and in marketing, so I’m used to thinking about how a project will be made and sold while it’s still being written.</p>
<h2>And software</h2><p>I began making small tools to solve problems at my own desk, and kept going. Now I also design websites, and make <a href="[[/ventures/]]">games and apps</a> of my own.</p>
<p>I live in Los Angeles.</p></div></div></section>'''.replace('[PORTRAIT]', portrait()), extra=ld(person))

    # CONTACT
    if EMAIL:
        intro = 'Email is best. Write to me directly, or choose a subject below to start a message.'
        note = '<p class="soft" style="margin-top:24px">These open your email app with a message started for you. If nothing happens, copy the address above.</p>'
        copy = f'<button class="btn line" type="button" data-copy="{EMAIL}" hidden>Copy address</button><a class="btn line" href="{LINKEDIN}">LinkedIn</a>'
    else:
        intro = 'LinkedIn is the best way to reach me. Here’s what people usually write about.'
        note, copy = '', ''

    def ask(t, d, s, b):
        inner = f'<h2>{t}</h2><p class="soft">{d}</p>'
        return f'<li><a href="{mail(s, b)}">{inner}</a></li>' if EMAIL else f'<li><div>{inner}</div></li>'
    add('/contact/', 'Contact Corey Hanley', 'Contact Corey Hanley about film and television roles, script and pitch consulting, websites, custom tools or a collaboration.', f'''
<section class="wrap band"><h1>Get in touch</h1><p class="lede inset">{intro}</p>
<p style="margin-top:32px">{address()}</p><div class="acts">{copy}<a class="btn line" href="{IMDB}">IMDb</a></div></section>
<section class="wrap tail"><ul class="asks">{''.join(ask(*a) for a in ASKS)}</ul>{note}</section>''')

    # RESUME
    contact = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else f'<a href="{LINKEDIN}">linkedin.com/in/corey-hanley-11bba82b</a>'
    add('/resume/', 'Résumé | Corey Hanley', 'Résumé of Corey Hanley, film and television development professional in Los Angeles.', f'''
<div class="wrap band"><article class="cvsheet"><h1>Corey Hanley</h1><p style="margin-top:14px">Los Angeles, California. {contact}</p>
<div class="acts"><a class="btn" href="[[/assets/corey-hanley-resume.pdf]]" download>Download PDF</a><a class="btn line" href="{mail('Career opportunity')}">Contact me</a></div>
<p style="margin-top:28px">Development and production professional with ten years in entertainment, working across scripted television, film and podcasts. Experienced in pitch materials, creative and market research, and coordinating projects from idea to delivery.</p>
<h2>Film</h2><div class="role"><h3>Executive Producer, Terrestrial</h3><p>Independent feature directed by Steve Pink. Premiered at Fantasia and released in theaters by Aero Films.</p></div>
<h2>Experience</h2>{''.join(f'<section class="role"><h3>{t}</h3><p class="when">{w}. {d}</p><ul>'+''.join(f'<li>{x}</li>' for x in l)+'</ul></section>' for t, w, d, l in RESUME)}
<div class="role"><h3>Earlier development experience</h3><p>One Race and Nicholas Sparks Productions.</p></div>
<h2>Education</h2><div class="role"><h3>Washington University in St. Louis, Olin Business School</h3><p>Bachelor of Science in Business Administration. Major in Marketing, minor in Writing.</p></div>
<h2>Skills</h2><p>Keynote, PowerPoint and Google Slides. Script coverage and notes. IP sourcing and development grids. Photoshop and Adobe Creative Suite. Airtable. Website and software development.</p></article></div>''')

    page('/404.html', 'Page not found | Corey Hanley', 'This page could not be found.', '''<section class="wrap band"><h1>That page isn’t here</h1><p class="lede inset">It may have moved. Try <a href="[[/work/]]">selected work</a>, or go back to the <a href="[[/]]">home page</a>.</p></section>''', index=False)
    return urls
