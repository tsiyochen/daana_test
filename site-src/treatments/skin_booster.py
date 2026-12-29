"""德瑪莎水光（/treatments/skin-booster/）的內容。

這個檔只有這一頁，改它不會動到其他療程頁。
版面在 site-src/treatment.tpl.html，共用片段在 _common.py——那兩個是
三頁共用的，要改之前先確認另外兩頁也要跟著變。
"""
from ._common import BA_AFTER, INDEX

DATA = dict(
        slug="skin-booster", zh="德瑪莎水光", entitle="t-skin-booster",
        hero="hero-placeholder.webp",
        desc="待補",
        index=INDEX,
        # 規格表只放療程參數（注射層次、針徑、間隔、次數）——這些是事實，
        # 不是哪一家的文案。敘述段落留空：使用者給的參考網址
        # tresure-clinic.com 是粹究美學診所的站，頁尾有版權標示，
        # 而且掛著他們自己醫師的審閱與仿單聲明，不能照抄。
        sections=BA_AFTER('    <section class="tsec reveal" id="overview">\n      <div class="en-title">{{H:overview}}</div>\n      <h2>療程介紹</h2>\n      <div class="body"><p class="todo">待補\u3000請提供文宣資料</p></div>\n    </section>\n\n    <section class="tsec tconcerns reveal" id="concerns">\n      <img src="{{IMG}}hero-placeholder.webp" alt="">\n      <div class="en-title">{{H:concerns}}</div>\n      <h2>適用需求與部位</h2>\n      <div class="tags"><span>乾燥缺水</span><span>毛孔粗大</span><span>膚色黯沉</span><span>細紋</span><span>彈性不足</span></div>\n    </section>\n\n    <section class="tsec reveal" id="spec">\n      <div class="en-title">{{H:spec}}</div>\n      <h2>規格與技術</h2>\n      <div class="body">\n        <p class="todo">以下只有療程參數，敘述性文案待補</p>\n        <table class="ttable">\n          <thead><tr><th>項目</th><th>內容</th></tr></thead>\n          <tbody>\n            <tr><td>儀器</td><td>DermaShine Pro（德瑪莎肌膚之光）</td></tr>\n            <tr><td>注射方式</td><td>多孔針座搭配真空負壓，由儀器定點定量推注</td></tr>\n            <tr><td>注射層次</td><td>真皮層，約 1.2–2 mm</td></tr>\n            <tr><td>針徑</td><td>34G</td></tr>\n            <tr><td>建議間隔</td><td>每次間隔 4–6 週</td></tr>\n            <tr><td>建議次數</td><td>3–6 次為一個完整療程</td></tr>\n            <tr><td>可搭配成分</td><td class="todo-cell">待診所確認實際提供的品項</td></tr>\n          </tbody>\n        </table>\n      </div>\n    </section>\n\n    <section class="tsec reveal" id="care">\n      <div class="en-title">{{H:care}}</div>\n      <h2>療程規劃與照護</h2>\n      <div class="steps">\n        <div class="step-list">\n          <div class="step"><div class="no">01</div><h4>醫師評估</h4></div>\n          <div class="step"><div class="no">02</div><h4>療程規劃</h4></div>\n          <div class="step"><div class="no">03</div><h4>施作與照護</h4></div>\n        </div>{{CAREPIC}}\n      </div>\n      <div class="care">\n        <div class="carecard">\n          <h4>BEFORE / 療程前</h4>\n          <div class="careitems">\n            <div><h5>術前評估與告知事項</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>施作前準備</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>不適合施作的情況</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n          </div>\n        </div>\n        <div class="carecard">\n          <h4>AFTER / 療程後</h4>\n          <div class="careitems">\n            <div><h5>常見反應與恢復</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>日常照護與注意事項</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>需要聯繫診所的狀況</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n          </div>\n        </div>\n      </div>\n    </section>'),
        faq=[],
    )
