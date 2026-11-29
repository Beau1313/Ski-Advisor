"""Burgers and Brews: 25 ski-town burger-and-beer favorites (guides/burgers-and-brews.html), plus the
"Après" line on each matching resort page. Picked from local tourism sites, ski magazines and travel guides,
not from our own visits; the page says so. Websites were checked to be each spot's own site (or its hotel's
or resort's official page) in November 2026. Restaurants close and change hands: re-check each season."""

# (spot, ski area label, resort ids on this site, website, what it's known for)
APRES = [
 ("Rockies", [
  ("Mangy Moose Saloon", "Jackson Hole, WY", ["jackson"], "https://mangymoose.com/pages/saloon",
   "A Teton Village classic steps from the tram: the saloon's Classic Burger, local beer and live music."),
  ("No Name Saloon", "Park City, UT", ["parkcity"], "https://www.nonamesaloon.com/",
   "Main Street's rowdy local favorite, home of a famous half-pound buffalo burger. 21 and over."),
  ("Grumpy's", "Sun Valley, ID", ["sun-valley-bald-mountain", "sun-valley-dollar-mountain"], "https://grumpyssunvalley.com/",
   "A no-frills Ketchum burger shack since 1978, known for its burgers and 32-ounce schooners of beer."),
  ("Bully Ranch", "Vail, CO", ["vail"], "https://sonnenalp.com/dining/bully-ranch/",
   "A long-time Vail Village burger stop in the Sonnenalp Hotel, with a patio and après crowd."),
  ("Empire Burger", "Breckenridge, CO", ["breckenridge"], "https://www.empireburger.com/",
   "A Main Street burger bar often voted best burger in Summit County, with beer and hard shakes."),
  ("Ajax Tavern", "Aspen, CO", ["aspen-mountain", "aspen", "aspen-highlands"], "https://www.thelittlenell.com/dine/ajax-tavern",
   "At the base of Aspen Mountain by the gondola, famous for its Wagyu double cheeseburger and truffle fries."),
  ("Telluride Brewing", "Telluride, CO", ["telluride"], "https://www.telluridebrewingco.com/taproom",
   "A local brewery taproom known for its smash burgers alongside its own beer."),
  ("Public House", "Crested Butte, CO", ["crested-butte"], "https://publichousecb.com/",
   "A historic Elk Avenue saloon and the official taproom of Irwin Brewing, with burgers on the menu."),
  ("Slopeside Grill", "Steamboat, CO", ["steamboat"], "https://www.slopesidegrill.com/",
   "A ski-in spot at the base of Mt. Werner for classic American food and après on the patio."),
  ("Scissorbills Saloon", "Big Sky, MT", ["bigsky"], "https://www.scissorbills.com/",
   "A small, privately owned saloon in the Mountain Village with pub food and Montana craft beer."),
  ("Porcupine Pub & Grille", "Snowbird, Alta, Brighton and Solitude, UT", ["snowbird"], "https://porcupinepub.com/",
   "At the mouth of Big Cottonwood Canyon since 1998, a go-to for a burger on the way down from the canyons."),
  ("The Burger Stand at Taos Ale House", "Taos, NM", ["taos-ski-valley"], "https://taos.org/places/the-burger-stand-at-taos-ale-house/",
   "Gourmet burgers inside the Taos Ale House, with craft beer and duck-fat fries."),
 ]),
 ("West Coast and Alaska", [
  ("Mammoth Brewing Company", "Mammoth, CA", ["mammoth"], "https://mammothbrewingco.com/",
   "A brewery tasting room and eatery in town, with house beers and a burger reviewers rave about."),
  ("Bridgetender Tavern & Grill", "Lake Tahoe, CA", ["palisades-tahoe-olympic-valley", "palisades-tahoe-alpine-meadows"], "https://www.tahoebridgetender.com/",
   "On the Truckee River in Tahoe City, known for burgers, Bloody Marys and 15 beers on draught."),
  ("Deschutes Brewery Bend Public House", "Mt. Bachelor, OR", ["mt-bachelor"], "https://deschutesbrewery.com/pages/bend-public-house",
   "The brewery's original 1988 pub in downtown Bend, home of Black Butte Porter, with burgers on the menu."),
  ("Chair 5", "Alyeska, AK", ["alyeska"], "https://www.chairfive.com/",
   "Girdwood's local hangout since 1983, with a big burger selection and dozens of microbrews."),
 ]),
 ("East", [
  ("Doc Ponds", "Stowe, VT", ["stowe"], "https://www.docponds.com/",
   "Stowe's beer-and-burger spot on Mountain Road, with a deep craft beer list and a smash burger."),
  ("Lookout Tavern", "Killington, VT", ["killington"], "https://www.lookoutvt.com/",
   "A Killington Road après institution with a rooftop patio, burgers and wings."),
  ("Moat Mountain Smokehouse & Brewing", "North Conway, NH", ["cranmore"], "https://www.moatmountain.com/",
   "A brewpub brewing its own beer since 2000, with burgers and smokehouse barbecue."),
  ("The Bag & Kettle", "Sugarloaf, ME", ["sugarloaf"], "https://www.thebagandkettle.com/",
   "At the base of Sugarloaf, home of the famous Bag Burger and cold beer."),
  ("Lake Placid Pub & Brewery", "Whiteface, NY", ["whiteface-mountain"], "https://ubuale.com/",
   "Brewing since 1996 and home of Ubu Ale, with a well-loved pub burger."),
 ]),
 ("Canada", [
  ("Dusty's Bar & BBQ", "Whistler, BC", ["whistler"], "https://www.whistlerblackcomb.com/explore-the-resort/the-village/dining/dustys.aspx",
   "At the base of the Creekside Gondola, with burgers, barbecue and one of Whistler's sunniest patios."),
  ("Eddie Burger + Bar", "Banff, AB", ["banff-sunshine-village", "mt-norquay", "lake-louise"], "https://www.eddieburgerbar.ca/",
   "Gourmet burgers of Alberta beef, bison and elk on Banff Avenue, with local craft beer."),
  ("The Village Idiot", "Revelstoke, BC", ["revelstoke"], "https://www.thevillageidiot.ca/",
   "A downtown bar and grill for burgers, pizza and beer, with an après-themed room and patio."),
  ("Le P'tit Caribou", "Mont-Tremblant, QC", ["mont-tremblant-resort-station-mont-tremblant"], "https://ptitcaribou.com/",
   "One of North America's best-known après bars, with Wagyu burgers and a famously lively room."),
 ]),
]

