from pathlib import Path
import json
base=Path('source/base.txt').read_text()
rows="""Evening Desert Safari|0|Desert safaris|6 hours|195|Follow the red ridges of Lahbab by 4×4 before settling in for an evening at camp.|Dubai pickup and drive to Lahbab;Dune drive and sunset photo stop;Camel ride and barbecue dinner|Quad bikes and reserved seating
Dubai City Tour|1|City tours|5 hours|250|See how Dubai grew from a creekside trading port into a city of glass towers.|Walk through Al Fahidi;Cross the creek by abra;Stop for skyline photos downtown|Observation deck admission and lunch
Dubai Marina Yacht|2|On the water|2 hours|350|Take a shared yacht past the marina towers and look back at JBR from the water.|Meet at the marina berth;Sail towards Bluewaters;Return along the waterfront with cold drinks|Hotel transfers and meals
Abu Dhabi Day Trip|3|City tours|9 hours|395|Spend a day in the capital with time for architecture and the seafront.|Depart Dubai by road;Visit Sheikh Zayed Grand Mosque;Follow the Corniche and stop at Heritage Village|Lunch and palace tickets
Morning Desert Safari|0|Desert safaris|4 hours|165|Fit a desert drive into the morning and be back in Dubai for lunch.|Early hotel pickup;Drive over the dunes with a guide;Try sandboarding and stop for photos|Breakfast and camp dinner
Quad Bike Safari|4|Adventure|4 hours|315|Pair a guided desert drive with a turn on a quad bike inside a designated riding area.|Transfer from Dubai;Equipment fitting and briefing;Guided riding session and dune photos|Extra riding time and meals
Private Desert Dinner|5|Desert safaris|5 hours|695|Share a quiet evening around a lantern-lit table tucked between the dunes.|Private pickup;Sunset walk and Arabic coffee;Dinner at a reserved table and return drive|Live entertainment and custom decorations
Sunrise Balloon Ride|6|Adventure|4 hours|995|Watch the light travel across the dunes from a balloon basket above the desert.|Pre-dawn transfer;Pilot briefing and shared flight;Landing pickup and breakfast|Flight video and private basket
Old Dubai & the Souks|7|City tours|3 hours|135|Explore shaded lanes, wind towers and the spice stalls on opposite banks of Dubai Creek.|Meet in Al Fahidi;Ride an abra to Deira;Walk through the spice and gold souks|Shopping and hotel pickup
Marina Dhow Dinner|8|On the water|2 hours|185|Spend the evening on a traditional wooden boat under the lights of Dubai Marina.|Board at the promenade;Buffet dinner on the water;Cruise past the illuminated skyline|Private deck and transfers
Burj Khalifa Lookout|9|Attractions|90 minutes|179|Look down on the fountain lake and trace the coastline from the observation decks.|Timed entry in Downtown Dubai;Lift to levels 124 and 125;Free time at the viewing windows|Sunset upgrade and transfers
Water Park Day|10|Attractions|Full day|320|Plan a day around slides, lazy rivers and shaded breaks on Palm Jumeirah.|Day entry to Aquaventure;Explore the river rides;Leave time for the beach|Lockers, meals and cabanas
Louvre Abu Dhabi|11|Attractions|3 hours|95|Follow a route through the galleries and finish under the patterned light of the dome.|Museum admission on Saadiyat Island;Self-guided gallery visit;Walk beside the water under the dome|Transfers and private guide
Sharjah Heritage Walk|12|City tours|4 hours|185|Discover Sharjah through its trading history, tiled market buildings and restored lanes.|Meet at the Central Souk;Explore the heritage district with a guide;Browse handicrafts at Souk Al Arsah|Transport from Dubai and purchases
Dubai in Two Days|1|Packages|2 days|425|Pair a morning in old Dubai with an evening on the red dunes the following day.|Day one guided city tour and abra crossing;Day two afternoon desert safari;Camp dinner and return transfer|Accommodation and other meals
Capital & Coast|11|Packages|2 days|695|Combine Abu Dhabi’s architecture with a second day on Dubai’s waterfront.|Day one mosque and Corniche drive;Day two shared yacht cruise;Cold drinks on board|Hotels, lunches and marina pickup"""
rows+='\n'+Path('source/catalog.txt').read_text()
options=json.loads(Path('source/options.json').read_text())
items=[]
for r in rows.splitlines():
 n,img,c,t,p,d,steps,out=r.split('|')
 city='Musandam Oman' if n.startswith('Dibba') else 'Abu Dhabi' if n.startswith(('Abu','Louvre','Emirates Park')) else 'Sharjah' if n.startswith('Sharjah') else 'Dubai'
 items.append(dict(name=n,img=int(img),category=c,time=t,price=int(p),desc=d,steps=steps.split(';'),out=out,city=city,url=n.lower().replace(' &','').replace(' ','-')+'.html'))
