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
RU = {"Europe/Moscow": "Moscow Moscow_Oblast St.-Petersburg Saint_Petersburg Leningradskaya_Oblast' Leningrad_Oblast Krasnodar_Krai Rostov Rostov_Oblast Tatarstan Tatarstan_Republic Nizhny_Novgorod_Oblast Nizhny_Novgorod Voronezh_Oblast Tula_Oblast Kaluga_Oblast Ryazan_Oblast Tver_Oblast Yaroslavl_Oblast Belgorod_Oblast Kursk_Oblast Penza_Oblast Stavropol_Krai Stavropol_Kray Krasnodarskiy_Kray Vladimir_Oblast Bryansk_Oblast Lipetsk_Oblast Smolensk_Oblast Smolenskaya_Oblast' Kirov_Oblast Vologda_Oblast Arkhangelsk_Oblast Murmansk Karelia Republic_of_Karelia Chuvashia Chuvash_Republic Mordoviya_Republic Mariy-El_Republic Ivanovo_Oblast Kostroma_Oblast Oryol_oblast Orel_Oblast Tambov_Oblast Pskov_Oblast Novgorod_Oblast Dagestan Chechnya",
      "Europe/Samara": "Samara_Oblast Udmurtiya_Republic Udmurtia", "Europe/Saratov": "Saratov_Oblast", "Europe/Volgograd": "Volgograd_Oblast", "Europe/Kaliningrad": "Kaliningrad_Oblast Kaliningrad",
      "Asia/Yekaterinburg": "Sverdlovsk_Oblast Sverdlovsk Chelyabinsk Chelyabinsk_Oblast Perm_Krai Bashkortostan Bashkortostan_Republic Tyumen'_Oblast Tyumen_Oblast Orenburg_Oblast Khanty-Mansia Khanty-Mansiyskiy_Avtonomnyy_Okrug-Yugra Kurgan_Oblast Yamalo-Nenets",
      "Asia/Omsk": "Omsk_Oblast", "Asia/Novosibirsk": "Novosibirsk_Oblast", "Asia/Krasnoyarsk": "Krasnoyarsk_Krai Kemerovo_Oblast Khakasiya_Republic", "Asia/Irkutsk": "Irkutsk_Oblast Buryatiya_Republic", "Asia/Vladivostok": "Primorye Primorskiy_(Maritime)_Kray Khabarovsk Khabarovsk_Krai",
      "Asia/Tomsk": "Tomsk_Oblast", "Asia/Barnaul": "Altai_Krai Altay_Kray", "Asia/Yakutsk": "Sakha Sakha_Republic"}
BR = {"America/Sao_Paulo": "São_Paulo Sao_Paulo Rio_de_Janeiro Minas_Gerais Paraná Parana Santa_Catarina Rio_Grande_do_Sul Goiás Goias Federal_District Espírito_Santo Espirito_Santo", "America/Bahia": "Bahia", "America/Recife": "Pernambuco Paraíba Paraiba Rio_Grande_do_Norte Alagoas Sergipe",
      "America/Fortaleza": "Ceará Ceara Maranhão Maranhao Piauí Piaui", "America/Belem": "Pará Para", "America/Manaus": "Amazonas"}
