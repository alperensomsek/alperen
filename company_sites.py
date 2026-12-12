"""Şirketlerin kendi kariyer sayfaları (Polonya / Varşova filtreli).

Bu sayfalar ilan sitesi değil: her biri farklı bir altyapı kullanır (Workday, Oracle HCM, Phenom,
SuccessFactors, Taleo, Eightfold, SmartRecruiters, Greenhouse, Lever, Ashby, kendi sitesi...).
scraper.py bunlar için ayrı seçici yazmak yerine "genel ilan linki" algılayıcısı kullanır
(GENERIC_JOB_URL_RE) ve her ilanın Polonya'da / uzaktan olduğunu kontrol eder (konum kapısı),
çünkü bazı sitelerin URL'deki konum filtresi çalışmıyor ve dünya genelindeki ilanları gösteriyor.

Yeni şirket eklemek için listeye (ad, url) satırı eklemen yeterli. Ad, ilan sayfasında şirket adı
okunamazsa mektupta ve Telegram'da kullanılır.
"""

COMPANY_CAREER_SITES = [
    # --- Teknoloji / platformlar ---
    ("Google", "https://www.google.com/about/careers/applications/jobs/results?target_level=MID&target_level=EARLY&target_level=INTERN_AND_APPRENTICE&employment_type=FULL_TIME&sort_by=date&location=Warsaw%2C%20Poland&location=Poland"),
    ("Microsoft", "https://apply.careers.microsoft.com/careers?start=0&location=Poland%2C+Mazowieckie%2C+Warsaw&pid=1970393557070230&sort_by=distance&filter_distance=40&filter_include_remote=1&filter_include_relocation=0"),
    ("Amazon", "https://www.amazon.jobs/en/search?offset=0&result_limit=10&sort=relevant&country%5B%5D=POL&city%5B%5D=Warsaw&schedule_type_id%5B%5D=Full-Time"),
    ("Allegro", "https://jobs.allegro.eu/offer/"),  # kariera.allegro.pl ana sayfaya yönleniyor (17.11.2026)
    ("OLX Group", "https://careers.olxgroup.com/jobs/?locations=pl"),
    ("Vinted", "https://careers.vinted.com/jobs?location=Poland"),
    ("Zalando", "https://jobs.zalando.com/en/jobs?location=Poland&location=Remote+Work"),
    ("Bolt", "https://bolt.eu/en/careers/positions/?location%5B0%5D=Poland-Jawczyce&location%5B1%5D=Poland-Warsaw&location%5B2%5D=Poland"),
    ("Uber", "https://jobs.uber.com/en/jobs/?location=Warsaw&radius=50&lat=52.23&lng=21.01"),
    ("Wolt", "https://careers.wolt.com/en/jobs?location=Poland"),
    ("Glovo", "https://careers.glovoapp.com/jobs-at-glovo/?countries%5B%5D=Poland&cities%5B%5D=Krakow&cities%5B%5D=Pozna%C5%84&cities%5B%5D=Warsaw"),
    ("Booksy", "https://careers.booksy.com/jobs?location_country=Poland"),
    ("Docplanner", "https://www.docplanner.com/career?loc=pl#jobs-offers"),
    ("Brainly", "https://careers.brainly.com/"),
    ("CD PROJEKT RED", "https://www.cdprojektred.com/en/jobs?location=warsaw"),
    ("Techland", "https://techland.net/careers?location=Warsaw"),
    ("11 bit studios", "https://11bitstudios.com/jobs/"),
    ("Huuuge Games", "https://huuugegames.com/careers/?location=Warsaw"),
    ("Ten Square Games", "https://tensquaregames.com/career/"),
    ("EPAM", "https://www.epam.com/careers/job-listings?country=Poland&city=Warsaw"),
    ("Luxoft", "https://career.luxoft.com/jobs?country=Poland"),
    ("GlobalLogic", "https://www.globallogic.com/pl/career-search-page/?locations=poland"),
    ("Capgemini", "https://www.capgemini.com/careers/join-capgemini/job-search/?country_code=pl-pl"),
    ("Accenture", "https://www.accenture.com/pl-en/careers/jobsearch?jk=&sb=1&vw=0&is_rj=0&pg=1&ct=Warsaw"),
    ("IBM", "https://www.ibm.com/careers/search?field_keyword_18[0]=Entry%20Level&field_keyword_05[0]=Poland"),
    ("Oracle", "https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobsearch/requisitions?location=Warsaw%2C+Poland&locationId=300000000149325"),
    ("SAP", "https://jobs.sap.com/search/?createNewAlert=false&q=&locationsearch=Warsaw"),
    ("Cisco", "https://careers.cisco.com/global/en/search-results?location=Poland"),
    ("Intel", "https://intel.wd1.myworkdayjobs.com/External?locations=1e4a4eb3adf10124b3604375bf811ace"),
    ("Nokia", "https://jobs.nokia.com/en/sites/CX_1/jobs?location=Poland&locationId=300000000471967&locationLevel=country&mode=location"),
    ("Ericsson", "https://jobs.ericsson.com/careers?page=1&jobPipeline=careersite&start=0&location=poland&pid=563121777439674&sort_by=distance&filter_include_remote=1&filter_include_relocation=0"),
    ("Samsung", "https://sec.wd3.myworkdayjobs.com/Samsung_Careers?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("Dynatrace", "https://www.dynatrace.com/careers/jobs/"),
    ("Snowflake", "https://careers.snowflake.com/us/en/search-results?rk=l-warsaw-poland"),
    ("Box", "https://careers.box.com/jobs?location=Warsaw%2C%20Poland"),
    # --- Bankacılık / finans ---
    ("Citi", "https://jobs.citi.com/search-jobs/Warsaw%2C%20Masovian/287/4/798544-769250-756135/52x22977/21x01178/50/2"),
    ("Goldman Sachs", "https://higher.gs.com/results?LOCATION=Warsaw&page=1&sort=RELEVANCE"),
    ("JPMorgan Chase", "https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/requisitions?location=Warsaw%2C+Poland"),
    ("Morgan Stanley", "https://morganstanley.eightfold.ai/careers"),
    ("UBS", "https://jobs.ubs.com/TGnewUI/Search/home/HomeWithPreLoad?partnerid=25008&siteid=5012&PageType=searchResults&SearchType=linkquery&LinkID=15685#keyWordSearch=&locationSearch=Warsaw"),
    ("State Street", "https://statestreet.wd1.myworkdayjobs.com/Global?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("", "https://eofe.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/requisitions?location=Poland&locationId=300000000471967"),
    ("Standard Chartered", "https://jobs.standardchartered.com/search/?createNewAlert=false&q=&locationsearch=Warsaw"),
    ("HSBC", "https://portal.careers.hsbc.com/careers?location=Poland"),
    ("BNP Paribas", "https://group.bnpparibas/en/careers/all-job-offers/poland"),
    ("ING Hubs Poland", "https://careers.ing.com/en/Working-in-ING-Hubs-Poland"),
    ("Santander", "https://santander.wd3.myworkdayjobs.com/SantanderCareers?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("mBank", "https://www.mbank.pl/kariera/oferty-pracy/?miasto=Warszawa"),
    ("Danske Bank", "https://danskebank.com/careers"),
    ("Nordea", "https://www.nordea.com/en/careers/vacant-positions?country=Poland&city=Warsaw"),
    ("DNB", "https://www.dnb.no/en/about-us/careers"),
    ("NatWest Group", "https://jobs.natwestgroup.com/search/jobs/in/poland"),
    ("Euroclear", "https://www.euroclear.com/careers/en.html"),
    ("Revolut", "https://www.revolut.com/careers/?city=Warsaw&city=Poland+-+Remote"),
    ("PayPal", "https://paypal.eightfold.ai/careers"),
    ("Stripe", "https://stripe.com/jobs/search?office_locations=Europe--Warsaw&remote_locations=Europe--Poland"),
    ("Adyen", "https://careers.adyen.com/vacancies?location=Warsaw"),
    ("Visa", "https://visa.wd5.myworkdayjobs.com/Visa?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("Mastercard", "https://careers.mastercard.com/us/en/search-results?rk=l-warsaw-poland"),
    ("PayU", "https://corporate.payu.com/careers/?location=Poland"),
    ("Klarna", "https://jobs.deel.com/klarna?locationIds=a31765f7-f872-404d-8abe-cc6075c47a1a&employmentTypeIds=62e0c8ef-78c9-4cc8-ae0a-2930c60b6271"),
    ("Wise", "https://wise.jobs/jobs"),
    ("Euronet", "https://apply.workable.com/euronet-payments-infrastructure/"),
    ("Ria Money Transfer", "https://careers.riamoneytransfer.com/"),
    ("Western Union", "https://careers.westernunion.com/"),
    ("XTB", "https://www.xtb.com/careers"),
    ("ZEN", "https://justjoin.it/job-offers/all-locations?keyword=zen.com"),
    ("Ramp", "https://rampnetwork.com/join-us"),
    ("Fiserv", "https://careers.fiserv.com/us/en/search-results?keywords=Poland"),
    ("Worldline", "https://jobs.worldline.com/search/?createNewAlert=false&q=&locationsearch=Warsaw"),
    # --- Danışmanlık / denetim ---
    ("Deloitte", "https://www.deloitte.com/pl/pl/careers.html"),
    ("PwC", "https://kariera.pwc.pl/pl/pl/home"),
    ("EY", "https://careers.ey.com/ey/search/?createNewAlert=false&q=&locationsearch=Warsaw"),
    ("KPMG", "https://kpmg.com/pl/en/careers.html"),
    ("McKinsey", "https://www.mckinsey.com/careers/search-jobs?cities=Warsaw"),
    ("BCG", "https://careers.bcg.com/global/en/search-results?keywords=Warsaw"),
    ("Bain", "https://www.bain.com/careers/find-a-role/?offices=Warsaw"),
    ("Kearney", "https://www.kearney.com/careers/search-jobs?location=Warsaw"),
    ("Marsh McLennan", "https://careers.marshmclennan.com/global/en/search-results?rk=l-warsaw-poland"),
    ("Mercer", "https://careers.marshmclennan.com/global/en/search-results?q=Mercer&rk=l-warsaw-poland"),
    ("Roland Berger", "https://www.rolandberger.com/en/Join/All-Jobs/?country=Poland"),
    ("Grant Thornton", "https://grantthornton.pl/kariera/oferty-pracy/?miasto=Warszawa"),
    ("BDO", "https://www.bdo.pl/pl-pl/kariera/oferty-pracy?city=Warszawa"),
    ("Forvis Mazars", "https://careers-pl.forvismazars.com/?lang=en"),
    ("RSM Poland", "https://www.rsmpoland.pl/pl/kariera"),
    ("Aon", "https://jobs.aon.com/jobs?location=Warsaw%2C%20Poland"),
    ("", "https://eedu.fa.em3.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1003/requisitions?location=Warsaw%2C+Poland"),
    ("S&P Global", "https://careers.spglobal.com/jobs?location=Poland"),
    ("Moody's", "https://careers.moodys.com/en"),
    # --- IT hizmetleri / BPO ---
    ("Infosys", "https://career.infosys.com/joblist?country=Poland"),
    ("TCS", "https://www.tcs.com/careers/poland"),
    ("Wipro", "https://careers.wipro.com/search/?q=&locationsearch=Poland"),
    ("Cognizant", "https://careers.cognizant.com/global-en/jobs/?keyword=Poland"),
    ("HCLTech", "https://www.hcltech.com/careers/Careers-in-poland#job-openings"),
    ("Genpact", "https://genpact.taleo.net/careersection/sgy_external_career_section/jobsearch.ftl?lang=en&location=118410100357"),
    ("DXC Technology", "https://dxctechnology.wd1.myworkdayjobs.com/DXCJobs?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("Atos", "https://jobs.atos.net/search/?createNewAlert=false&q=&locationsearch=Poland"),
    ("Fujitsu", "https://global.fujitsu/pl-PL/careers"),
    ("Kyndryl", "https://kyndryl.wd5.myworkdayjobs.com/KyndrylProfessionalCareers"),
    ("Computacenter", "https://jobs.computacenter.com/search/?createNewAlert=false&q=&locationsearch=Poland"),
    ("Teleperformance", "https://www.tp.com/pl-pl/lokalizacje/poland/"),
    ("Foundever", "https://jobs.foundever.com/search/?createNewAlert=false&q=&locationsearch=Warsaw"),
    ("Concentrix", "https://jobs.concentrix.com/"),
    ("TELUS Digital", "https://www.telusdigital.com/careers"),
    ("Transcom", "https://careers.transcom.com/"),
    ("Iron Mountain", "https://ironmountain.jobs/jobs/?location=Warsaw%2C+Poland"),
    # --- Test / denetim / gayrimenkul ---
    ("SGS", "https://jobs.smartrecruiters.com/SGS?location=Warsaw"),
    ("Bureau Veritas", "https://jobs.bureauveritas.com/gb/en/search-results?location=Poland"),
    ("Intertek", "https://www.intertek.com/careers/"),
    ("TÜV Rheinland", "https://tuv.com/pl-pl/kariera"),
    ("DNV", "https://jobs.dnv.com/locations/poland"),
    ("Equinix", "https://equinix.wd1.myworkdayjobs.com/External?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("JLL", "https://jll.wd1.myworkdayjobs.com/jllcareers?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("CBRE", "https://careers.cbre.com/en_US/careers/SearchJobs/Warsaw"),
    # --- Tüketim ürünleri / perakende ---
    ("Procter & Gamble", "https://www.pgcareers.com/global/en/search-results?rk=l-warsaw-poland"),
    ("Unilever", "https://careers.unilever.com/search-jobs/Warsaw/34155/4/798544-769250-756135/52x22977/21x01178/50/2"),
    ("Nestlé", "https://jobdetails.nestle.com/search/?createNewAlert=false&q=&locationsearch=Poland"),
    ("Mars", "https://careers.mars.com/global/en/search-results?rk=l-warsaw-poland"),
    ("Mondelez", "https://wd3.myworkdaysite.com/recruiting/mdlz/External?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("PepsiCo", "https://www.pepsicojobs.com/main/jobs?location=Warsaw%2C%20Poland"),
    ("Coca-Cola HBC", "https://careers.coca-colahellenic.com/en_US/careers"),
    ("Danone", "https://careers.danone.com/en-global/jobs.html?countries=Poland&cities=Warsaw"),
    ("L'Oréal", "https://careers.loreal.com/en"),
    ("Henkel", "https://www.henkel.com/careers/find-your-job-apply"),
    ("Reckitt", "https://careers.reckitt.com/search/?createNewAlert=false&q=&locationsearch=Poland"),
    ("Colgate-Palmolive", "https://jobs.colgate.com/search/?createNewAlert=false&q=&locationsearch=Warsaw"),
    ("Kimberly-Clark", "https://kimberlyclark.wd1.myworkdayjobs.com/GLOBAL?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("Ferrero", "https://www.ferrerocareers.com/int/en/jobs?country=Poland"),
    ("Carlsberg", "https://careers.carlsberg.com/search/?q=&locationsearch=Poland"),
    ("Heineken", "https://careers.theheinekencompany.com/Grupa-Zywiec"),
    ("Asahi", "https://www.asahiinternational.com/careers"),
    ("BAT", "https://careers.bat.com/search-jobs/Warsaw/27325/4/798544-769250-756135/52x22977/21x01178/50/2"),
    ("Philip Morris International", "https://www.pmi.com/careers/explore-our-job-opportunities?country=Poland&city=Warsaw"),
    ("JTI", "https://www.jti.com/en/careers/job-opportunities"),
    ("Imperial Brands", "https://www.imperialbrandsplc.com/careers"),
    ("IKEA", "https://jobs.ikea.com/en/search-jobs/Poland/22908/2/798544/52/20/50/2"),
    ("Lidl", "https://kariera.lidl.pl/oferty-pracy"),
    ("Biedronka", "https://pracawbiedronce.pl/"),
    ("Carrefour", "https://www.pracuj.pl/praca/carrefour;kw/warszawa;wp?rd=30&wpl=true"),
    # --- İlaç / sağlık ---
    ("Roche", "https://careers.roche.com/global/en/search-results?rk=l-warsaw-poland"),
    ("AstraZeneca", "https://careers.astrazeneca.com/search-jobs/Warsaw/7684/4/798544-769250-756135/52x22977/21x01178/50/2"),
    ("GSK", "https://gsk.wd5.myworkdayjobs.com/GSKCareers?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("Pfizer", "https://pfizer.wd1.myworkdayjobs.com/PfizerCareers?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("Novartis", "https://www.novartis.com/careers/career-search?search_api_fulltext=&country%5B0%5D=LOC_PL"),
    ("Sanofi", "https://jobs.sanofi.com/en/search-jobs/Warsaw/2649/4/798544-769250-756135/52x22977/21x01178/50/2"),
    ("Johnson & Johnson", "https://www.careers.jnj.com/en/jobs/?search=&country=Poland&city=Warsaw"),
    ("Bayer", "https://jobs.bayer.com/"),
    ("Boehringer Ingelheim", "https://jobs.boehringer-ingelheim.com/search/?createNewAlert=false&q=&locationsearch=Warsaw"),
    ("Eli Lilly", "https://careers.lilly.com/us/en/search-results?rk=l-warsaw-poland"),
    ("Takeda", "https://jobs.takeda.com/search-jobs/Poland/1113/2/798544/52/20/50/2"),
    ("Novo Nordisk", "https://www.novonordisk.com/content/nncorp/global/en/careers/find-a-job/career-search-results.html?searchText=&countries=Poland"),
    ("IQVIA", "https://jobs.iqvia.com/en/jobs"),
    ("Parexel", "https://jobs.parexel.com/en/search-jobs/Poland/877/2/798544/52/20/50/2"),
    ("ICON", "https://careers.iconplc.com/search-jobs/Poland"),
    ("Thermo Fisher", "https://jobs.thermofisher.com/global/en/search-results?rk=l-warsaw-poland"),
    ("Philips", "https://philips.wd3.myworkdayjobs.com/jobs-and-careers?locationHierarchy1=6e1b2a934716103c2adda944a4cf00ca"),
    ("Siemens Healthineers", "https://careers.siemens-healthineers.com/global/en/search-results?location=Poland"),
    ("GE HealthCare", "https://careers.gehealthcare.com/global/en/search-results?keywords=Poland"),
    ("Stryker", "https://careers.stryker.com/jobs?location=Poland"),
    # --- Sanayi / enerji ---
    ("ABB", "https://careers.abb/global/en/search-results?rk=l-warsaw-poland"),
    ("Siemens", "https://jobs.siemens.com/en_US/externaljobs?location=Poland"),
    ("Schneider Electric", "https://careers.se.com/jobs?location=Poland"),
    ("Bosch", "https://www.bosch.pl/kariera/"),
    ("Honeywell", "https://careers.honeywell.com/"),
    ("3M", "https://3m.wd1.myworkdayjobs.com/Search?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("Eaton", "https://eaton.eightfold.ai/careers?location=Poland&filter_include_remote=1"),
    ("", "https://hdjq.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/requisitions?location=Warsaw%2C+Poland"),
    ("Rockwell Automation", "https://rockwellautomation.wd1.myworkdayjobs.com/External_Rockwell_Automation?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("Alstom", "https://jobsearch.alstom.com/search/?createNewAlert=false&q=&locationsearch=Warsaw"),
    ("Hitachi Energy", "https://www.hitachienergy.com/careers/open-jobs?location=Poland"),
    ("GE Vernova", "https://careers.gevernova.com/jobs"),
    ("Shell", "https://shell.wd3.myworkdayjobs.com/ShellCareers?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("bp", "https://www.bp.com/en/global/corporate/careers/search-and-apply.html?country=Poland"),
    ("TotalEnergies", "https://jobs.totalenergies.com/en_US/careers/SearchJobs/"),
    ("ORLEN", "https://www.orlen.pl/pl/kariera/oferty-pracy?miasto=Warszawa"),
    ("Equinor", "https://www.equinor.com/careers"),
    ("Ørsted", "https://orsted.com/en/careers/vacancies-list?country=Poland"),
    # --- Otomotiv ---
    ("Volkswagen Group Polska", "https://www.vw-group.pl/kariera"),
    ("Volvo Group", "https://jobs.volvogroup.com/search/?createNewAlert=false&q=&locationsearch=Poland"),
    ("ZF", "https://jobs.zf.com/search/?createNewAlert=false&q=&locationsearch=Poland"),
    ("Valeo", "https://valeo.wd3.myworkdayjobs.com/valeo_jobs?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("Continental", "https://jobs.continental.com/en/"),
    ("Michelin", "https://praca.michelin.pl/"),
    # --- Lojistik / havacılık ---
    ("DHL", "https://careers.dhl.com/eu/en/search-results?rk=l-warsaw-poland"),
    ("DSV", "https://jobs.dsv.com/search/?createNewAlert=false&q=&locationsearch=Warsaw"),
    ("DB Schenker", "https://www.dsv.com/pl-pl/kariera"),
    ("Kuehne+Nagel", "https://jobs.kuehne-nagel.com/global/en/search-results?keywords=Warsaw"),
    ("Maersk", "https://www.maersk.com/careers/vacancies"),
    ("FedEx", "https://careers.fedex.com/jobs?location=Warsaw%2C%20Poland"),
    ("UPS", "https://www.jobs-ups.com/global/en/search-results?keywords=Poland"),
    ("DPD Polska", "https://kariera.dpd.com.pl/"),
    ("InPost", "https://careers.smartrecruiters.com/InPost"),  # bütün ilanlar Polonya (12.12.2026)
    ("Brambles (CHEP)", "https://brambles.wd5.myworkdayjobs.com/Brambles_Careers?Country=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("Raben Group", "https://polska.raben-group.com/kariera"),
    ("XPO", "https://jobs.xpo.com/search/?createNewAlert=false&q=&locationsearch=Poland"),
    ("CEVA Logistics", "https://careers.cevalogistics.com/search/?createNewAlert=false&q=&locationsearch=Warsaw"),
    ("Airbus", "https://ag.wd3.myworkdayjobs.com/Airbus?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),
    ("Boeing", "https://jobs.boeing.com/search-jobs/Poland/185/2/798544/52/20/50/2"),
]


# ---------------------------------------------------------------------------
# 12.12.2026 eklenenler: Polonya'da ofisi/merkezi olan şirketler. Her link gerçek Chrome'la açılıp ya da
# ilan sisteminin API'siyle (Workday, SmartRecruiters, Greenhouse, Ashby) doğrulandı.
# ---------------------------------------------------------------------------
COMPANY_CAREER_SITES += [
    # --- Polonya filtreli ya da Polonya ilanı listeleyen sayfalar ---
    ("10Clouds", "https://10clouds.com/careers/"),  # pol 5 link 7
    ("A&O Shearman", "https://careers.aoshearman.com/search-jobs/Poland"),  # pol 4 link 52
    ("AECOM", "https://aecom.jobs/poland/jobs/"),  # pol 10 link 43
    ("AMD", "https://careers.amd.com/careers-home/jobs?location=Poland"),  # pol 3 link 32
    ("Abbott", "https://abbott.wd5.myworkdayjobs.com/abbottcareers?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 8 PL ilanı
    ("Adecco", "https://www.adecco.pl/oferty-pracy"),  # pol 6 link 7
    ("Air Liquide", "https://airliquidehr.wd3.myworkdayjobs.com/AirLiquideExternalCareer"),  # pol 2 link 23
    ("Akamai", "https://jobs.akamai.com/en/jobs?location=Poland"),  # pol 24 link 39
    ("Alior Bank", "https://www.aliorbank.pl/kariera.html"),  # pol 10 link 20
    ("Allianz", "https://careers.allianz.com/global/en/search-results?keywords=Poland"),  # pol 22 link 83
    ("Amgen", "https://careers.amgen.com/en/search-jobs/Poland"),  # pol 2 link 56
    ("Antal", "https://antal.pl/oferty-pracy"),  # pol 6 link 23
    ("Aptiv", "https://aptiv.wd5.myworkdayjobs.com/APTIV_CAREERS?Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 48 PL ilanı
    ("Asseco Poland", "https://pl.asseco.com/kariera/"),  # pol 9 link 6
    ("Autodesk", "https://autodesk.wd1.myworkdayjobs.com/Ext?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 1 PL ilanı
    ("B. Braun", "https://www.bbraun.pl/pl/kariera.html"),  # pol 2 link 10
    ("Bank Millennium", "https://www.bankmillennium.pl/o-banku/kariera/oferty-pracy"),  # pol 55 link 28
    ("Bank Pekao", "https://www.pekao.com.pl/kariera/oferty-pracy.html"),  # pol 7 link 28
    ("Baxter", "https://baxter.wd1.myworkdayjobs.com/baxter?Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 18 PL ilanı
    ("Becton Dickinson", "https://jobs.bd.com/search-jobs/Poland"),  # pol 7 link 48
    ("BorgWarner", "https://borgwarner.wd5.myworkdayjobs.com/BorgWarner_Careers?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 82 PL ilanı
    ("Boston Scientific", "https://jobs.bostonscientific.com/search-jobs/Poland"),  # pol 2 link 113
    ("Bristol Myers Squibb", "https://bristolmyerssquibb.wd5.myworkdayjobs.com/BMS?locationHierarchy2=e1052455b56510224764d055bbd8a5ce"),  # Workday API 18 PL ilanı
    ("Broadridge", "https://broadridge.wd5.myworkdayjobs.com/Careers?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # wd API 1 PL ilanı
    ("Budimex", "https://www.budimex.pl/kariera/oferty-pracy"),  # pol 14 link 26
    ("Bunge", "https://jobs.bunge.com/search/?q=&locationsearch=Poland"),  # pol 12 link 152
    ("CGI", "https://cgi.njoyn.com/corp/xweb/xweb.asp?NTKN=c&clid=21001&Page=joblisting&CountryID=PL"),  # pol 59 link 125
    ("Cadence", "https://cadence.wd1.myworkdayjobs.com/External_Careers?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 1 PL ilanı
    ("Cargill", "https://careers.cargill.com/en/search-jobs/Poland"),  # pol 17 link 73
    ("Carrier", "https://carrier.wd5.myworkdayjobs.com/jobs?location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 8 PL ilanı
    ("Caterpillar (WD)", "https://cat.wd5.myworkdayjobs.com/CaterpillarCareers?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 7 PL ilanı
    ("Celestica", "https://careers.celestica.com/search/?q=&locationsearch=Poland"),  # pol 3 link 33
    ("Ciech", "https://ciechgroup.com/kariera/"),  # pol 10 link 11
    ("Colliers", "https://www.colliers.com/search/?q=&locationsearch=Poland"),  # pol 37 link 5
    ("Coloplast", "https://careers.coloplast.com/search/?q=&locationsearch=Poland"),  # pol 19 link 111
    ("Comarch", "https://kariera.comarch.pl/oferty-pracy/"),  # pol 29 link 26
    ("Corning", "https://careers.corning.com/us/en/search-results?keywords=Poland"),  # pol 17 link 47
    ("Credit Agricole Polska", "https://www.credit-agricole.pl/kariera"),  # pol 7 link 20
    ("Cushman & Wakefield", "https://cw.wd1.myworkdayjobs.com/External?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 22 PL ilanı
    ("Datadog", "https://job-boards.greenhouse.io/datadog"),  # gh API 1 PL ilanı
    ("Dell Technologies", "https://jobs.dell.com/en/jobs?location=Poland"),  # pol 26 link 51
    ("Deutsche Bank", "https://db.wd3.myworkdayjobs.com/DBWebsite?Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 1 PL ilanı
    ("Elastic", "https://job-boards.greenhouse.io/elastic"),  # gh API 23 PL ilanı
    ("Electrolux", "https://career.electroluxgroup.com/global/en/search-results?keywords=Poland"),  # pol 19 link 74
    ("ElevenLabs", "https://jobs.ashbyhq.com/elevenlabs"),  # ash API 25 PL ilanı
    ("Empik", "https://kariera.empik.com/"),  # pol 10 link 21
    ("Enea", "https://www.enea.pl/search/?q=&locationsearch=Poland"),  # pol 21 link 7
    ("Engie", "https://jobs.engie.com/search/?q=&locationsearch=Poland"),  # pol 16 link 129
    ("Estée Lauder", "https://careers.elcompanies.com/careers?location=Poland"),  # pol 24 link 28
    ("Experis", "https://www.experis.pl/search/?q=&locationsearch=Poland"),  # pol 19 link 11
    ("FIS", "https://careers.fisglobal.com/us/en/search-results?keywords=Poland"),  # pol 13 link 59
    ("Flex", "https://flextronics.wd1.myworkdayjobs.com/Careers?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 3 PL ilanı
    ("Fortrea", "https://fortrea.wd1.myworkdayjobs.com/Fortrea?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 29 PL ilanı
    ("Fortum", "https://www.fortum.pl/kariera"),  # pol 4 link 6
    ("GE Aerospace", "https://careers.geaerospace.com/global/en/search-results?keywords=Poland"),  # pol 15 link 68
    ("GPW (Warsaw Stock Exchange)", "https://www.gpw.pl/kariera"),  # pol 4 link 13
    ("Gartner", "https://jobs.gartner.com/jobs/?location=Poland"),  # pol 5 link 87
    ("GitLab", "https://job-boards.greenhouse.io/gitlab"),  # gh API 16 PL ilanı
    ("Grafton Recruitment", "https://www.grafton.pl/en/jobs"),  # pol 27 link 84
    ("H&M", "https://career.hm.com/search/?country=Poland"),  # pol 3 link 37
    ("HP Inc.", "https://hp.wd5.myworkdayjobs.com/ExternalCareerSite?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 5 PL ilanı
    ("HRK", "https://www.hrk.pl/oferty-pracy"),  # pol 9 link 29
    ("Haleon", "https://careers.haleon.com/"),  # pol 29 link 20
    ("HelloFresh", "https://careers.hellofresh.com/global/en/search-results?keywords=Poland"),  # pol 21 link 31
    ("Hewlett Packard Enterprise", "https://careers.hpe.com/us/en/search-results?keywords=Poland"),  # pol 13 link 81
    ("Hexagon", "https://careers.hexagon.com/search/?q=&locationsearch=Poland"),  # pol 5 link 60
    ("Jabil", "https://jabil.wd5.myworkdayjobs.com/Jabil_Careers?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 50 PL ilanı
    ("JetBrains", "https://job-boards.greenhouse.io/jetbrains"),  # gh API 2 PL ilanı
    ("KONE", "https://kone.wd3.myworkdayjobs.com/Careers?Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 26 PL ilanı
    ("Kainos", "https://careers.kainos.com/"),  # pol 2 link 30
    ("Kaufland", "https://kariera.kaufland.pl/"),  # pol 2 link 18
    ("Knight Frank", "https://www.knightfrank.com.pl/kariera"),  # pol 9 link 5
    ("LSEG", "https://lseg.wd3.myworkdayjobs.com/Careers?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 29 PL ilanı
    ("Lear", "https://jobs.lear.com/search/?q=&locationsearch=Poland"),  # pol 2 link 225
    ("Liebherr", "https://careers.liebherr.com/search/?q=&locationsearch=Poland"),  # pol 6 link 103
    ("Lingaro", "https://careers.smartrecruiters.com/lingaro"),  # sr API 1 PL ilanı
    ("Lotte Wedel", "https://www.wedel.pl/kariera/"),  # pol 3 link 9
    ("MSD", "https://jobs.msd.com/gb/en/search-results?keywords=Poland"),  # pol 18 link 64
    ("Magna", "https://magna.wd3.myworkdayjobs.com/Magna?Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 11 PL ilanı
    ("Mahle", "https://jobs.mahle.com/poland/en/"),  # pol 7 link 68
    ("ManpowerGroup", "https://www.manpower.pl/search/?q=&locationsearch=Poland"),  # pol 18 link 17
    ("Maspex", "https://www.maspex.com/kariera/oferty-pracy/"),  # pol 7 link 15
    ("McCormick (Kamis)", "https://careers.mccormick.com/search/?q=&locationsearch=Poland"),  # pol 37 link 104
    ("Medtronic", "https://medtronic.wd1.myworkdayjobs.com/MedtronicCareers?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 19 PL ilanı
    ("Merck KGaA (EMD)", "https://careers.merckgroup.com/global/en/search-results?keywords=Poland"),  # pol 22 link 49
    ("MongoDB", "https://job-boards.greenhouse.io/mongodb"),  # gh API 3 PL ilanı
    ("Motorola Solutions", "https://motorolasolutions.wd5.myworkdayjobs.com/Careers?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 50 PL ilanı
    ("N-iX", "https://careers.n-ix.com/jobs/?country=Poland"),  # pol 2 link 53
    ("NTT DATA", "https://careers.nttdata.com/global/en/search-results?keywords=Poland"),  # pol 19 link 40
    ("NVIDIA", "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite?locationHierarchy1=2fcb99c455831013ea52d8783aa0329c"),  # Workday API 17 PL ilanı
    ("Netflix", "https://explore.jobs.netflix.net/careers?location=Warsaw%2C%20Poland"),  # pol 27 link 12
    ("Netguru", "https://apply.workable.com/global/en/search-results?keywords=Poland"),  # pol 7 link 28
    ("Neuca", "https://www.neuca.pl/kariera"),  # pol 3 link 5
    ("Ocado Technology", "https://careers.ocadogroup.com/jobs?location=Poland"),  # pol 13 link 94
    ("Okta", "https://job-boards.greenhouse.io/okta"),  # gh API 2 PL ilanı
    ("Oliver Wyman", "https://careers.marsh.com/global/en/oliver-wyman-search?keywords=Warsaw"),  # pol 26 link 28
    ("Orange Polska", "https://orange.jobs/fr/fr/search-results?keywords=Poland"),  # pol 43 link 90
    ("PKO Bank Polski", "https://kariera.pkobp.pl/search/?q=&locationsearch=Poland"),  # pol 15 link 40
    ("People Can Fly", "https://careers.smartrecruiters.com/peoplecanfly"),  # sr API 4 PL ilanı
    ("Pernod Ricard", "https://pernodricard.wd3.myworkdayjobs.com/pernod-ricard?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 2 PL ilanı
    ("Plastic Omnium", "https://careers.opmobility.com/search/?q=&locationsearch=Poland"),  # pol 8 link 95
    ("Play (P4)", "https://kariera.play.pl/search/?q=&locationsearch=Poland"),  # pol 9 link 10
    ("Poczta Polska", "https://www.poczta-polska.pl/kariera/"),  # pol 4 link 104
    ("Ramboll", "https://www.ramboll.com/careers/job-search?country=Poland"),  # pol 4 link 47
    ("Red Bull", "https://jobs.redbull.com/pl-pl?country=Poland"),  # pol 2 link 5
    ("Revvity", "https://revvity.wd103.myworkdayjobs.com/External?Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # wd API 12 PL ilanı
    ("Rockwool", "https://www.rockwool.com/jobs?location=Poland"),  # pol 4 link 126
    ("Sabre", "https://sabre.wd1.myworkdayjobs.com/SabreJobs?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 23 PL ilanı
    ("Salesforce", "https://salesforce.wd12.myworkdayjobs.com/External_Career_Site?CF_-_REC_-_LRV_-_Job_Posting_Anchor_-_Country_from_Job_Posting_Location_Extended=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 5 PL ilanı
    ("Scania", "https://jobs.scania.com/search/?q=&locationsearch=Poland"),  # pol 16 link 214
    ("Schaeffler", "https://jobs.schaeffler.com/search/?q=&locationsearch=Poland"),  # pol 30 link 172
    ("ServiceNow", "https://careers.servicenow.com/jobs/?location=Poland"),  # pol 2 link 31
    ("Signify", "https://www.careers.signify.com/global/en/search-results?keywords=Poland"),  # pol 20 link 62
    ("Sii Polska", "https://sii.pl/oferty-pracy/"),  # pol 7 link 86
    ("Smith & Nephew", "https://smithnephew.wd5.myworkdayjobs.com/External?Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # wd API 37 PL ilanı
    ("SoftServe", "https://career.softserveinc.com/en-us/vacancies"),  # pol 7 link 19
    ("Software Mind", "https://careers.smartrecruiters.com/softwaremind"),  # sr API 34 PL ilanı
    ("Sonova", "https://jobs.sonova.com/search-jobs/Poland"),  # pol 4 link 92
    ("Sopra Steria", "https://www.soprasteria.pl/kariera/oferty-pracy"),  # pol 6 link 19
    ("Spyrosoft", "https://spyro-soft.com/career"),  # pol 32 link 34
    ("Straumann", "https://careers.straumann.com/global/en/search-results?keywords=Poland"),  # pol 7 link 19
    ("SumUp", "https://job-boards.greenhouse.io/sumup"),  # gh API 1 PL ilanı
    ("Synopsys", "https://careers.synopsys.com/search-jobs/Poland"),  # pol 10 link 38
    ("TE Connectivity", "https://careers.te.com/search/?q=&locationsearch=Poland"),  # pol 9 link 58
    ("Tech Mahindra", "https://careers.techmahindra.com/"),  # pol 2 link 48
    ("Tetra Pak", "https://jobs.tetrapak.com/search/?q=&locationsearch=Poland"),  # pol 8 link 36
    ("Teva", "https://careers.teva/"),  # pol 28 link 14
    ("Thales", "https://careers.thalesgroup.com/global/en/search-results?keywords=Poland"),  # pol 6 link 64
    ("Trane Technologies", "https://careers.tranetechnologies.com/global/en/search-results?keywords=Poland"),  # pol 16 link 100
    ("Uniqa", "https://www.uniqa.pl/kariera/"),  # pol 26 link 5
    ("Unisys", "https://unisys.wd5.myworkdayjobs.com/External?locationCountry=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 10 PL ilanı
    ("Vestas", "https://careers.vestas.com/search/?q=&locationsearch=Poland"),  # pol 5 link 51
    ("Viatris", "https://viatris.wd5.myworkdayjobs.com/External?Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # wd API 3 PL ilanı
    ("Vinci", "https://jobs.vinci.com/search-jobs/Poland"),  # pol 63 link 35
    ("VirtusLab", "https://virtuslab.com/careers/"),  # pol 44 link 19
    ("Warner Bros. Discovery", "https://careers.wbd.com/global/en/search-results?keywords=Poland"),  # pol 22 link 36
    ("Warta", "https://www.warta.pl/kariera/"),  # pol 5 link 7
    ("Workday", "https://workday.wd5.myworkdayjobs.com/Workday?Location_Country=131d5ac7e3ee4d7b962bdc96e498e412"),  # Workday API 8 PL ilanı
    ("Yara", "https://jobs.yara.com/search/?q=&locationsearch=Poland"),  # pol 4 link 60
    ("Zimmer Biomet", "https://careers.zimmerbiomet.com/us/en/search-results?keywords=Poland"),  # pol 22 link 49
    ("Zurich", "https://www.careers.zurich.com/search/?q=&locationsearch=Poland"),  # pol 12 link 69
    # --- Filtresiz ilan listeleri (konum kapısı yurt dışı ilanları eler) ---
    ("AbbVie", "https://careers.abbvie.com/en/jobs?country=Poland"),  # genel liste, link 78
    ("Adamed", "https://www.adamed.com/kariera/oferty-pracy"),  # genel liste, link 46
    ("Arcadis", "https://careers.arcadis.com/"),  # genel liste, link 129
    ("Atlas Copco", "https://www.atlascopcogroup.com/en/careers"),  # genel liste, link 52
    ("Autoliv", "https://www.autoliv.com/careers"),  # genel liste, link 24
    ("Baker McKenzie", "https://careers.bakermckenzie.com/"),  # genel liste, link 56
    ("Ball", "https://www.ball.com/careers"),  # genel liste, link 22
    ("Beiersdorf", "https://www.beiersdorf.com/career"),  # genel liste, link 78
    ("Billennium", "https://billennium.com/career/"),  # genel liste, link 22
    ("C.H. Robinson", "https://jobs.chrobinson.com/search-jobs/Poland"),  # genel liste, link 32
    ("Capita", "https://www.capita.com/careers"),  # genel liste, link 38
    ("Ciklum", "https://jobs.ciklum.com/jobs/?location=Poland"),  # genel liste, link 44
    ("Clifford Chance", "https://careers.cliffordchance.com/"),  # genel liste, link 53
    ("Cummins", "https://cummins.jobs/poland/jobs/"),  # genel liste, link 17
    ("DACHSER", "https://www.dachser.pl/pl/kariera"),  # genel liste, link 120
    ("DLA Piper", "https://www.dlapiper.com/en/careers"),  # genel liste, link 28
    ("Dentons", "https://www.dentons.com/en/careers"),  # genel liste, link 17
    ("Diageo", "https://www.diageo.com/en/careers"),  # genel liste, link 409
    ("Dow", "https://corporate.dow.com/en-us/careers.html"),  # genel liste, link 34
    ("E.ON", "https://jobs.eon.com/en?location=Poland"),  # genel liste, link 67
    ("Ebury", "https://careers.ebury.com/"),  # genel liste, link 18
    ("Ecolab", "https://jobs.ecolab.com/search-jobs/Poland"),  # genel liste, link 39
    ("Endava", "https://careers.endava.com/en/Jobs?location=Poland"),  # genel liste, link 16
    ("Fresenius", "https://karriere.fresenius.de/"),  # genel liste, link 10
    ("GXO", "https://jobs.gxo.com/"),  # genel liste, link 76
    ("Goodyear", "https://jobs.goodyear.com/search/?q=&locationsearch=Poland"),  # genel liste, link 5
    ("Huawei", "https://career.huawei.com/reccampportal/portal5/social-recruitment.html"),  # genel liste, link 64
    ("ING Bank Śląski", "https://www.ing.pl/kariera"),  # genel liste, link 216
    ("Jacobs", "https://careers.jacobs.com/"),  # genel liste, link 42
    ("Kongsberg", "https://www.kongsberg.com/careers/vacancies/?country=Poland"),  # genel liste, link 80
    ("Kraft Heinz", "https://careers.kraftheinz.com/search/?q=&locationsearch=Poland"),  # genel liste, link 12
    ("LTIMindtree", "https://www.ltimindtree.com/careers/"),  # genel liste, link 11
    ("Mercedes-Benz", "https://jobs.mercedes-benz.com/en?country=Poland"),  # genel liste, link 12
    ("Mondi", "https://www.mondigroup.com/careers/"),  # genel liste, link 54
    ("Mott MacDonald", "https://www.mottmac.com/en/careers/job-search/?location=Poland"),  # genel liste, link 46
    ("Organon", "https://jobs.organon.com/search/?q=&locationsearch=Poland"),  # genel liste, link 40
    ("PSI CRO", "https://www.psi-cro.com/careers"),  # genel liste, link 39
    ("Pepco", "https://pepcogroup.eu/careers/"),  # genel liste, link 7
    ("RWE", "https://www.rwe.com/en/careers/"),  # genel liste, link 126
    ("Ryanair (Buzz)", "https://careers.ryanair.com/"),  # genel liste, link 119
    ("Safran", "https://www.safran-group.com/jobs?countries=Poland"),  # genel liste, link 55
    ("Sandoz", "https://www.sandoz.com/careers/career-search/?country=Poland"),  # genel liste, link 58
    ("Savills", "https://www.savills.com/careers/"),  # genel liste, link 29
    ("Servier", "https://servier.com/en/careers/"),  # genel liste, link 18
    ("Siemens Energy", "https://jobs.siemens-energy.com/en_US/jobs/Jobs?location=Poland"),  # genel liste, link 66
    ("Société Générale", "https://careers.societegenerale.com/en/search?refinementList%5Bjob_country%5D%5B0%5D=Poland"),  # genel liste, link 98
    ("Stellantis", "https://www.stellantis.com/en/careers"),  # genel liste, link 8
    ("Text (LiveChat)", "https://www.text.com/careers/"),  # genel liste, link 12
    ("Veolia", "https://www.veolia.com/en/careers"),  # genel liste, link 23
    ("Wärtsilä", "https://www.wartsila.com/careers"),  # genel liste, link 19
    ("adidas", "https://careers.adidas-group.com/"),  # genel liste, link 51
]


def _dedupe(sites: list) -> list:
    seen, out = set(), []
    for name, url in sites:
        if url not in seen:
            seen.add(url)
            out.append((name, url))
    return out


COMPANY_CAREER_SITES = _dedupe(COMPANY_CAREER_SITES)
COMPANY_BY_URL = {url: name for name, url in COMPANY_CAREER_SITES}