def pic(i):
 k=2 if i<4 else 3
 f='tours' if k==2 else 'experiences'
 if i>=13:f='collection';i-=13
 elif k==3:i-=4
 return f'<span class="photo" style="background-image:url({f}.png);background-size:{k*101}% {k*101}%;background-position:{i%k*100/(k-1)}% {i//k*100/(k-1)}%"></span>'
def unit(x):
 return 'per group' if x['name'] in ['NYE Private Yacht','Private Morning Safari'] else 'per guest'
def tiers(x):
 return ''.join(f"<p>{a[0]} · AED {a[1]:,} "+('per group' if len(a)>2 else 'per guest')+'</p>' for a in options.get(x['name'],[]))
def grid(group):
 return '<div class="grid">'+''.join(f"""<a class="card" data-city="{x['city']}" data-cat="{x['category']}" data-price="{x['price']}" href="{x['url']}">{pic(x['img'])}<small>{x['city']} · {x['time']}</small><div class="row"><h3>{x['name']}</h3><b>↗</b></div><p>From AED {x['price']:,} {unit(x)}</p></a>""" for x in group)+'</div>'
def link(url,title):return f'<a class="pill dark" href="{url}.html">{title} <b>↗</b></a>'
nav="""<header><a href="index.html"><img src="MARHABA.png" alt="Marhaba"></a><nav id="nav"><a href="tours.html">Experiences</a><a href="destinations.html">Destinations</a><a href="packages.html">Packages</a><a href="about.html">About</a><a href="contact.html">Contact</a></nav><a class="pill" href="booking.html">Plan your trip ↗</a><button id="menu" aria-label="Navigation" aria-expanded="false">☰</button></header>"""
foot="""<footer><div><strong>MARHABA</strong><p>UAE tours & experiences</p></div><div><a href="tours.html">All experiences</a><a href="destinations.html">Destinations</a><a href="packages.html">Packages</a><a href="new-year.html">New Year’s Eve</a><a href="booking.html">Plan your trip</a></div><div><a href="about.html">About us</a><a href="faq.html">FAQs</a><a href="contact.html">Contact</a><a href="terms.html">Booking terms</a><a href="privacy.html">Privacy</a></div></footer><aside>Local preview · Sample rates and itineraries · No live reservations</aside><script src="site.js"></script></body></html>"""
def page(slug,title,body,hero=''):
 Path(slug+'.html').write_text(base.split('<title>')[0]+f'<title>{title} | Marhaba UAE</title><link rel="stylesheet" href="style.css"><body>'+ (hero or nav)+'<main>'+body+'</main>'+foot)
