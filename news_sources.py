# https://github.com/yavuz/news-feed-list-of-countries

news_sources = {
    "US": [
        "http://rss.cnn.com/rss/cnn_topstories.rss",
        "https://feeds.npr.org/1001/rss.xml",
        "https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml"
    ],
    "SK": [
        "https://www.pravda.sk/rss/xml",
        "https://dennikn.sk/feed",
        "https://www.trend.sk/rss.xml"
    ],
    "SI": [
        "https://english.sta.si/rss-0",
        "https://www.total-slovenia-news.com/news?format=feed&type=rss"
    ],
    "MK": [
        "https://balkaninsight.com/feed/",
        "https://www.rferl.org/api/zbqiml-vomx-tpeqkmy"
    ],
    "MD": [
        "https://balkaninsight.com/feed/"
    ],
    "BG": [
        "https://www.dnevnik.bg/rss/",
        "https://bnr.bg/en/rss",
        "https://www.economic.bg/rss/en/all.xml"
    ],
    "HR": [
        "https://vlada.gov.hr/rss.aspx?ID=14956",
        "https://total-croatia-news.com/feed/"
    ],
    "RS": [
        "https://www.stat.gov.rs/en-us/RSS",
        "https://www.blic.rs/rss/Vesti/Svet"
    ],
    "AL": [
        "https://www.tiranatimes.com/?feed=rss2",
        "https://balkaninsight.com/category/bi/albania/feed/"
    ],
    "BA": [
        "https://www.klix.ba/rss",
        "https://www.nezavisne.com/rss/najnovije"
    ],
    "ME": [
        "https://www.cdm.me/feed/",
        "https://www.vijesti.me/rss"
    ],
    "RO": [
        "https://www.mediafax.ro/rss",
        "https://www.agerpres.ro/rss",
        "https://www.romania-insider.com/rss"
    ],
    "GB": [
        "http://feeds.bbci.co.uk/news/rss.xml",
        "https://www.theguardian.com/uk/rss",
        "https://www.independent.co.uk/news/uk/rss"
    ],
    "DE": [  # Germany
        "https://www.tagesschau.de/xml/rss2/",
        "https://rss.dw.com/rdf/rss-en-all",
        "https://www.spiegel.de/international/index.rss"
    ],
    "FR": [  # France
        "https://www.france24.com/en/rss",
        "https://www.lemonde.fr/en_rss/rss_une.xml",
        "https://www.lefigaro.fr/rss/figaro_international.xml"
    ],
    "IT": [  # Italy
        "https://www.ansa.it/english/english_rss.xml",
        "https://www.corriere.it/rss/homepage.xml",
        "https://www.repubblica.it/rss/homepage/rss2.0.xml"
    ],
    "ES": [  # Spain
        "https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/portada",
        "https://rss.elconfidencial.com/espana/",
        "https://www.abc.es/rss/feeds/abc_ultima.xml"
    ],
    "CA": [
        "https://www.cbc.ca/cmlink/rss-topstories",  # CBC Top Stories
        "https://rss.cbc.ca/lineup/world.xml",       # CBC World
        "https://www.theglobeandmail.com/international/rss",  # The Globe and Mail
        "https://www.ctvnews.ca/rss/ctvnews-ca-top-stories-public-rss-1.822009",  # CTV News Top Stories
        "https://nationalpost.com/feed/",  # National Post
        "https://globalnews.ca/feed/",  # Global News
        "https://www.torontosun.com/feed/",  # Toronto Sun
    ],
    "CZ": [
        "https://www.idnes.cz/rss",
        "https://www.ceskenoviny.cz/sluzby/rss/",
        "https://www.novinky.cz/rss",
        "https://english.radio.cz/rss",
        "https://www.praguemorning.cz/feed/",
        "https://www.denik.cz/rss.html",
        "https://zpravy.aktualne.cz/rss/",
        "https://hn.cz/?p=000000_rss",
        "https://www.forum24.cz/feed",
        "https://feeds.feedburner.com/penize?format=xml",
        "https://servis.lidovky.cz/rss.aspx?c=ln_lidovky",
        
    ],
    "AU": [  # Australia
        "https://www.abc.net.au/news/feed/1948/rss.xml",
        "https://www.smh.com.au/rss/feed.xml",
        "https://www.theguardian.com/australia-news/rss"
    ],
    "IN": [  # India
        "https://timesofindia.indiatimes.com/rssfeedstopstories.cms",
        "https://www.hindustantimes.com/feeds/rss/news/rssfeed.xml",
        "https://www.ndtv.com/rss"
    ],
    "JP": [  # Japan
        "https://www3.nhk.or.jp/rss/news/cat0.xml",
        "https://english.kyodonews.net/rss/news.xml",
        "https://japantoday.com/rss"
    ],
    "KR": [  # South Korea
        "https://www.koreatimes.co.kr/www/rss/rss.xml",
        "https://en.yna.co.kr/RSS/news.xml",
        "https://koreajoongangdaily.joins.com/rss/"
    ],
    "BR": [  # Brazil
        "https://rss.uol.com.br/feed/noticias.xml",
        "https://g1.globo.com/rss/g1/",
        "https://feeds.folha.uol.com.br/emcimadahora/rss091.xml"
    ],
    "MX": [  # Mexico
        "https://www.eluniversal.com.mx/rss.xml",
        "https://rss.eleconomista.com.mx/rss/rss_site.php",
        "https://www.excelsior.com.mx/rss"
    ],
    "ZA": [  # South Africa
        "https://www.news24.com/rss/",
        "https://www.timeslive.co.za/rss/",
        "https://mg.co.za/feed/"
    ],
    "EG": [  # Egypt
        "https://egyptindependent.com/feed/",
        "https://english.ahram.org.eg/Portal/1/RSS.aspx",
        "https://www.almasryalyoum.com/rss.aspx"
    ],
    "NG": [  # Nigeria
        "https://punchng.com/feed/",
        "https://www.vanguardngr.com/feed/",
        "https://www.thenationonlineng.net/feed/"
    ],
    "RU": [  # Russia
        "https://www.rt.com/rss/",
        "https://tass.com/rss/v2.xml",
        "https://themoscowtimes.com/rss/news"
    ],
    "CN": [  # China
        "http://www.chinadaily.com.cn/rss/china_rss.xml",
        "http://www.globaltimes.cn/rss/index.xml",
        "http://news.xinhuanet.com/english/rss/domestic.xml"
    ],
    "SA": [  # Saudi Arabia
        "https://www.arabnews.com/rss.xml",
        "https://english.aawsat.com/feed",
        "https://www.saudigazette.com.sa/rss"
    ],
    "TR": [  # Turkey
        "https://www.dailysabah.com/rss",
        "https://www.hurriyetdailynews.com/rss.php",
        "https://bianet.org/english/rss"
    ],
    "SE": [  # Sweden
        "https://www.thelocal.se/feeds/rss.php",
        "https://www.svd.se/feed/rss/senaste",
        "https://sverigesradio.se/rssfeed/sr_international_eng"
    ],
    "NL": [  # Netherlands
        "https://www.dutchnews.nl/feed/",
        "https://nltimes.nl/feed/rss.xml",
        "https://www.telegraaf.nl/rss/"
    ],
    "PL": [  # Poland
        "https://www.polsatnews.pl/rss/wszystkie.xml",
        "https://www.rmf24.pl/feed",
        "https://www.tvn24.pl/tvn24-rss.xml"
    ],
    "AR": [  # Argentina
        "https://www.lanacion.com.ar/arc/outboundfeeds/rss/?outputType=xml",
        "https://www.clarin.com/rss/lo-ultimo/",
        "https://www.infobae.com/america/rss"
    ],
    "IL": [  # Israel
        "https://www.jpost.com/rss/rssfeedsheadlines.aspx",
        "https://www.haaretz.com/cmlink/1.4605045",
        "https://www.timesofisrael.com/feed/"
    ],
    "GR": [  # Greece
        "https://www.ekathimerini.com/rss",
        "https://www.tovima.gr/feed/",
    ],
    "IE": [  # Ireland
        "https://www.irishtimes.com/cmlink/1.1319192",
        "https://www.irishmirror.ie/rss.xml",
    ],
    "AT": [  # Austria
        "https://www.derstandard.at/rss",
        "https://www.diepresse.com/rss",
    ],
    "PH": [  # Philippines
        "https://news.abs-cbn.com/feeds/latestnews",
        "https://www.gmanetwork.com/news/rss/",
    ],
    "PK": [  # Pakistan
        "https://www.dawn.com/feeds/home",
        "https://www.thenews.com.pk/rss/1/1",
    ],
    "TH": [  # Thailand
        "https://www.bangkokpost.com/rss/data.xml",
        "https://www.nationthailand.com/rss",
    ],
    "NZ": [  # New Zealand
        "https://www.nzherald.co.nz/rss",
        "https://www.stuff.co.nz/rss",
    ],
    "AE": [  # United Arab Emirates
        "https://www.thenationalnews.com/rss",
        "https://gulfnews.com/rss?category=latest",
    ],
    "BE": [  # Belgium
        "https://www.brusselstimes.com/feed/",
        "https://www.dhnet.be/rss/section/actu/belgique.xml",
    ],
    "CH": [  # Switzerland
        "https://www.swissinfo.ch/service/eng/rssxml/top/index.xml",
        "https://www.swissinfo.ch/service/eng/rssxml/all/index.xml",
    ],
    "CL": [  # Chile
        "https://www.emol.com/rss.asp",
        "https://www.latercera.com/feed/",
    ],
    "FI": [  # Finland
        "https://www.hs.fi/rss/tuoreimmat.xml",
        "https://yle.fi/uutiset/rss/uutiset.rss",
    ],
    "HU": [  # Hungary
        "https://www.budapesttimes.hu/feed/",
        "https://index.hu/24ora/rss/",
    ],
    "ID": [  # Indonesia
        "https://rss.detik.com/index.php/detikcom",
        "https://www.thejakartapost.com/rss",
    ],
    "KE": [  # Kenya
        "https://www.nation.co.ke/rss.xml",
        "https://www.standardmedia.co.ke/rss/headlines.php",
    ],
    "MY": [  # Malaysia
        "https://www.thestar.com.my/rss/news/nation",
        "https://www.nst.com.my/rss",
    ],
    "NO": [  # Norway
        "https://www.nrk.no/toppsaker.rss",
        "https://www.aftenposten.no/rss",
    ],
    "PT": [  # Portugal
        "https://feeds.publico.pt/rss",
        "https://www.jn.pt/rss",
    ],
    "SG": [  # Singapore
        "https://www.straitstimes.com/news/singapore/rss.xml",
        "https://www.channelnewsasia.com/rssfeeds/8395986",
    ],
    "TW": [  # Taiwan
        "https://focustaiwan.tw/rss/society.xml",
        "https://www.taiwannews.com.tw/en/rss.php",
    ],
    "UA": [  # Ukraine
        "https://www.kyivpost.com/feed",
        "https://www.pravda.com.ua/eng/rss/view_news/",
    ],
    "VN": [  # Vietnam
        "https://vietnamnews.vn/rss",
        "https://e.vnexpress.net/rss",
    ]
}

countries_with_news = list(news_sources.keys())