"""無雙電波（/treatments/rf/）的內容。

這個檔只有這一頁，改它不會動到其他療程頁。
版面在 site-src/treatment.tpl.html，共用片段在 _common.py——那兩個是
三頁共用的，要改之前先確認另外兩頁也要跟著變。
"""
from ._common import BA_AFTER, INDEX

DATA = dict(
        slug="rf", zh="無雙電波", entitle="t-rf",
        hero="rf-hero.webp",
        desc="待補",
        index=INDEX,
        # 規格表只放儀器事實（能量模式、溫度、作用深度、施打方式）。
        # 參考來源 drxmedgroup.com.tw 是美上美皮膚科的站，不能照抄；
        # 該頁的「達鳳凰電波八成」「香奈兒等級」是比較性用語，
        # 廠商小鼠臨床數據（纖維隔膜厚度、脂肪小葉體積）是療效數據，
        # 兩類在醫療法 86 條下都不宜放，所以都沒收錄。
        sections=BA_AFTER('    <section class="tsec reveal" id="overview">\n      <div class="en-title">{{H:overview}}</div>\n      <h2>療程介紹</h2>\n      <div class="body"><p class="todo">待補\u3000請提供文宣資料</p></div>\n    </section>\n\n    <section class="tsec tconcerns reveal" id="concerns">\n      <img src="{{IMG}}hero-placeholder.webp" alt="">\n      <div class="en-title">{{H:concerns}}</div>\n      <h2>適用需求與部位</h2>\n      <div class="tags"><span>臉部鬆弛</span><span>下顎線</span><span>法令紋</span><span>毛孔粗大</span><span>眼周</span></div>\n    </section>\n\n    <section class="tsec reveal" id="spec">\n      <div class="en-title">{{H:spec}}</div>\n      <h2>規格與技術</h2>\n      <div class="body">\n        <p class="todo">以下只有儀器規格，敘述性文案待補</p>\n        <table class="ttable">\n          <thead><tr><th>項目</th><th>內容</th></tr></thead>\n          <tbody>\n            <tr><td>儀器</td><td>Density（衛福部登記名稱：婕禧丹瑟緹諾電波系統）</td></tr>\n            <tr><td>能量模式</td><td>單極與雙極，同一發內依序釋放</td></tr>\n            <tr><td>加熱溫度</td><td>55–65°C</td></tr>\n            <tr><td>施打方式</td><td>臉部轉印格線後定點施打，不採滑打</td></tr>\n            <tr><td>效果顯現</td><td>雙極的膚質改善術後即見；深層緊緻需 1–3 個月膠原增生</td></tr>\n            <tr><td>探頭</td><td class="todo-cell">待診所確認實際配置（臉部 HIGH／ALPHA、眼周、身體）</td></tr>\n            <tr><td>建議發數</td><td class="todo-cell">待診所確認分區發數方案</td></tr>\n          </tbody>\n        </table>\n        <table class="ttable">\n          <thead><tr><th>探頭</th><th>作用深度</th></tr></thead>\n          <tbody>\n            <tr><td>單極 HIGH</td><td>約 4.3 mm</td></tr>\n            <tr><td>單極 ALPHA</td><td>約 4.8 mm</td></tr>\n            <tr><td>雙極</td><td>約 1.0 mm</td></tr>\n          </tbody>\n        </table>\n      </div>\n    </section>\n\n    <section class="tsec reveal" id="care">\n      <div class="en-title">{{H:care}}</div>\n      <h2>療程規劃與照護</h2>\n      <div class="steps">\n        <div class="step-list">\n          <div class="step"><div class="no">01</div><h4>醫師評估</h4></div>\n          <div class="step"><div class="no">02</div><h4>療程規劃</h4></div>\n          <div class="step"><div class="no">03</div><h4>施作與照護</h4></div>\n        </div>{{CAREPIC}}\n      </div>\n      <div class="care">\n        <div class="carecard">\n          <h4>BEFORE / 療程前</h4>\n          <div class="careitems">\n            <div><h5>術前評估與告知事項</h5><p>面診時請告訴醫師：是否長期使用非類固醇消炎止痛藥（NSAIDs）或皮質類固醇；是否懷孕或哺乳；有沒有糖尿病、自體免疫疾病、紅斑性狼瘡或癲癇。這些狀況需要醫師個別評估後再決定。</p><p>治療部位有刺青，或體內有不可吸收的金屬埋線線材（例如黃金線），也請事先告知。若要施作眼周，而你有近視雷射或白內障手術病史，建議間隔六個月以上，並先經眼科醫師評估。</p></div>\n            <div><h5>施作前準備</h5><p>治療前會在臉部轉印定位格線，使用 95% 酒精；對酒精過敏請先告知，可以不轉印。眼周療程當天請不要配戴隱形眼鏡。</p><p>療程採定點施打、不滑打，過程中儀器會依探頭偵測到的表皮溫度自動噴灑冷媒降溫。</p></div>\n            <div><h5>不適合施作的情況</h5><p>以下情況不可施作：體內有電子式植入設備，例如電子耳、心臟去顫器、電子義眼；治療部位有刺青（該處也不能貼迴路貼片）；體內有不可吸收的金屬埋線線材，例如黃金線。</p><p>青光眼與視網膜剝離患者不建議進行眼周療程。</p></div>\n          </div>\n        </div>\n        <div class="carecard">\n          <h4>AFTER / 療程後</h4>\n          <div class="careitems">\n            <div><h5>常見反應與恢復</h5><p>治療後可能出現暫時性泛紅與熱感，多數在數小時內緩解；一週內可能有輕微水腫。</p><p>效果分兩段出現：雙極帶來的膚質與細紋改善，術後一到兩天至一週就看得到；單極刺激的膠原蛋白與彈性纖維，約在術後一到三個月陸續生成。</p></div>\n            <div><h5>日常照護與注意事項</h5><p>保濕 —— 治療後加強保濕，一週內避免使用刺激性保養品。</p><p>防曬 —— 使用廣效防曬產品，避免長時間曝曬陽光。</p><p>如果想記錄前後變化，術後拍照請比照術前的距離、角度與光線，這樣對照才有意義。</p></div>\n            <div><h5>需要聯繫診所的狀況</h5><p>施作部位出現水泡、持續加劇的疼痛，或泛紅腫脹超過預期時間未緩解，請聯繫診所。</p></div>\n          </div>\n        </div>\n      </div>\n    </section>'),
        faq=[],
    )