def intro(label,title,desc):return f'<small>{label}</small><h1>{title}</h1><p class="lead">{desc}</p>'
def block(title,body):return '<section><h2>'+title+'</h2>'+body+'</section>'
hero=base[base.index('<div class="hero"'):base.index('<header>')]+nav+base[base.index('<div class="copy">'):base.index('<main>')].replace('#tours','tours.html')
cities=['Dubai','Abu Dhabi','Sharjah']
stories=['Start by the creek, cross to the souks and head for the dunes as the day cools.','Build a day around the white domes of the Grand Mosque and the galleries on Saadiyat Island.','Spend a slower morning among tiled façades, courtyards and family-run shops.']
dest='<div class="grid">'
cities.append('Musandam Oman')
stories.append('Cross into Oman for a day on a wooden dhow in the sheltered waters off Dibba.')
for city,i,story in zip(cities,[1,3,12,13],stories):
 slug=city.lower().replace(' ','-')
 group=[x for x in items if x['city']==city or city=='Abu Dhabi' and x==items[15]]
 dest+=f'<a class="card" href="{slug}.html">{pic(i)}<h3>{city} ↗</h3><p>{story}</p></a>'
 page(slug,city,'<section>'+intro('Destinations',city,story)+grid(group)+'</section>')
dest+='</div>'
page('destinations','Destinations',block('The UAE & <em>Musandam</em>',dest))
season=[x for x in items if x['category']=='New Year’s Eve']
page('new-year','New Year’s Eve', '<section>'+intro('Dubai · 31 December','New Year’s Eve','Compare shared cruises and private charters. Confirm the event year, berth, boarding time and viewing route. Fireworks visibility varies.')+grid(season)+'</section>')
page('index','UAE tours & experiences',block('Signature <em>experiences</em>',grid(items[:4])+link('tours','View all experiences'))+block('Choose a <em>destination</em>',dest)+block('New Year’s <em>Eve</em>',grid(season[:4])+link('new-year','All festive sailings'))+block('More than <em>a day?</em>',grid(items[14:16])+link('packages','Compare packages')),hero)
for i,x in enumerate(items):
 steps=''.join('<li>'+s+'</li>' for s in x['steps'])
 related=[y for y in items if y!=x and y['category']==x['category']]
 page(x['url'][:-5],x['name'],f"""<section class="split">{pic(x['img'])}<div><a href="tours.html">← All experiences</a><br><br>{intro(x['city']+' · '+x['time'],x['name'],x['desc'])}<h3>From AED {x['price']:,} {unit(x)}</h3>{tiers(x)}<p>Sample rate · Subject to availability</p>{link('booking','Request this trip').replace('booking.html','booking.html?tour='+str(i))}</div></section><section class="split"><div><h3>Planned itinerary & inclusions</h3><ol>{steps}</ol></div><div><h3>Outside the estimate</h3><p>{x['out']}.</p><h3>Before booking</h3><p>Confirm the meeting point, timing, guest requirements and cancellation conditions with the operator before making plans.</p><a href="faq.html">Read travel FAQs ↗</a></div></section>"""+block('You may also like',grid(related[:3])))
