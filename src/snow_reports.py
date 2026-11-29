"""Direct links to the resort's own snow report page, for bigger mountains. Every other resort page links to
the resort's home page instead (its OpenStreetMap website). Each address below was confirmed on the
resort's own site in November 2026. Resorts move these pages around: re-check every fall, and drop any
that stop working (the resort page then falls back to the home page link)."""

_VR = "the-mountain/mountain-conditions/snow-and-weather-report.aspx"   # Vail Resorts sites
_ASP = "https://www.aspensnowmass.com/four-mountains/{}/snow-and-grooming-report"

SNOW_REPORTS = {
    # Vail Resorts (Epic)
    "vail": f"https://www.vail.com/{_VR}",
    "beaver-creek-resort-arrowhead-mountain": f"https://www.beavercreek.com/{_VR}",
    "breckenridge": f"https://www.breckenridge.com/{_VR}",
    "keystone": f"https://www.keystoneresort.com/{_VR}",
    "heavenly": f"https://www.skiheavenly.com/{_VR}",
    "northstar-at-tahoe": f"https://www.northstarcalifornia.com/{_VR}",
    "whistler": f"https://www.whistlerblackcomb.com/{_VR}",
    "stowe": f"https://www.stowe.com/{_VR}",
    "crested-butte": "https://www.skicb.com/the-mountain/mountain-conditions/weather-report.aspx",
    "parkcity": "https://www.parkcitymountain.com/the-mountain/mountain-conditions/weather-report.aspx",
    # Colorado
    "winter-park": "https://www.winterparkresort.com/the-mountain/mountain-report",
    "copper-mountain": "https://www.coppercolorado.com/the-mountain/conditions-weather/snow-report/",
    "aspen-mountain": _ASP.format("aspen-mountain"),
    "aspen": _ASP.format("snowmass"),
    "aspen-highlands": _ASP.format("aspen-highlands"),
    # West
    "jackson": "https://www.jacksonhole.com/mountain-report",
    "bigsky": "https://www.bigskyresort.com/current-conditions",
    "snowbird": "https://www.snowbird.com/the-mountain/mountain-report/current-conditions-weather/",
    "alta": "https://www.alta.com/weather",
    "mammoth": "https://www.mammothmountain.com/on-the-mountain",
    "taos-ski-valley": "https://www.skitaos.com/weather",
    "sun-valley-bald-mountain": "https://www.sunvalley.com/the-mountain/mountain-report",
    "sun-valley-dollar-mountain": "https://www.sunvalley.com/the-mountain/mountain-report",
    "bogus": "https://bogusbasin.org/your-mountain/conditions-webcams/",
    "mt-bachelor": "https://www.mtbachelor.com/the-mountain/mountain-report/",
    "alyeska": "https://www.alyeskaresort.com/snow-report",
    # East
    "killington": "https://www.killington.com/the-mountain/conditions-weather/current-conditions-weather/",
    "sugarloaf": "https://www.sugarloaf.com/mountain-report",
    "sunday-river": "https://www.sundayriver.com/mountain-report",
    "whiteface-mountain": "https://whiteface.com/mountain/conditions/",
    # Canada
    "revelstoke": "https://www.revelstokemountainresort.com/mountain/conditions/snow-report/",
    "banff-sunshine-village": "https://www.skibanff.com/the-mountain/mountain-report/current-conditions",
    "lake-louise": "https://www.skilouise.com/snow-conditions/",
    "big-white": "https://www.bigwhite.com/daily-snow-report",
    "mont-tremblant-resort-station-mont-tremblant": "https://www.tremblant.ca/mountain-village/mountain-report",
}
