#!/usr/bin/env python3
# Generates the JP/EN static pages. Run: python3 build.py
import os, html, json
OUT = os.path.dirname(os.path.abspath(__file__))
V = "2"  # cache bust
ORIG = "http://www.kinenaoto.com"
e = html.escape

# ---------------- data ----------------
NEWS = [  # date, id(or None), ja, en
 ("11.13.2026","8785","木根尚登メールマガジン「キネメガ」配信一時停止のお知らせ","Notice: Naoto Kine's Email Newsletter \"Kinemega\" Is Temporarily Suspended"),
 ("10.31.2026","8657","【10月31日追記】木根尚登ソロツアー初日に小室哲哉、千秋楽に宇都宮隆ゲスト出演決定!!","Update (Oct 31): Tetsuya Komuro to Guest on Opening Night, Takashi Utsunomiya on the Final Night of Naoto Kine's Solo Tour"),
 ("10.29.2026","8718","【10月29日追記】木根尚登ツアーオフィシャルグッズ各会場にて販売！","Update (Oct 29): Official Tour Merchandise on Sale at Every Venue"),
 ("10.08.2026","8753","【ライブ出演情報】ノスタルジイ・ソングス Vol.6","Live Appearance: ノスタルジイ・ソングス Vol.6"),
 ("08.12.2026","8714","木根尚登『電気じかけ〜』サイン本にお名前入れお渡し会三宮で開催","Signed Copies of 『電気じかけ〜』 With Personalized Names: Meet and Greet in Sannomiya"),
 ("06.19.2026",None,"ライブ出演情報：一ノ宮頼子バースディライブ","Live Appearance: Yoriko Ichinomiya Birthday Live"),
 ("06.19.2026",None,"ライブ出演情報：四角佳子&木根尚登 フォークな午後 Vol.6","Live Appearance: Yoshiko Shikaku and Naoto Kine, Folk Afternoon Vol.6"),
 ("04.28.2026",None,"木根尚登『電気じかけ〜』サイン本にお名前入れお渡し会開催","Signed Copies of 『電気じかけ〜』 With Personalized Names: Meet and Greet"),
 ("04.01.2026",None,"【ライブ出演情報】eri kamiya meets naoto kine 近況報告会 2026","Live Appearance: eri kamiya meets naoto kine, Update Meeting 2026"),
 ("11.28.2025",None,"大手町公演物販のご案内 木根尚登からのプレゼント企画も実施！","Otemachi Show Merchandise Guide, Plus a Gift Campaign From Naoto Kine"),
 ("11.08.2025",None,"ライブ出演情報：青春のグラフィティコンサート2026","Live Appearance: Seishun no Graffiti Concert 2026"),
 ("09.11.2025",None,"物販のお知らせ／ツアーについてご案内とお願い","Merchandise Notice, and Tour Information and Requests"),
 ("09.09.2025",None,"木根尚登アルバム『中央線』アナログレコード2枚組で9月12日発売！","Naoto Kine's Album 『中央線』 Arrives on a Two Disc Analog Record on September 12"),
 ("09.08.2025",None,"木根尚登弾き語りツアー『中央線沿線物語〜藤井徹貫に捧ぐ〜』","Naoto Kine Solo Acoustic Tour 『中央線沿線物語〜藤井徹貫に捧ぐ〜』"),
 ("09.01.2025",None,"【楽曲提供&プロデュース】荻野まどかCD『消印』10月10日発売","Songwriting and Production: Madoka Ogino's CD 『消印』 Out October 10"),
 ("07.20.2025",None,"木根尚登事務所より、皆様へお願い（※7月23日追記）","A Request to Everyone From Naoto Kine's Office (Updated July 23)"),
 ("07.20.2025",None,"FM出演情報：モナミの幸せカモン！カモン!!カモン!!!","FM Appearance: モナミの幸せカモン！カモン!!カモン!!!"),
 ("03.10.2025",None,"【ライブ情報】eri kamiya meets naoto kine","Live Information: eri kamiya meets naoto kine"),
 ("12.03.2024",None,"【ライブ出演情報】矢川プラス音楽の日","Live Appearance: Yagawa Plus Music Day"),
 ("12.02.2024",None,"新曲「INCLUSIVE」配信決定！","New Song \"INCLUSIVE\" Coming to Streaming"),
 ("11.30.2024",None,"【ライブ出演情報】木根尚登×佐藤竹善 My Favorite Songs","Live Appearance: Naoto Kine and Chizen Sato, My Favorite Songs"),
 ("11.28.2024",None,"30日羽田昼公演 CD先行物販のご案内","Guide to Advance CD Sales at the November 30 Haneda Matinee"),
]