def apres_by_resort():
    out, n = {}, 0
    for _, spots in APRES:
        for spot in spots:
            n += 1
            for rid in spot[2]: out[rid] = (n, spot)
    return out

def apres_body(resort_href):
    """resort_href(id) gives the link to a resort page from the guides folder."""
    html, n = [], 0
    html.append('<p>Twenty-five burger-and-beer spots at or near major ski areas, the kind of places skiers head after the last chair. '
                'We picked them from what local tourism sites, ski magazines and travel guides recommend most, not from a taste test of our own, '
                'and we haven\'t eaten at every one. Hours change with the seasons and some close in spring and fall, so check their website before you go. '
                'Got a favorite we missed? <a href="#suggest">Tell us about it</a>.</p>')
    for region, spots in APRES:
        html.append(f'<h2>{region}</h2>')
        for spot, area, rids, url, about in spots:
            n += 1
            html.append(f'<div class="apres-spot" id="spot-{n}"><h3><span class="apres-n">{n}</span> {spot}</h3>'
                        f'<p class="apres-area">{area}</p><p>{about}</p>'
                        f'<p class="apres-links"><a href="{url}" target="_blank" rel="noopener">Website</a>'
                        f'<a href="{resort_href(rids[0])}">Today\'s wax and forecast</a></p></div>')
    html.append('<div class="apres-suggest" id="suggest"><h2>Tell us your favorite spot</h2>'
                '<p>Know a burger-and-beer spot skiers love near your mountain? Send us its name, the town or ski area, and what makes it great. '
                'We read every suggestion, and yours might make the list.</p>'
                '<p><a class="btn btn-red" href="../contact.html?topic=apres">Suggest a spot</a></p></div>')
    return "\n".join(html)


def apres_menu():
    """For the Burgers and Brews menu: [(region, [(number, short ski-area name), ...]), ...]."""
    out, n = [], 0
    for region, spots in APRES:
        items = []
        for spot in spots:
            n += 1
            area = spot[1]
            short = "Snowbird & Alta" if area.startswith("Snowbird") else area.rsplit(", ", 1)[0]
            items.append((n, short))
        label = {"West Coast and Alaska": "West Coast & AK"}.get(region, region)
        if len(items) > 6:   # long regions split over two columns so the menu stays short
            half = (len(items) + 1) // 2
            out += [(label, items[:half]), ("", items[half:])]
        else:
            out.append((label, items))
    return out
