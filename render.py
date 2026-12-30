#!/usr/bin/env python3
"""
蒔恩官網發布腳本 —— 從 site-src/ 的模板產生測試站與正式站

    python3 render.py             只更新測試站（repo 根目錄）
    python3 render.py --publish   連正式站一起更新（sheand-kol/dist/）

測試站 → https://tsiyochen.github.io/daana_test/   有「這是測試站」橫條
正式站 → https://sheandclinic.com/                 無橫條

兩邊同一份模板，不會不同步。
"""
import pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "site-src"
KOL = ROOT / "sheand-kol"
DIST = KOL / "dist"
IMAGES = KOL / "images"

PUBLISH = "--publish" in sys.argv

# 挑醫師照用的對照模式：測試站把醫師區排成兩排，讓本人上下比。
# True = 第一排 site-src/docs.html、第二排 site-src/docs-2.html，
#        同時擋下 --publish，免得對照版誤推到正式站。
# 2026-12-09 用過一次，選了第二組，已收回一排。要再用的話得先建
# site-src/docs-2.html（檔案已刪），圖另外存成 doc-*-2.webp。
DOCS_COMPARE = False

if PUBLISH and DOCS_COMPARE:
    sys.exit("DOCS_COMPARE 還開著（醫師區是兩排的對照版），不可以推正式站。\n"
             "選定照片、把 DOCS_COMPARE 改成 False 之後再 --publish。")

# ── 上線開關 ────────────────────────────────────────────
# 蘊膚計畫頁是否已對外。False 時正式站會：
#   1. 導航列不顯示「蘊膚計畫」（顯示但點不動會讓人以為網站壞了）
#   2. 不輸出 dist/cultivation/
# 測試站不受影響，隨時可以繼續檢視該頁。
# 該頁定稿後把這裡改成 True，跑 python3 render.py --publish 即可。
CULTIVATION_LIVE = True

# 療程頁（/treatments/*）是否已對外。False 時正式站完全不產出它們，
# sitemap 也不會列。測試站不受影響，隨時看得到。
#
# 為什麼需要這個開關：--publish 是全站重建，不是只推你改的那頁。
# 沒有它的話，療程頁還在補照片與文案的期間，首頁或蘊膚頁的任何更動
# 都推不上去——除非連同「待補」字樣與暫代圖一起上線。
# 三頁都定稿後改成 True，跑一次 --publish 即可。
TREATMENTS_LIVE = False

# 開幕邀請卡。活動頁，不進導覽列，只靠 LINE 傳連結。
# 文案與 Google 表單都確認好之後再改成 True，跑 render.py --publish。
OPENING_LIVE = False

# 2026-12-08：活動（12/06）已結束，整張邀請卡下架。
# True = 兩站都不產出這一頁、不複製 invite- 開頭的圖、不產行事曆檔。
# 要復活：改成 False，OPENING_LIVE 視情況設定，跑 render.py。
# 模板 site-src/opening.tpl.html 與圖片 sheand-kol/images/invite-*.jpg 都還在。
OPENING_RETIRED = True

# 開幕活動的時間。這裡是行事曆檔與頁面上 Google 日曆連結「唯一的」來源。
# 改日期：改這三行，模板裡印出來的中文日期也要一起改 ——
# 下面的檢查會比對兩邊，只改一邊的話 render 會直接中止。
OPENING = dict(
    date_cn   = "2026.12.06",         # 模板上印的樣子，純粹用來比對有沒有改漏
    start_utc = "20261206T093000Z",   # 台北 17:30 進場（台灣沒有日光節約，固定 +8）
    end_utc   = "20261206T120000Z",   # 台北 20:00 散場
)

sys.path.insert(0, str(ROOT / "site-src"))
from treatments import TREATMENTS          # noqa: E402

# ── 頁面定義 ────────────────────────────────────────────
# tpl        site-src 底下的模板
# test_out   測試站輸出路徑（相對 repo 根目錄）
# prod_out   正式站輸出路徑（相對 dist/）
PAGES = [
    # srcs：決定這一頁內容的檔案，sitemap 的 lastmod 取它們最後一次 commit
    # 的日期。沒有 srcs 就當成只有 tpl 自己。
    dict(tpl="home.tpl.html",        route="",              # 首頁
         srcs=["home.tpl.html", "docs.html"]),
    dict(tpl="cultivation.tpl.html", route="cultivation/"),  # 蘊膚計畫
    dict(tpl="opening.tpl.html",     route="opening/"),      # 開幕邀請卡
    # 療程頁：一個療程一個檔，在 site-src/treatments/<slug>.py，
    # 版面共用 treatment.tpl.html。要新增療程就加一個檔並在該套件的
    # __init__.py 匯入，這裡不用動。
    # srcs 只列這一頁自己的檔加上共用的兩個，所以 sitemap 的 lastmod
    # 不會因為別的療程頁改動而跟著變。
    *[dict(tpl="treatment.tpl.html", route=f"treatments/{t['slug']}/", treatment=t,
           srcs=["treatment.tpl.html",
                 f"treatments/{t['slug'].replace('-', '_')}.py",
                 "treatments/_common.py"])
      for t in TREATMENTS],
]