ALBUMS = [  # ja title, date, label, no, price
 ("中央線","2010.4.7","","YRCN-95141","3,060"),
 ("NEW TOWN STREET","2008.11.19","","YRCN-95017","3,060"),
 ("道","2007.4.4","R and C Ltd.","YRCN-11092","3,060"),
 ("Life","2005.10.26","R and C Ltd.","初回生産限定盤 YRCN-11059 / 通常盤 YRCN-11069","3,060"),
 ("ci e la musica due","2003.11.19","R&C Japan","YRCN-11015","2,338"),
 ("ci e la musica〜約束された物語〜","2002.12.21","R&C Japan","YRCN-11001","1,800"),
 ("RUNNING ON","2002.5.29","R&C Japan","YRCN-31502","1,835"),
 ("徒然","2001.11.26","Rojam Entertainment Limited","5681005-2","2,100"),
 ("浮雲","2001.9.1","Rojam Entertainment Limited","5681003-2","2,100"),
 ("The Best of Naoto Kine 15 Goodies","2000.3.23","","ESCB 2123","3,059"),
 ("Beginning Place〜始まりの場所〜","1998.10.31","","ESCB1916","3,059"),
 ("REMEMBER ME？","1996.11.25","","ESCB 1800","2,800"),
 ("liquid sun","1995.12.1","","ESCB 1697","2,800"),
 ("NEVER TOO LATE","1993.9.9","","ESCB1424","2,200"),
 ("Roots of The Tree","1992.12.12","","ESCB1339","2,200"),
]

BOOKS = [  # title, first ed (date, publisher, price), paperback (date, publisher, price) or None
 ("CAROL",("1989.04.15","ソニー・マガジンズ","1,240"),("1991.04.10","角川書店","430")),
 ("ユンカース・カム・ヒア",("1990.01.25","ソニー・マガジンズ","1,240"),("1993.03.25","角川書店","430")),
 ("ユンカース・カム・ヒア2",("1990.11.22","ソニー・マガジンズ","1,240"),("1995.02.25","角川書店","430")),
 ("月はピアノに誘われて",("1991.07.05","角川書店","1,300"),("1993.04.10","角川書店","470")),
 ("夢の木",("1992.12.05","ソニー・マガジンズ","1,300"),("1995.05.17","ソニー・マガジンズ","560")),
 ("武蔵野蹴球団（文庫版：いつか見た遠い空）",("1993.04.25","角川書店","1,300"),("1996.05.25","角川書店","560")),
 ("夢のつづき",("1993.08.02","ソニー・マガジンズ","1,200"),("1996.02.17","ソニー・マガジンズ","540")),
 ("いつか逢える日に",("1994.12.15","幻冬舎","1,400"),("1998.02.25","幻冬舎","495")),
 ("それでもいいと思ってた",("1995.02.28","角川書店","1,300"),("1998.02.25","角川書店","533")),
 ("八王子のレッド・ツェッペリン",("1996.01.26","角川書店","1,300"),("1999.01.25","角川書店","495")),
 ("P",("1996.12.06","幻冬舎","1,500"),None),
 ("天使の涙",("1997.04.25","幻冬舎","495"),None),
 ("北京オペラ",("1998.11.02","ソニー・マガジンズ","1,600"),None),
 ("ずっと好きだった",("1999.09.25","角川書店","1,400"),None),
 ("僕を忘れないで",("2002.03.30","角川書店","1,600"),None),
 ("七つの角笛〜Ci è la musica〜",("2003.11.28","メディアファクトリー","1,700"),None),
]
PUB_EN = {"ソニー・マガジンズ":"Sony Magazines","角川書店":"Kadokawa Shoten","幻冬舎":"Gentosha","メディアファクトリー":"Media Factory"}

