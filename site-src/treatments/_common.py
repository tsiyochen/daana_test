"""三個療程頁共用的片段。

只放每一頁都會用到的東西。某一頁專屬的內容請寫在那一頁自己的檔案裡，
不要放這裡——放這裡就等於三頁共用，改一頁會動到另外兩頁。

排版慣例（2026-12-30 本人定案）：
「保濕 — 可加強保濕面膜或乳霜」這種「標籤＋說明」的句子用單破折號
「 — 」，前後各一個半形空格。原本三頁都寫成雙破折號「——」，那個在中文
排版裡是插入語與語氣轉折用的，當標籤分隔不對位。
內文裡真正的語氣轉折仍然維持「——」，沒有動——兩種用法要分清楚。
"""

def BA_AFTER(x, pics=None):
    """把前後對比接在各頁 sections 的最後面。

    pics 是 [(術前檔名, 術後檔名), ...]，沒給就用暫代圖。
    """
    return x.rstrip() + "\n\n" + BA(pics)


TODO = '<p class="todo">待補　請提供文宣資料</p>'

# index：左側索引，(錨點 id, 顯示文字)
INDEX = [('overview', '療程介紹'), ('concerns', '適用需求與部位'), ('spec', '規格與技術'), ('care', '療程規劃與照護'), ('beforeafter', '療程前後對比'), ('faq', '常見問題')]

def BA(pics=None):
    """前後對比區塊。

    pics 是 [(術前檔名, 術後檔名), ...]；沒給就用暫代圖，並標上「照片待補」。
    """
    pics = pics or [("ba-placeholder-before.webp", "ba-placeholder-after.webp")] * 2
    placeholder = pics[0][0].startswith("ba-placeholder")
    todo = '      <p class="todo">照片待補\u3000目前為暫代圖</p>\n' if placeholder else ""
    figs = "\n".join(
        '        <figure>\n'
        '          <img src="{{IMG}}' + b + '" alt="療程前" loading="lazy">\n'
        '          <img src="{{IMG}}' + a + '" alt="療程後" loading="lazy">\n'
        '          <figcaption><span>Before</span><span>After</span></figcaption>\n'
        '        </figure>'
        for b, a in pics)
    return ('    <section class="tsec reveal" id="beforeafter">\n'
            '      <div class="en-title">{{H:beforeafter}}</div>\n'
            '      <h2>療程前後對比</h2>\n'
            + todo +
            '      <div class="ba">\n' + figs + '\n'
            '      </div>\n'
            '    </section>')


SKELETON = '    <section class="tsec reveal" id="overview">\n      <div class="en-title">{{H:overview}}</div>\n      <h2>療程介紹</h2>\n      <div class="body"><p class="todo">待補\u3000請提供文宣資料</p></div>\n    </section>\n\n    <section class="tsec tconcerns reveal" id="concerns">\n      <img src="{{IMG}}hero-placeholder.webp" alt="">\n      <div class="en-title">{{H:concerns}}</div>\n      <h2>適用需求與部位</h2>\n      <div class="tags"><span>待補</span></div>\n    </section>\n\n    <section class="tsec reveal" id="spec">\n      <div class="en-title">{{H:spec}}</div>\n      <h2>規格與技術</h2>\n      <div class="body"><p class="todo">待補\u3000請提供文宣資料</p></div>\n    </section>\n\n    <section class="tsec reveal" id="care">\n      <div class="en-title">{{H:care}}</div>\n      <h2>療程規劃與照護</h2>\n      <div class="steps">\n        <div class="step-list">\n          <div class="step"><div class="no">01</div><h4>醫師評估</h4></div>\n          <div class="step"><div class="no">02</div><h4>療程規劃</h4></div>\n          <div class="step"><div class="no">03</div><h4>施作與照護</h4></div>\n        </div>{{CAREPIC}}\n      </div>\n      <div class="care">\n        <div class="carecard">\n          <h4>BEFORE / 療程前</h4>\n          <div class="careitems">\n            <div><h5>術前評估與告知事項</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>施作前準備</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>不適合施作的情況</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n          </div>\n        </div>\n        <div class="carecard">\n          <h4>AFTER / 療程後</h4>\n          <div class="careitems">\n            <div><h5>常見反應與恢復</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>日常照護與注意事項</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>需要聯繫診所的狀況</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n          </div>\n        </div>\n      </div>\n    </section>'