ID = {"Asia/Jakarta": "Jakarta West_Java East_Java Central_Java Banten Yogyakarta North_Sumatra Riau South_Sumatra West_Sumatra Lampung Aceh Riau_Islands Jambi Bengkulu West_Kalimantan Central_Kalimantan", "Asia/Makassar": "Bali South_Sulawesi East_Kalimantan South_Kalimantan West_Nusa_Tenggara North_Sulawesi"}
MX = {"America/Mexico_City": "Mexico_City Jalisco Nuevo_León Nuevo_Leon México Mexico State_of_Mexico Puebla Querétaro Queretaro Guanajuato Veracruz Yucatán Yucatan Michoacán San_Luis_Potosí Coahuila Hidalgo Morelos Tamaulipas Aguascalientes", "America/Tijuana": "Baja_California", "America/Hermosillo": "Sonora"}
STATES = {"United States": US, "Canada": CA, "Australia": AU, "Russia": RU, "Brazil": BR, "Indonesia": ID, "Mexico": MX}
ONE = """United Kingdom=Europe/London;Ireland=Europe/Dublin;India=Asia/Kolkata;Pakistan=Asia/Karachi;Bangladesh=Asia/Dhaka;Sri Lanka=Asia/Colombo;Nepal=Asia/Kathmandu;Philippines=Asia/Manila;Singapore=Asia/Singapore
Malaysia=Asia/Kuala_Lumpur;Hong Kong=Asia/Hong_Kong;China=Asia/Shanghai;Taiwan=Asia/Taipei;Japan=Asia/Tokyo;South Korea=Asia/Seoul;Vietnam=Asia/Ho_Chi_Minh;Thailand=Asia/Bangkok;Germany=Europe/Berlin;France=Europe/Paris
Italy=Europe/Rome;Spain=Europe/Madrid;Portugal=Europe/Lisbon;Netherlands=Europe/Amsterdam;The Netherlands=Europe/Amsterdam;Belgium=Europe/Brussels;Switzerland=Europe/Zurich;Austria=Europe/Vienna;Poland=Europe/Warsaw
Czechia=Europe/Prague;Slovakia=Europe/Bratislava;Hungary=Europe/Budapest;Romania=Europe/Bucharest;Bulgaria=Europe/Sofia;Greece=Europe/Athens;Turkey=Europe/Istanbul;Türkiye=Europe/Istanbul;Israel=Asia/Jerusalem;Egypt=Africa/Cairo
Morocco=Africa/Casablanca;Algeria=Africa/Algiers;Tunisia=Africa/Tunis;Nigeria=Africa/Lagos;Ghana=Africa/Accra;Kenya=Africa/Nairobi;South Africa=Africa/Johannesburg;Ethiopia=Africa/Addis_Ababa;United Arab Emirates=Asia/Dubai
Saudi Arabia=Asia/Riyadh;Qatar=Asia/Qatar;Kuwait=Asia/Kuwait;Jordan=Asia/Amman;Lebanon=Asia/Beirut;Iran=Asia/Tehran;Iraq=Asia/Baghdad;Finland=Europe/Helsinki;Sweden=Europe/Stockholm;Norway=Europe/Oslo;Denmark=Europe/Copenhagen
Estonia=Europe/Tallinn;Latvia=Europe/Riga;Lithuania=Europe/Vilnius;Ukraine=Europe/Kyiv;Belarus=Europe/Minsk;Serbia=Europe/Belgrade;Croatia=Europe/Zagreb;Slovenia=Europe/Ljubljana;New Zealand=Pacific/Auckland
Argentina=America/Argentina/Buenos_Aires;Colombia=America/Bogota;Peru=America/Lima;Chile=America/Santiago;Venezuela=America/Caracas;Kazakhstan=Asia/Almaty;Uzbekistan=Asia/Tashkent;Georgia=Asia/Tbilisi;Armenia=Asia/Yerevan;Azerbaijan=Asia/Baku;Moldova=Europe/Chisinau;Cyprus=Asia/Nicosia
Luxembourg=Europe/Luxembourg;Iceland=Atlantic/Reykjavik;North Macedonia=Europe/Skopje;Bosnia and Herzegovina=Europe/Sarajevo;Albania=Europe/Tirane;Montenegro=Europe/Podgorica;Macao=Asia/Macau;Cambodia=Asia/Phnom_Penh;Myanmar=Asia/Yangon;Laos=Asia/Vientiane
Oman=Asia/Muscat;Bahrain=Asia/Bahrain;Yemen=Asia/Aden;Syria=Asia/Damascus;Palestine=Asia/Hebron;Libya=Africa/Tripoli;Sudan=Africa/Khartoum;Uganda=Africa/Kampala;Tanzania=Africa/Dar_es_Salaam;Rwanda=Africa/Kigali;Zambia=Africa/Lusaka;Zimbabwe=Africa/Harare
Botswana=Africa/Gaborone;Namibia=Africa/Windhoek;Cameroon=Africa/Douala;Senegal=Africa/Dakar;Ivory Coast=Africa/Abidjan;Jamaica=America/Jamaica;Trinidad and Tobago=America/Port_of_Spain;Dominican Republic=America/Santo_Domingo;Puerto Rico=America/Puerto_Rico
Costa Rica=America/Costa_Rica;Panama=America/Panama;Guatemala=America/Guatemala;Ecuador=America/Guayaquil;Bolivia=America/La_Paz;Uruguay=America/Montevideo;Paraguay=America/Asuncion;Mauritius=Indian/Mauritius;Seychelles=Indian/Mahe;Maldives=Indian/Maldives"""
BY = {(c, s.replace("_", " ")): ZoneInfo(z) for c, m in STATES.items() for z, l in m.items() for s in l.split()}
COUNTRY = {k: ZoneInfo(v) for k, v in (x.split("=") for x in ONE.replace("\n", ";").split(";"))}


def zone_of(country, state):
    return country, BY.get((country, state)) if country in STATES else COUNTRY.get(country)