ERAS = [
 ("1983–1989","1983 to 1989",
  ["1983　小室哲哉・宇都宮隆とTM NETWORKを結成。","1984　4/21 アルバム「RAINBOW RAINBOW」でEPICソニーよりデビュー。","1987　「Self Control」「Get Wild」などのヒットで一躍人気バンドに。","1988　東京ドームのコンサートを成功。ロックショー「CAROL Tour」で全国26都市68公演、23万人を動員。アルバム「CAROL」がチャート1位、97万枚を記録。作曲家としても活動を開始。","1989　ファンタジー小説「CAROL」で小説家デビュー。40万部を超えるヒット作に。"],
  ["1983　Formed TM NETWORK with Tetsuya Komuro and Takashi Utsunomiya.","1984　April 21: Debuted on EPIC Sony with the album RAINBOW RAINBOW.","1987　Hits such as Self Control and Get Wild made the band a sensation.","1988　A successful Tokyo Dome concert, followed by the rock show CAROL Tour: 68 shows in 26 cities for 230,000 fans. The album CAROL reached number one and sold 970,000 copies. He also began working as a composer.","1989　Debuted as a novelist with the fantasy novel CAROL, which sold more than 400,000 copies."]),
 ("1990–1995","1990 to 1995",
  ["1990　ニッポン放送「木根尚登のオールナイトニッポン」で1年間パーソナリティを務める。TM NETWORKからTMNへ。小説3作がいずれも15万部超のベストセラーに。","1991　アルバム「EXPO」が80万枚を記録。「TMN EXPO」ツアーは全国36都市66公演、20万人を動員。","1992　12/12 ソロ1stアルバム「Roots of The Tree」リリース。","1993　ソロ2ndアルバム「NEVER TOO LATE 夢のつづき」。ファーストライブをBunkamuraシアターコクーンで開催。","1994　4/21 TMN終了宣言。5/18・19 東京ドームでラストコンサート「TMN 4001 DAYS GROOVE」。","1995　原作アニメ映画「ユンカース・カム・ヒア」公開。12/1 ソロ3rdアルバム「liquid sun」リリース。"],
  ["1990　Hosted his own All Night Nippon radio show for a year. TM NETWORK became TMN. Three novels each sold more than 150,000 copies.","1991　The album EXPO sold 800,000 copies. The TMN EXPO tour drew 200,000 fans over 66 shows in 36 cities.","1992　December 12: Released his first solo album, Roots of The Tree.","1993　Second solo album NEVER TOO LATE. Held his first solo live shows at Bunkamura Theatre Cocoon.","1994　April 21: TMN announced its conclusion. May 18 and 19: the final concert, TMN 4001 DAYS GROOVE, at Tokyo Dome.","1995　The animated film Junkers Come Here, based on his novel, opened. December 1: Released his third solo album, liquid sun."]),
 ("1996–2000","1996 to 2000",
  ["1996　11/25 ソロ4thアルバム「REMEMBER ME?」（KINE NAOTO supported by TETSUYA KOMURO）リリース。","1998　10/31 ソロ5thアルバム「The Beginning Place」リリース。映画「キリコの風景」に出演、音楽も担当。","2000　3/23 ソロ6thアルバム「THE BEST OF NAOTO KINE IS GOODIES」リリース。7/27 TM NETWORK「Log-on to 21st Century」横浜アリーナ。12/5 小説「続・電気じかけの予言者たち」発表。"],
  ["1996　November 25: Released the fourth solo album REMEMBER ME?, credited as KINE NAOTO supported by TETSUYA KOMURO.","1998　October 31: Released the fifth solo album The Beginning Place. Appeared in and scored the film Kiriko no Fukei.","2000　March 23: Released the sixth solo album THE BEST OF NAOTO KINE IS GOODIES. July 27: TM NETWORK performed Log on to 21st Century at Yokohama Arena. December 5: Published the novel 続・電気じかけの予言者たち."]),
 ("2001–2005","2001 to 2005",
  ["2001　ミニアルバム「浮雲」（9/1）「徒然」（11/26）をリリース。12/7 エッセイ写真集「歌酔曲」発売。","2002　12/22・23 「NAOTO KINE 10th Anniversary Talk&Live Special」を東京で開催。","2003　11/19 ニューアルバム「Ci e la musica due」発売。","2004　4/21 TM NETWORK DOUBLE-DECADE “NETWORK” in YOKOHAMA ARENA。12/12 ホノルルマラソンを8時間かけて完走。","2005　4/8 ソロ・シングル「MY BEST FRIEND」発売。10/26 ソロ・アルバム「Life」発売。"],
  ["2001　Released the mini albums 浮雲 (September 1) and 徒然 (November 26). December 7: Published the essay and photo book 歌酔曲.","2002　December 22 and 23: Held NAOTO KINE 10th Anniversary Talk&Live Special in Tokyo.","2003　November 19: Released the album Ci e la musica due.","2004　April 21: TM NETWORK DOUBLE DECADE NETWORK at Yokohama Arena. December 12: Finished the Honolulu Marathon in eight hours.","2005　April 8: Released the solo single MY BEST FRIEND. October 26: Released the solo album Life."]),
 ("2006–2009","2006 to 2009",
  ["2007　50歳記念で50本の弾き語りライブを敢行。9/28 日本青年館でファイナル。4/4 アルバム「道」、10/10 シングル「ノックは3回〜Knock Three Times〜」（NHK「みんなのうた」）。12/5 TM NETWORK「SPEEDWAY」。","2008　7/1 書籍「LOST FOODS〜僕らの食べものが危ない〜」発売。11/19 アルバム「NEW TOWN STREET」発売。","2009　10/16 オフィシャルサイト ROOTS OF THE TREE がリニューアルオープン。12/26 TM 25周年記念の弾語りコンサート。"],
  ["2007　To mark his 50th birthday he played 50 solo acoustic shows, ending at Nippon Seinenkan on September 28. Released the album 道 (April 4) and the single Knock Three Times (October 10), an NHK Minna no Uta song. December 5: TM NETWORK released SPEEDWAY.","2008　July 1: Published LOST FOODS, a book about food and farming. November 19: Released the album NEW TOWN STREET.","2009　October 16: The official site ROOTS OF THE TREE was renewed. December 26: A solo acoustic concert for TM's 25th anniversary."]),
 ("2010–2016","2010 to 2016",
  ["2010　4/7 全曲弾き語りのアルバム「中央線」発売。","2011　4/1 木根尚登メールマガジンがスタート。","2012　ソロ20周年。4/18「キネバラ」「キネベス」、7/4「キネメロ」、9/26「キネソロ」を発売。","2013　5/22『RESET』発表。7/20・21 TM NETWORK FINAL MISSION をさいたまスーパーアリーナで開催。","2014　10/29 TM NETWORK 7年ぶりのオリジナルアルバム「QUIT30」発売。","2015　3/21・22 TM NETWORK 30th FINAL を横浜アリーナで開催。7/5 BSフジ「木根テレ！」レギュラースタート。","2016　9/26『Return』発表。"],
  ["2010　April 7: Released 中央線, an album of solo acoustic songs.","2011　April 1: His email newsletter began.","2012　His 20th year as a solo artist. Released キネバラ and キネベス (April 18), キネメロ (July 4) and キネソロ (September 26).","2013　May 22: Announced RESET. July 20 and 21: TM NETWORK FINAL MISSION at Saitama Super Arena.","2014　October 29: TM NETWORK released QUIT30, its first original album in seven years.","2015　March 21 and 22: TM NETWORK 30th FINAL at Yokohama Arena. July 5: Began the regular BS Fuji show Kine Tele!","2016　September 26: Announced Return."]),
]