if OPENING_RETIRED:
    PAGES = [p for p in PAGES if p["route"] != "opening/"]

# ── 路徑策略 ────────────────────────────────────────────
#  一律用相對路徑。GitHub Pages 的專案站在 /daana_test/ 底下，
#  正式站在根目錄，本機預覽又是另一個位置 —— 相對路徑三者皆通，
#  不需要為各環境設不同的 base。

# ── 模板裡的連結寫法 → 對應到哪一條 route ───────────────
LINKS = {
    "index.html": "",
    "treatments.html": "cultivation/",
    # 療程頁。首頁的療程卡本來就在首頁（深度 0），加不加都一樣；
    # 真正需要的是導覽列的下拉選單——它三頁共用，從 /cultivation/ 或
    # /treatments/rf/ 出發時要補上 ../ 才到得了。
    "treatments/hifu/": "treatments/hifu/",
    "treatments/rf/": "treatments/rf/",
    "treatments/skin-booster/": "treatments/skin-booster/",
}

# og:image 與 og:url 必須是絕對網址（LINE、FB 都不接受相對路徑）
BASEURL = {
    "test": "https://tsiyochen.github.io/daana_test/",
    "prod": "https://sheandclinic.com/",
}


def logo_svg():
    """模板的 CSS 依賴 .logo-svg 這個類名控制高度，插入時要補上"""
    svg = (IMAGES / "logo-primary.svg").read_text(encoding="utf-8").strip()
    return svg.replace(
        "<svg ",
        '<svg class="logo-svg" aria-label="蒔恩美學診所 SHE AND" ', 1)


def nav_treatments(env):
    """導覽列的「療程項目」。三個模板都只寫 {{NAV_TX}}，輸出什麼由這裡決定。

    測試站：下拉選單，點一下展開，直接進得了已經做好的療程頁。
    正式站而且 TREATMENTS_LIVE 還是 False：退回原本的單一連結，指向首頁
    的療程區塊——療程頁沒上線時把選單列出來就是三個死連結，和下面拆掉
    首頁療程卡連結是同一個理由。

    用 <details> 不寫 JS：hover 展開在手機上沒有對應的動作，點擊展開
    桌機手機都通，而且不需要處理點別處關閉。

    水光針沒放進選單——那一頁十個段落還掛著「待補」，點進去只有佔位文字。
    首頁的療程卡目前還連得過去（home.tpl.html 的三張卡），哪天要一起收，
    兩邊都要改。

    選單裡的 href 走 LINKS 改寫成相對路徑，所以這裡一律寫成從網站根目錄
    出發的寫法，不要自己加 ../。
    """
    if env == "prod" and not TREATMENTS_LIVE:
        return '<li><a href="index.html#treatments">療程項目</a></li>'
    return (
        '<li class="navtx"><details>\n'
        '        <summary>療程項目</summary>\n'
        '        <div class="submenu">\n'
        '          <a href="treatments/hifu/">海芙音波媚必提</a>\n'
        '          <a href="treatments/rf/">無雙電波</a>\n'
        '          <a href="index.html#treatments">全部療程</a>\n'
        '        </div>\n'
        '      </details></li>'
    )


def heading_svg(slug):
    """英文大標：從 Ivymode 轉出的向量路徑，用 currentColor 上色"""
    f = IMAGES.parent.parent / "images" / f"heading-{slug}.svg"
    if not f.exists():
        f = ROOT / "images" / f"heading-{slug}.svg"
    return f.read_text(encoding="utf-8").strip() if f.exists() else ""

def docs_html(name="docs.html"):
    """醫師卡片，來源是 site-src/docs.html（第二排是 docs-2.html）"""
    f = SRC / name
    return f.read_text(encoding="utf-8").strip() if f.exists() else ""