def opts(values):return ''.join('<option>'+v+'</option>' for v in values)
page('tours','All experiences','<section>'+intro('UAE & Oman','All experiences','Find a morning outing, a full day away or a two-day itinerary.')+f"""<div class="filters"><input type="search" id="search" aria-label="Search tours" placeholder="Search experiences"><select id="city" aria-label="Destination"><option value="">All destinations</option>{opts(cities)}</select><select id="category" aria-label="Category"><option value="">All categories</option>{opts(dict.fromkeys(x['category'] for x in items))}</select><select id="sort" aria-label="Sort"><option>Featured</option><option>Lowest price</option><option>Highest price</option></select></div><div id="count" aria-live="polite"></div>"""+grid(items)+'</section>')
page('packages','Packages',block('Two days in <em>the UAE</em>',grid(items[14:16]))+block('Make it your own','<p>Tell us your dates, hotel area and the places you want to see. Mention any preferred private transfers or extra stops.</p>'+link('booking','Plan a custom trip')))
page('about','About us','<section class="split"><div>'+intro('About Marhaba','A welcome to the <em>UAE</em>','Marhaba means welcome. Our starting point is a simple question. How would you like to spend your time here?')+'<p>For an early start, choose a balloon flight or a drive into the dunes. For a slower afternoon, wander the souks and join a dinner cruise. Our itineraries show the stops, timing and optional extras so you can compare days at a glance.</p>'+link('destinations','Explore destinations')+'</div>'+pic(7)+'</section>')
faq=[('Is Musandam in the UAE?','Dibba cruises in this collection travel into Oman. Confirm the requirements for every traveller with the operator before finalising your plans.'),('Which New Year’s Eve boat should I choose?','Compare the Creek dhow for old Dubai, the marina for modern skyline views or a private charter for your own guest list. Confirm the departure pier and event year before making arrangements.'),('Which safari should I choose?','Choose the morning drive for a shorter trip, the evening safari for dinner at camp or the private dinner for a quieter setting.'),('How do I arrange pickup?','Check the itinerary for transfers. Include your hotel area in the request and confirm any additional pickup fee before booking.'),('Can children join?','Share the ages of children in your party so the operator can confirm eligibility, seating and child pricing. Shared trips use a single sample rate per guest. Charters are priced for the group.'),('Can we book a private outing?','Select Custom itinerary and describe your group, preferred stops and dates.'),('Does a request confirm my place?','No. This local demo records an inquiry only. No payment is taken or ticket issued.'),('What if plans change?','Confirm the change deadline, cancellation charges and weather alternatives in the written offer. These can vary by activity.')]
page('faq','FAQs',block('Common <em>questions</em>',''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)+link('contact','Ask a question')))
page('terms','Booking terms',block('Booking terms','<p>This preview illustrates proposed tours. Prices are examples in UAE dirhams. Images are generated illustrations and may differ from actual venues and vehicles.</p><h3>Before confirming</h3><p>Request written confirmation of the supplier, final total, taxes, inclusions, restrictions and pickup details. A saved inquiry does not reserve a place.</p><h3>Changes and refunds</h3><p>Cancellation and refund terms depend on the supplier and date. Review them before accepting an offer. This preview cannot process payments or refunds.</p>'))
page('privacy','Privacy',block('Privacy','<p>This site uses local images and scripts without analytics or advertising cookies. A downloaded request stays in your downloads folder. Opening the HTML directly does not send form data.</p><p>When the local server is running, submitting a form stores your name, email, message and trip details in a file on this computer until the site owner deletes it. Use test details only. Do not include payment or identity documents.</p>'))
for contact in (False,True):
 title='Contact us' if contact else 'Plan your trip'
 fields='' if contact else '<label>Experience<select id="choice" name="experience"><option>Custom itinerary</option>'+opts(x['name'] for x in items)+'</select></label><label id="tierLabel" hidden>Option<select id="tier" name="option"></select></label><label>Preferred date<input type="date" name="date" required></label><label>Guests<input name="guests" type="number" min="1" max="100" required value="2"></label><p id="estimate" aria-live="polite"></p>'
 page('contact' if contact else 'booking',title,'<section class="split"><div>'+intro('Marhaba UAE',title,'Use sample details to try this local preview. No email or reservation will be sent.')+link('faq','Common questions')+'</div><div><form id="inquiry">'+fields+'<label>Your name<input name="name" required maxlength="80"></label><label>Email<input name="email" type="email" required maxlength="180"></label><label>Message<textarea name="message" maxlength="1500" '+('required' if contact else '')+' placeholder="Questions or special requests"></textarea></label><p><a href="privacy.html">Privacy</a> · <a href="terms.html">Booking terms</a></p><button class="pill dark" id="send">Download inquiry ↓</button></form><div id="status" role="status"></div></div></section>')
Path('style.css').write_text(base.split('<style>')[1].split('</style>')[0]+Path('source/extra.css').read_text())
Path('site.js').write_text('const variants='+json.dumps([options.get(x['name'],[]) for x in items])+';const rates='+json.dumps([x['price'] for x in items])+';\n'+Path('source/app.js').read_text())