LINKS = [
 ("よしもとアール・アンド・シー","http://www.randc.jp/"),("Elixir strings","http://web.gore.co.jp"),
 ("阿部薫","http://k-abe.org/"),("花乃ルサカ","http://www.hananorusaka.com/"),
 ("さおり","http://ameblo.jp/abc-mj-0123"),("株式会社アヴァンセ",""),
 ("神谷えり","http://erikamiya.com/"),("椎名へきる","http://www.hekiru-shiina.jp/"),
]

PAGES = ["", "information", "profile", "discography", "books", "photos", "fanclub", "links", "mail-magazine"]

T = {
 "ja": {
  "lang":"ja","name":"木根尚登","sub":"ROOTS OF THE TREE",
  "nav":{"information":"お知らせ","profile":"プロフィール","discography":"ディスコグラフィ","books":"書籍","photos":"フォト","fanclub":"ファンクラブ","links":"リンク","mail-magazine":"メールマガジン"},
  "home":"ホーム","cta":"公式サイトへ","lang_sw":"English",
  "tagline":"TM NETWORK のギタリスト、作曲家、作家。木根尚登の公式サイトを、静けさと読みやすさを大切にして再構成したデザイン提案サンプルです。",
  "hero_btn1":"最新のお知らせ","hero_btn2":"プロフィール",
  "sample_tag":"DESIGN PROPOSAL / SAMPLE",
  "s_news":"お知らせ","s_prof":"プロフィール","s_disc":"ディスコグラフィ","s_book":"書籍","more":"すべて見る",
  "page":{"information":("INFORMATION","お知らせ","最新情報とライブ出演情報です。カードを開くと詳細へのご案内が表示されます。"),
          "profile":("PROFILE","プロフィール","木根尚登の歩みを年代ごとにまとめています。"),
          "discography":("DISCOGRAPHY","ディスコグラフィ","ソロアルバム一覧です。"),
          "books":("BOOKS","書籍","小説作品の一覧です。"),
          "photos":("PHOTO GALLERY","フォトギャラリー",""),
          "fanclub":("FAN CLUB","ファンクラブ",""),
          "links":("LINKS","リンク","関連するサイトです。外部サイトが新しいタブで開きます。"),
          "mail-magazine":("MAIL MAGAZINE","メールマガジン","")},
  "open_orig":"元のお知らせを公式サイトで見る","ext":"外部サイトを開く","orig_site":"現在の公式サイト",
  "sample_note":"このサイトはSilver Fox Production ATL, Inc.によるデザイン提案のサンプルです。公式サイトではありません。写真はプレースホルダーです。",
  "price":"価格","rel":"発売日","label":"レーベル","cat":"品番","first":"単行本","paper":"文庫版","pub":"出版社",
  "tax_note":"価格は現在の公式サイトの表記（税込）に基づきます。",
  "profile_basic":("本名","木根尚登（きね なおと）","生年月日","1957年9月26日","出身","東京都"),
  "full_chrono":"詳しい年表は現在の公式サイトでご覧いただけます。",
  "photos_msg":"写真は随時追加していきます。",
  "fan_title":"オフィシャル・ファンクラブ「TREE of TIME」","fan_body":"活動期間：1994年11月〜2019年7月21日",
  "mm_body":"現在、木根尚登メールマガジン「キネメガ」の配信は一時停止されています。詳細は下記のお知らせをご確認ください。",
  "mm_btn1":"配信一時停止のお知らせ","mm_btn2":"メールマガジン登録ページ（公式サイト）",
  "credit_url":"https://silverfoxpro.com/jap/","orig_copy":"Copyright (C) IROAS CORPORATION All rights reserved.",
  "desc":"木根尚登 公式サイト（デザイン提案サンプル）。お知らせ、プロフィール、ディスコグラフィ、書籍。",
  "pending":"未接続","close_hint":"",
 },
 "en": {
  "lang":"en","name":"Naoto Kine","sub":"ROOTS OF THE TREE",
  "nav":{"information":"News","profile":"Profile","discography":"Discography","books":"Books","photos":"Photos","fanclub":"Fan Club","links":"Links","mail-magazine":"Newsletter"},
  "home":"Home","cta":"Official Site","lang_sw":"日本語",
  "tagline":"Guitarist, composer and author of TM NETWORK. A design proposal sample that reorganizes Naoto Kine's official site with calm and clarity.",
  "hero_btn1":"Latest News","hero_btn2":"Profile",
  "sample_tag":"DESIGN PROPOSAL / SAMPLE",
  "s_news":"News","s_prof":"Profile","s_disc":"Discography","s_book":"Books","more":"View all",
  "page":{"information":("NEWS","News","Latest updates and live appearances. Open a card for a link to the full announcement."),
          "profile":("PROFILE","Profile","A career overview, organized by era."),
          "discography":("DISCOGRAPHY","Discography","Solo albums."),
          "books":("BOOKS","Books","Novels by Naoto Kine."),
          "photos":("PHOTO GALLERY","Photo Gallery",""),
          "fanclub":("FAN CLUB","Fan Club",""),
          "links":("LINKS","Links","Related sites. External links open in a new tab."),
          "mail-magazine":("NEWSLETTER","Email Newsletter","")},
  "open_orig":"Read the original announcement on the official site","ext":"Open external site","orig_site":"Current official site",
  "sample_note":"This is a design proposal sample by Silver Fox Production ATL, Inc. It is not the official site. Photos are placeholders.",
  "price":"Price","rel":"Release date","label":"Label","cat":"Catalog no.","first":"Hardcover","paper":"Paperback","pub":"Publisher",
  "tax_note":"Prices follow the current official site (tax included, in yen).",
  "profile_basic":("Name","Naoto Kine","Born","September 26, 1957","From","Tokyo"),
  "full_chrono":"A detailed chronology is available on the current official site.",
  "photos_msg":"Photos will be added over time.",
  "fan_title":"Official Fan Club \"TREE of TIME\"","fan_body":"Active from November 1994 to July 21, 2019.",
  "mm_body":"Delivery of Naoto Kine's email newsletter \"Kinemega\" is temporarily suspended. Please see the notice below for details.",
  "mm_btn1":"Read the suspension notice","mm_btn2":"Newsletter sign up page (official site)",
  "credit_url":"https://silverfoxpro.com/","orig_copy":"Copyright (C) IROAS CORPORATION All rights reserved.",
  "desc":"Naoto Kine official site, design proposal sample. News, profile, discography and books.",
  "pending":"Not connected","close_hint":"",
 },
}