def docs_block():
    """醫師區整塊。

    DOCS_COMPARE 關著的時候，輸出跟以前一模一樣（一排、沒有標題）。
    打開的時候多排一列 docs-2.html，只為了讓本人在測試站上下對照兩組照片，
    選完就要關掉。開著的時候 --publish 會被擋下來，見下面的檢查。
    """
    row1 = f'<div class="docs reveal">\n      {docs_html()}\n    </div>'
    if not DOCS_COMPARE:
        return row1
    def label(t):
        return ('<p style="margin:28px 0 -24px;font-size:13px;letter-spacing:.1em;'
                f'color:#8CAAA0">{t}</p>')
    row2 = f'<div class="docs reveal">\n      {docs_html("docs-2.html")}\n    </div>'
    return (label("第一組") + "\n    " + row1 + "\n    "
            + label("第二組（檔名有 2 的）") + "\n    " + row2)


def ics_text(env):
    """開幕那場活動的行事曆檔。

    時間一律寫成 UTC（結尾那個 Z），這樣就不必在檔案裡附一整段時區定義，
    台灣沒有日光節約，換算永遠是 +8，不會有歧義。
    換行必須是 CRLF，這是 RFC 5545 的規定，不是排版偏好。
    """
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//SHE AND//opening//ZH-TW",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "BEGIN:VEVENT",
        # 固定值，不用 now()：每次 render 都要產出一模一樣的檔案，否則 git 會一直有變動
        "UID:opening-" + OPENING["start_utc"] + "@sheandclinic.com",
        "DTSTAMP:" + OPENING["start_utc"],
        "DTSTART:" + OPENING["start_utc"],
        "DTEND:" + OPENING["end_utc"],
        "SUMMARY:蒔恩美學診所 開幕邀請",
        "LOCATION:台北市大安區新生南路二段2號7樓",
        "DESCRIPTION:17:30 進場，18:00 開始。",
        "URL:" + BASEURL[env] + "opening/",
        "END:VEVENT",
        "END:VCALENDAR",
    ]
    return "\r\n".join(lines) + "\r\n"


def last_commit_date(rel_paths):
    """這些檔案最後一次被 commit 的日期（YYYY-MM-DD）。

    sitemap 的 lastmod 不能用建置時間：每次 --publish 都會變，等於跟
    Google 說「這頁又改了」，久了它就不信了。用 git 的 commit 日期才是
    內容真正動過的時間。拿不到 git（例如打包成壓縮檔）就回 None，
    lastmod 整個不輸出——這個欄位本來就是選用的。
    """
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--"] + list(rel_paths),
            cwd=ROOT, capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    d = out.stdout.strip()
    return d if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) else None


