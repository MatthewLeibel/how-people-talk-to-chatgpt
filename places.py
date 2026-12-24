"""The clock on the wall for a country, and for a state where one country has several clocks. Unknown: no hour is counted."""
from zoneinfo import ZoneInfo

E, C, M, P = "America/New_York", "America/Chicago", "America/Denver", "America/Los_Angeles"
US = {E: "Connecticut Delaware District_of_Columbia Florida Georgia Indiana Kentucky Maine Maryland Massachusetts Michigan New_Hampshire New_Jersey New_York North_Carolina Ohio Pennsylvania Rhode_Island South_Carolina Vermont Virginia West_Virginia",
      C: "Alabama Arkansas Illinois Iowa Kansas Louisiana Minnesota Mississippi Missouri Nebraska North_Dakota Oklahoma South_Dakota Tennessee Texas Wisconsin",
      M: "Colorado Idaho Montana New_Mexico Utah Wyoming", P: "California Nevada Oregon Washington", "America/Phoenix": "Arizona", "America/Anchorage": "Alaska", "Pacific/Honolulu": "Hawaii"}
CA = {"America/Toronto": "Ontario Quebec Québec", "America/Vancouver": "British_Columbia", "America/Edmonton": "Alberta", "America/Winnipeg": "Manitoba", "America/Regina": "Saskatchewan",
      "America/Halifax": "Nova_Scotia New_Brunswick Prince_Edward_Island", "America/St_Johns": "Newfoundland_and_Labrador"}
AU = {"Australia/Sydney": "New_South_Wales Australian_Capital_Territory", "Australia/Melbourne": "Victoria", "Australia/Brisbane": "Queensland", "Australia/Adelaide": "South_Australia",
      "Australia/Perth": "Western_Australia", "Australia/Hobart": "Tasmania", "Australia/Darwin": "Northern_Territory"}
STATES = {"United States": US, "Canada": CA, "Australia": AU}
ONE = """United Kingdom=Europe/London;Ireland=Europe/Dublin;India=Asia/Kolkata;Pakistan=Asia/Karachi;Bangladesh=Asia/Dhaka;Sri Lanka=Asia/Colombo;Nepal=Asia/Kathmandu;Philippines=Asia/Manila;Singapore=Asia/Singapore
Malaysia=Asia/Kuala_Lumpur;Hong Kong=Asia/Hong_Kong;China=Asia/Shanghai;Taiwan=Asia/Taipei;Japan=Asia/Tokyo;South Korea=Asia/Seoul;Vietnam=Asia/Ho_Chi_Minh;Thailand=Asia/Bangkok;Germany=Europe/Berlin;France=Europe/Paris
Italy=Europe/Rome;Spain=Europe/Madrid;Portugal=Europe/Lisbon;Netherlands=Europe/Amsterdam;The Netherlands=Europe/Amsterdam;Belgium=Europe/Brussels;Switzerland=Europe/Zurich;Austria=Europe/Vienna;Poland=Europe/Warsaw
Czechia=Europe/Prague;Slovakia=Europe/Bratislava;Hungary=Europe/Budapest;Romania=Europe/Bucharest;Bulgaria=Europe/Sofia;Greece=Europe/Athens;Turkey=Europe/Istanbul;Türkiye=Europe/Istanbul;Israel=Asia/Jerusalem;Egypt=Africa/Cairo
Morocco=Africa/Casablanca;Algeria=Africa/Algiers;Tunisia=Africa/Tunis;Nigeria=Africa/Lagos;Ghana=Africa/Accra;Kenya=Africa/Nairobi;South Africa=Africa/Johannesburg;Ethiopia=Africa/Addis_Ababa;United Arab Emirates=Asia/Dubai
Saudi Arabia=Asia/Riyadh;Qatar=Asia/Qatar;Kuwait=Asia/Kuwait;Jordan=Asia/Amman;Lebanon=Asia/Beirut;Iran=Asia/Tehran;Iraq=Asia/Baghdad;Finland=Europe/Helsinki;Sweden=Europe/Stockholm;Norway=Europe/Oslo;Denmark=Europe/Copenhagen
Estonia=Europe/Tallinn;Latvia=Europe/Riga;Lithuania=Europe/Vilnius;Ukraine=Europe/Kyiv;Belarus=Europe/Minsk;Serbia=Europe/Belgrade;Croatia=Europe/Zagreb;Slovenia=Europe/Ljubljana;New Zealand=Pacific/Auckland
Argentina=America/Argentina/Buenos_Aires;Colombia=America/Bogota;Peru=America/Lima;Chile=America/Santiago;Venezuela=America/Caracas"""
BY = {(c, s.replace("_", " ")): ZoneInfo(z) for c, m in STATES.items() for z, l in m.items() for s in l.split()}
COUNTRY = {k: ZoneInfo(v) for k, v in (x.split("=") for x in ONE.replace("\n", ";").split(";"))}


def zone_of(country, state):
    return country, BY.get((country, state)) if country in STATES else COUNTRY.get(country)