# ---------------- helpers ----------------
def ph(label="PHOTO"): return f'<div class="ph" aria-hidden="true"><span>{label}</span></div>'

def card(block, d, title, sub, detail, kind="std", ph_on=True):
    img = ph() if (ph_on and kind!="news") else ""
    d_html = f'<span class="d">{e(d)}</span>' if d else ""
    sub_html = f'<p class="sub">{e(sub)}</p>' if sub else ""
    return (f'<article class="card" data-block="{block}">{img}<div class="cb">{d_html}<h3>{e(title)}</h3>{sub_html}</div>'
            f'<template>{detail}</template></article>')

def dl(rows): return "<dl>"+"".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a,b in rows if b)+"</dl>"

def news_cards(t, lang, limit=None):
    out=[]
    items = NEWS[:limit] if limit else NEWS
    for d,i,ja,en in items:
        title = ja if lang=="ja" else en
        url = f"{ORIG}/information/{i}" if i else f"{ORIG}/category/information/"
        detail = (f'<span class="d">{d}</span><h2>{e(title)}</h2>'
                  f'<a class="btn solid" href="{url}" target="_blank" rel="noopener">{e(t["open_orig"])}</a>')
        out.append(card("news", d, title, "", detail, "news", False))
    return "".join(out)

def disc_cards(t, lang):
    out=[]
    for title,d,lab,no,pr in ALBUMS:
        rows=[(t["rel"],d),(t["label"],lab),(t["cat"],no),(t["price"],"¥"+pr)]
        detail=f'<span class="d">{d}</span><h2>{e(title)}</h2>{dl(rows)}<p style="color:var(--mute);font-size:.8rem">{e(t["tax_note"])}</p>'
        out.append(card("disc", d, title, "", detail))
    return "".join(out)