def sitemap_xml():
    """正式站的 sitemap。只列真的對外、而且允許收錄的頁。

    /experience/ 不列：robots.txt 擋著它，列進來會在 Search Console
    變成「已提交但被 robots.txt 封鎖」的警告。
    changefreq 與 priority 也不寫——Google 早就宣告不看這兩個欄位。
    """
    rows = []
    for p in PAGES:
        if p["route"] == "cultivation/" and not CULTIVATION_LIVE:
            continue
        if p["route"] == "opening/" and not OPENING_LIVE:
            continue
        if p["route"].startswith("treatments/") and not TREATMENTS_LIVE:
            continue
        srcs = [f"site-src/{f}" for f in p.get("srcs", [p["tpl"]])]
        d = last_commit_date(srcs)
        rows.append("  <url>\n"
                    f"    <loc>{BASEURL['prod']}{p['route']}</loc>\n"
                    + (f"    <lastmod>{d}</lastmod>\n" if d else "")
                    + "  </url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(rows) + "\n</urlset>\n")


def treatment_block(t):
    """把一筆療程資料展開成 {{T:...}} 的對照表"""
    idx = "\n".join(f'        <li><a href="#{a}">{z}</a></li>' for a, z in t["index"])
    # 答案可以是純文字（自動包成一段），也可以直接給 HTML
    # （小標、清單那種多段的答案）。開頭是 < 就當成後者。
    faq = "\n".join(
        '        <details><summary>%s</summary><div class="a">%s</div></details>'
        % (q, a if a.lstrip().startswith("<") else "<p>%s</p>" % a)
        for q, a in t["faq"]) or \
        '        <p class="todo">待補　請提供常見問題</p>'
    en = heading_svg(t["entitle"]) if t.get("entitle") else \
         f'<span class="en-fallback">{t["zh"]}</span>'
    return {"slug": t["slug"], "zh": t["zh"], "desc": t["desc"], "hero": t["hero"],
            "entitle": en, "index": idx, "sections": t["sections"], "faq": faq}


def render(tpl_text, env, depth=0, treatment=None):
    up = "../" * depth
    s = tpl_text
    if treatment:
        for k, v in treatment_block(treatment).items():
            s = s.replace("{{T:%s}}" % k, v)
    # {{CAREPIC}} 藏在 sections 裡面，所以要等上面那圈跑完才換得到。
    # 沒有照片的療程換成空字串，.steps 會靠 :has(figure) 自己收成單欄。
    pic = (treatment or {}).get("carepic")
    s = s.replace("{{CAREPIC}}",
                  ('\n        <figure><img src="{{IMG}}%s" alt="%s療程進行中" '
                   'loading="lazy"></figure>' % (pic, (treatment or {}).get("zh", ""))
                   ) if pic else "")
    s = s.replace("{{LOGO}}", logo_svg())
    # 要在底下的 LINKS 改寫之前插進去，選單裡的 href 才會跟著換算相對路徑
    s = s.replace("{{NAV_TX}}", nav_treatments(env))
    # DOCS 要先插入，它裡面也有 {{IMG}}；順序反了會留下沒換掉的佔位符
    s = s.replace("{{DOCS_BLOCK}}", docs_block())
    s = s.replace("{{IMG}}", up + "images/")
    s = s.replace("{{BASEURL}}", BASEURL[env])
    s = s.replace("{{EVENT_DATES}}", OPENING["start_utc"] + "/" + OPENING["end_utc"])
    s = re.sub(r"\{\{H:([a-z0-9-]+)\}\}", lambda m: heading_svg(m.group(1)), s)
    # 導覽連結改寫：換算成從目前頁面出發的相對路徑。
    # 錨點要保留——「療程項目」指向首頁的療程區塊，寫成
    # href="index.html#treatments"，改寫後必須還帶著 #treatments。
    for src, route in LINKS.items():
        s = re.sub(r'href="%s(#[^"]*)?"' % re.escape(src),
                   lambda m, r=route: 'href="%s%s"' % (
                       (up + r) or ("" if m.group(1) else "./"), m.group(1) or ""),
                   s)
    # 正式站拿掉測試橫條與 noindex
    if env == "prod":
        s = re.sub(r'<div class="testbar">.*?</div>\s*', "", s, flags=re.S)
        # 測試站要擋搜尋引擎：github.io 是公開的，被收錄會跟正式站搶同一批
        # 關鍵字。正式站反過來要被收錄，所以只有這裡把 noindex 拿掉。
        # 注意另一半在 sheand-kol/dist/robots.txt——只改 meta 沒有用，
        # robots.txt 的 Disallow 會讓 Google 連抓都不抓。
        s = re.sub(r'<meta name="robots" content="noindex,nofollow">\n?', "", s)
        if not CULTIVATION_LIVE:
            # 整個項目移除，而不是改成 #：點不動的項目比沒有更糟
            s = re.sub(r'\s*<li><a href="cultivation/"[^>]*>[^<]*</a></li>', "", s)
        if not TREATMENTS_LIVE:
            # 首頁的療程卡有三張連到療程頁。療程頁沒上線時把連結拆掉，
            # 卡片本身留著（它同時是設計稿的視覺主體，不能少）。
            # 每張卡在模板裡都是單獨一行，所以 .*? 不會跨行吃掉別張。
            s = re.sub(r'<a class="card" href="treatments/[^"]*">(.*?)</a>',
                       r'<div class="card">\1</div>', s)
    return s


def main():
    if not SRC.exists():
        sys.exit("找不到 site-src/")

    # 1. 建置 KOL 頁面。重建的是 dist/experience/ 與整個 preview/
    #    （preview/ 是 rmtree 之後重建，手動放進去的東西會不見），
    #    dist/ 的其他頁面不碰。
    #    這三頁同時也是 .github/workflows/rebuild.yml 每 15 分鐘從
    #    Google Sheet 重建的對象。本機與 CI（ubuntu-latest）的 Pillow
    #    壓出來的 WebP 位元組不同，所以這裡跑完一定會有假差異，提交
    #    下去也會被 Action 蓋回來。用 ./render.sh 跑會自動還原，
    #    見交接文件第二節。
    print("── 建置 KOL 頁面 ──")
    subprocess.run([sys.executable, "build.py"], cwd=KOL, check=True)

    # 2. 圖片：兩站都放在各自根目錄的 images/
    targets = [ROOT / "images"] + ([DIST / "images"] if PUBLISH else [])
    for dst_img in targets:
        dst_img.mkdir(parents=True, exist_ok=True)
        n = 0
        for f in IMAGES.iterdir():
            if f.suffix.lower() not in {".jpg", ".png", ".webp", ".svg", ".ico"}:
                continue
            # 下架的頁面，兩站都不要它的圖
            if OPENING_RETIRED and f.name.startswith("invite-"):
                continue
            # 未上線頁面專用的圖不要跟著進正式站
            if dst_img == DIST / "images" and (
                    (not CULTIVATION_LIVE and f.name.startswith("cult-"))
                    or (not OPENING_LIVE and f.name.startswith("invite-"))
                    # 療程頁專用的圖。hifu-/rf-before/after-*.webp 是真人
                    # 前後對比照，還沒定案要不要對外，正式站先不要有。
                    # 注意前綴是 hero-placeholder 不是 hero-，首頁的
                    # hero-home*.webp 不能被誤殺。
                    # rf- 也含 rf-hero.webp，一樣是療程頁專用。首頁療程卡
                    # 用的是 tx-rf.webp，前綴不同，不會被掃到。
                    or (not TREATMENTS_LIVE and f.name.startswith(
                        ("ba-", "hifu-", "rf-", "hero-placeholder")))):
                continue
            shutil.copy2(f, dst_img / f.name)
            n += 1
        print(f"── 複製 {n} 張圖片到 {dst_img.relative_to(ROOT)}/ ──")

    if PUBLISH:
        shutil.copy2(IMAGES / "favicon.ico", DIST / "favicon.ico")
        print("── 複製 favicon.ico 到 dist/ 根目錄（瀏覽器的隱含請求）──")

        # sitemap 只有正式站需要。測試站是 noindex，給了也沒有用。
        (DIST / "sitemap.xml").write_text(sitemap_xml(), encoding="utf-8")
        n = sitemap_xml().count("<url>")
        print(f"── 產生 dist/sitemap.xml（{n} 頁）──")

    # 3. 渲染各頁面
    print("\n── 渲染頁面 ──")
    for p in PAGES:
        tpl = (SRC / p["tpl"]).read_text(encoding="utf-8")
        rel = (p["route"] + "index.html") if p["route"] else "index.html"

        out_test = ROOT / rel
        out_test.parent.mkdir(parents=True, exist_ok=True)
        depth = p["route"].count("/")
        html_test = render(tpl, "test", depth, p.get("treatment"))
        if p["route"] == "opening/" and OPENING["date_cn"] not in html_test:
            sys.exit(f'opening.tpl.html 裡找不到 {OPENING["date_cn"]}。'
                     "邀請卡上的日期和行事曆檔對不起來了，兩邊要一起改。")
        out_test.write_text(html_test, encoding="utf-8")
        print(f"  測試站  /{p['route']:16} {out_test.stat().st_size/1024:6.0f} KB")

        if PUBLISH:
            if p["route"] == "cultivation/" and not CULTIVATION_LIVE:
                continue
            if p["route"] == "opening/" and not OPENING_LIVE:
                continue
            if p["route"].startswith("treatments/") and not TREATMENTS_LIVE:
                continue
            out_prod = DIST / rel
            out_prod.parent.mkdir(parents=True, exist_ok=True)
            out_prod.write_text(render(tpl, "prod", depth, p.get("treatment")), encoding="utf-8")
            print(f"  正式站  /{p['route']:16} {out_prod.stat().st_size/1024:6.0f} KB")

    # 3b. 行事曆檔。謝卡上的「加入行事曆」按鈕指向 opening/sheand-opening.ics。
    ics_targets = [] if OPENING_RETIRED else (
        [("test", ROOT)] + ([("prod", DIST)] if PUBLISH and OPENING_LIVE else []))
    for env, base in ics_targets:
        f = base / "opening" / "sheand-opening.ics"
        f.parent.mkdir(parents=True, exist_ok=True)
        # newline="" 才不會被 Python 改寫成平台換行，CRLF 必須原樣寫出去
        with f.open("w", encoding="utf-8", newline="") as fh:
            fh.write(ics_text(env))
        print(f"  行事曆  /{'opening/sheand-opening.ics':24} {env}")

    # 4. KOL 頁同步到測試站，路徑與正式站一致：/experience/
    src_exp = DIST / "experience" / "index.html"
    if src_exp.exists():
        html = src_exp.read_text(encoding="utf-8")
        # 它的 logo 連回首頁，測試站要帶上 base
        html_test = html.replace('href="/"', 'href="../"')
        out = ROOT / "experience" / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html_test, encoding="utf-8")
        print(f"  測試站  /experience/     {out.stat().st_size/1024:6.0f} KB")

    if not PUBLISH:
        print("\n  （只更新了測試站。確認無誤後跑 --publish 推正式站）")


if __name__ == "__main__":
    main()