def book_cards(t, lang):
    out=[]
    for title,a,b in BOOKS:
        def pub(x): return x if lang=="ja" else PUB_EN.get(x,x)
        rows=[(t["first"],f"{a[0]}　{pub(a[1])}　¥{a[2]}")]
        if b: rows.append((t["paper"],f"{b[0]}　{pub(b[1])}　¥{b[2]}"))
        detail=f'<span class="d">{a[0][:4]}</span><h2>{e(title)}</h2>{dl(rows)}<p style="color:var(--mute);font-size:.8rem">{e(t["tax_note"])}</p>'
        out.append(card("book", a[0], title, "", detail))
    return "".join(out)

def era_cards(t, lang):
    out=[]
    for k,(ja,en,jab,enb) in enumerate([(a,b,c,d) for a,b,c,d in ERAS]):
        label = ja if lang=="ja" else en
        bl = jab if lang=="ja" else enb
        first = bl[0].split("　",1)[-1] if lang=="ja" else bl[0].split("　",1)[-1]
        detail=f'<span class="d">{e(label)}</span><h2>{e(label)}</h2><ul>'+"".join(f"<li>{e(x)}</li>" for x in bl)+f'</ul><p style="color:var(--mute);font-size:.8rem">{e(t["full_chrono"])}</p><a class="btn" href="{ORIG}/profile/" target="_blank" rel="noopener">{e(t["orig_site"])}</a>'
        out.append(card("era", "", label, first, detail))
    return "".join(out).replace('<span class="d"></span>','')

def link_cards(t):
    out=[]
    for name,url in LINKS:
        if url:
            out.append(f'<a class="card" href="{e(url)}" target="_blank" rel="noopener"><div class="cb"><h3>{e(name)}</h3><p class="sub">{e(url)}</p></div></a>')
        else:
            out.append(f'<div class="card" style="cursor:default"><div class="cb"><h3>{e(name)}</h3><p class="sub">{"リンク先未設定" if t["lang"]=="ja" else "No link on the current site"}</p></div></div>')
    return "".join(out)

def url_for(lang, page, root):
    # root = relative path to site root
    return f'{root}{lang}/{page+"/" if page else ""}'

def shell(lang, page, title, desc, body, root):
    t=T[lang]; other="en" if lang=="ja" else "ja"
    depth_root = root
    nav=[]
    for p in PAGES[1:]:
        cur=' aria-current="page"' if p==page else ""
        nav.append(f'<li><a href="{url_for(lang,p,root)}"{cur}>{e(t["nav"][p])}</a></li>')
    nav_html="".join(nav)
    sw=f'<div class="lang" role="group" aria-label="Language"><a href="{url_for("ja",page,root)}" lang="ja"{" aria-current=\"true\"" if lang=="ja" else ""}>JP</a><a href="{url_for("en",page,root)}" lang="en"{" aria-current=\"true\"" if lang=="en" else ""}>EN</a></div>'
    foot_links="".join(f'<li><a href="{url_for(lang,p,root)}">{e(t["nav"][p])}</a></li>' for p in PAGES[1:])
    alt_ja=f'<link rel="alternate" hreflang="ja" href="{url_for("ja",page,root)}">'
    alt_en=f'<link rel="alternate" hreflang="en" href="{url_for("en",page,root)}">'
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex,nofollow">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
{alt_ja}{alt_en}
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='14' fill='%234f6470'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{root}assets/style.css?v={V}">
</head>
<body>
<header class="nav"><div class="wrap">
<a class="logo" href="{url_for(lang,"",root)}" aria-label="{e(t["home"])}">{e(t["name"])}<small>{t["sub"]}</small></a>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false"><span></span></button>
<ul class="menu">{nav_html}<li><a class="cta" href="{ORIG}/" target="_blank" rel="noopener">{e(t["cta"])}</a></li><li>{sw}</li></ul>
</div></header>
<main>{body}</main>
<footer><div class="wrap">
<div class="f-top"><ul>{foot_links}</ul><p class="f-note">{e(t["sample_note"])}</p></div>
<div class="f-bot"><span>{t["orig_copy"]}</span>
<span class="credit">Website designed by <a href="{t["credit_url"]}" target="_blank" rel="noopener">Silver Fox Production ATL, Inc.</a></span></div>
</div></footer>
<script src="{root}assets/app.js?v={V}" defer></script>
</body></html>'''

def title_block(t, page):
    en_label, label, desc = t["page"][page]
    p=f"<p>{e(desc)}</p>" if desc else ""
    return f'<div class="page-title"><div class="wrap"><h1><small>{en_label}</small>{e(label)}</h1>{p}</div></div>'

def sec(inner, cls="blk"): return f'<section class="{cls}"><div class="wrap">{inner}</div></section>'

def build_home(lang):
    t=T[lang]; root="../"
    r=lambda p: url_for(lang,p,root)
    hero=f'''<section class="hero"><div class="wrap"><div>
<span class="tag">{t["sample_tag"]}</span>
<h1>{e(t["name"])}<em>{t["sub"]}</em></h1>
<p>{e(t["tagline"])}</p>
<div class="btns"><a class="btn solid" href="{r("information")}">{e(t["hero_btn1"])}</a><a class="btn" href="{r("profile")}">{e(t["hero_btn2"])}</a></div>
</div>{ph("PHOTO")}</div></section>'''
    def head(key,page,en):
        return f'<div class="sh"><h2><small>{en}</small>{e(t[key])}</h2><a class="more" href="{r(page)}">{e(t["more"])}</a></div>'
    news=sec(head("s_news","information","NEWS")+f'<div class="grid g-news compact">{news_cards(t,lang,5)}</div>')
    prof=sec(head("s_prof","profile","PROFILE")+f'<div class="grid g-era">{era_cards(t,lang)}</div>')
    arts=disc_cards(t,lang).split("</article>")[:-1]
    disc=sec(head("s_disc","discography","DISCOGRAPHY")+'<div class="grid g-disc">'+"".join(a+"</article>" for a in arts[:4])+'</div>')
    barts=book_cards(t,lang).split("</article>")[:-1]
    book=sec(head("s_book","books","BOOKS")+'<div class="grid g-book">'+"".join(a+"</article>" for a in barts[:4])+'</div>')
    title=f'{t["name"]} {t["sub"]} | Design Proposal'
    return shell(lang,"",title,t["desc"],hero+news+prof+disc+book,root)

def build_page(lang,page):
    t=T[lang]; root="../../"
    tb=title_block(t,page)
    if page=="information": inner=f'<div class="grid g-news">{news_cards(t,lang)}</div>'
    elif page=="profile":
        a,b,c,d,f,g=t["profile_basic"]
        basic=f'<div class="note-box" style="margin-bottom:{28}px">{dl([(a,b),(c,d),(f,g)])}</div>'
        inner=basic+f'<div class="grid g-era">{era_cards(t,lang)}</div>'
    elif page=="discography": inner=f'<div class="grid g-disc">{disc_cards(t,lang)}</div>'
    elif page=="books": inner=f'<div class="grid g-book">{book_cards(t,lang)}</div>'
    elif page=="photos": inner=f'<div class="note-box">{e(t["photos_msg"])}</div>'
    elif page=="fanclub": inner=f'<div class="note-box"><h3 style="margin:0 0 6px;font-weight:400">{e(t["fan_title"])}</h3>{e(t["fan_body"])}</div>'
    elif page=="links": inner=f'<div class="grid g-link">{link_cards(t)}</div>'
    elif page=="mail-magazine":
        inner=(f'<div class="note-box"><p style="margin-top:0">{e(t["mm_body"])}</p><div class="btns">'
               f'<a class="btn solid" href="{ORIG}/information/8785" target="_blank" rel="noopener">{e(t["mm_btn1"])}</a>'
               f'<a class="btn" href="{ORIG}/mail_magazine/registration_release/280" target="_blank" rel="noopener">{e(t["mm_btn2"])}</a></div></div>')
    label=t["page"][page][1]
    title=f'{label} | {t["name"]} {t["sub"]}'
    return shell(lang,page,title,f'{label}. {t["desc"]}',tb+sec(inner,"blk"),root)

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path,"w",encoding="utf-8").write(s)

for lang in ("ja","en"):
    write(os.path.join(OUT,lang,"index.html"), build_home(lang))
    for p in PAGES[1:]:
        write(os.path.join(OUT,lang,p,"index.html"), build_page(lang,p))

write(os.path.join(OUT,"index.html"), '''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Naoto Kine | Design Proposal</title>
<script>var l=(navigator.language||"ja").toLowerCase();location.replace(l.indexOf("ja")===0?"ja/":"en/")</script>
<noscript><meta http-equiv="refresh" content="0;url=ja/"></noscript></head>
<body style="font-family:sans-serif;padding:40px"><p><a href="ja/">日本語</a> / <a href="en/">English</a></p></body></html>''')
write(os.path.join(OUT,"robots.txt"),"User-agent: *\nDisallow: /\n")
write(os.path.join(OUT,".nojekyll"),"")
write(os.path.join(OUT,"README.md"),"""# Naoto Kine site, design proposal sample

Design proposal sample by Silver Fox Production ATL, Inc. This is not the official site.
Photos are placeholders. Text is based on the current official site (kinenaoto.com).

- Design codes: D04 Minimal / Clean, BG3 Ivory, CP5 Muted, T01 + T04, A01 Subtle, H04, L02, S02, C02/C04, K01, G01, M03
- Languages: Japanese (/ja/) and English (/en/)
- Pages: Home, News, Profile, Discography, Books, Photos, Fan Club, Links, Newsletter
- noindex is set on every page (proposal only)

## Update
Edit data in build.py, then run python3 build.py. Bump V in build.py to bust CSS/JS caches.

## Publish
GitHub Pages is deployed by the workflow in .github/workflows/pages.yml.
""")
print("built")
