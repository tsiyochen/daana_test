"""無雙電波（/treatments/rf/）的內容。

這個檔只有這一頁，改它不會動到其他療程頁。
版面在 site-src/treatment.tpl.html，共用片段在 _common.py——那兩個是
三頁共用的，要改之前先確認另外兩頁也要跟著變。

2026-12-30 改了三件事：

1. 機台照從「規格與技術」搬到「療程規劃與照護」（本人指示）。那一格原本
   是空的——rf 沒有 carepic，.steps 會靠 :has(figure) 收成單欄——機台照
   搬過來剛好補上。搬走之後規格段落不再需要 .tmachine 的兩欄版面，
   直接讓 .tsub 接在 h2 底下。機台照在這一格走的是模板裡的
   .steps figure.machine（contain、鎖 630:1142），不是 .steps figure img
   的 429/594 cover，後者會把主機底座和手握把裁掉。
   這裡刻意不用 {{CAREPIC}}：那個機制產出的 alt 固定是「…療程進行中」，
   而且沒有 figcaption，對機台照兩者都不對。

2. 原本頁面上有「療程前後對比」兩次——這個字面值裡自己寫了一段，外面又
   包了 _common.BA_AFTER()，各兩組，總共四組暫代圖。砍掉字面值裡那一段，
   留 BA_AFTER() 那一份。

3. 前後對比一組就好（本人指示）。BA() 預設兩組，所以 pics 要明寫。
   一組時模板的 .ba:not(:has(figure+figure)) 會讓它撐滿整欄。
"""
from ._common import BA_AFTER, INDEX

DATA = dict(
        slug="rf", zh="無雙電波", entitle="t-rf",
        hero="rf-hero.webp",
        desc='無雙電波 Density 同時使用單極與雙極兩種能量：單極作用於真皮網狀層刺激膠原蛋白新生，雙極改善表層膚質與細紋。三支探頭分別對應眼周、臉部與身體。',
        index=INDEX,
        # 規格表只放儀器事實（能量模式、溫度、作用深度、施打方式）。
        # 參考來源 drxmedgroup.com.tw 是美上美皮膚科的站，不能照抄；
        # 該頁的「達鳳凰電波八成」「香奈兒等級」是比較性用語，
        # 廠商小鼠臨床數據（纖維隔膜厚度、脂肪小葉體積）是療效數據，
        # 兩類在醫療法 86 條下都不宜放，所以都沒收錄。
        sections=BA_AFTER('    <section class="tsec reveal" id="overview">\n      <div class="en-title">{{H:overview}}</div>\n      <h2>療程介紹</h2>\n      <div class="body">\n        <p>無雙電波 Density 和多數電波儀器最大的不同，在於它同時使用單極與雙極兩種能量，而不是只靠單極。</p>\n        <p>單極走得深，作用在真皮網狀層，刺激膠原蛋白汰舊換新、彈性纖維重新生成，處理的是支撐力與輪廓線；雙極停留在表層，改善的是毛孔、細紋、保水度與膚色光澤。兩者在同一發裡依序釋放——每一發包含五個脈衝，前四個是單極，最後一個是雙極。</p>\n        <p>這個排列有個實際的好處：雙極把表層溫度鎖住，能量留在該去的深度、不往表面逸散，所以在同樣的治療深度下，體感比單純的單極電波溫和。儀器另外配有可調節的冷卻系統，偵測到表皮溫度偏高時會自動噴灑冷媒。</p>\n        <p>效果也因此分成兩段：雙極帶來的膚質與細紋改善，術後一到兩天就看得到；單極刺激的膠原蛋白需要時間，約在一到三個月之間陸續生成。</p>\n      </div>\n    </section>\n\n    <section class="tsec tconcerns reveal" id="concerns">\n      <img src="{{IMG}}hero-placeholder.webp" alt="">\n      <div class="en-title">{{H:concerns}}</div>\n      <h2>適用需求與部位</h2>\n      <div class="tags"><span>臉部鬆弛</span><span>下顎線</span><span>法令紋</span><span>毛孔粗大</span><span>眼周</span></div>\n    </section>\n\n    <section class="tsec reveal" id="spec">\n      <div class="en-title">{{H:spec}}</div>\n      <h2>規格與技術</h2>\n      <div class="body">\n        <div class="tsub" style="margin-top:0">\n          <h3>三支探頭，分別對應眼周、臉部與身體</h3>\n          <p><strong>愛神探頭</strong>最小，治療面積 0.5 × 0.5 公分，用於眼周——這個部位皮膚最薄、結構最細緻，探頭設計成不需下壓就能施打，處理的是眼周細紋與眼皮下垂。</p>\n          <p><strong>雅典娜探頭</strong>是臉部的主力，治療面積 2 × 2 公分，單次約 1,000 發。抬頭紋、蘋果肌、法令紋、木偶紋、嬰兒肥、雙下巴與頸紋，都在它的範圍內。</p>\n          <p><strong>宙斯探頭</strong>最大，5 × 3.2 公分的長方形設計，更貼合身體的曲線，用於身體皮膚鬆弛。</p>\n          <p>施作時醫師會依你要處理的部位選擇對應探頭，一次療程也可以合併使用。</p>\n        </div>\n        <table class="ttable tprobe">\n          <thead><tr><th>探頭</th><th>部位</th><th>治療面積</th><th>單次發數</th><th>主要處理</th></tr></thead>\n          <tbody>\n            <tr><td>愛神探頭</td><td>眼周</td><td>0.5 × 0.5 cm</td><td>600 發</td><td>眼周細紋、眼皮下垂</td></tr>\n            <tr><td>雅典娜探頭</td><td>臉部</td><td>2 × 2 cm</td><td>1,000 發</td><td>皺紋與細紋、刺激膠原蛋白與彈性蛋白</td></tr>\n            <tr><td>宙斯探頭</td><td>身體</td><td>5 × 3.2 cm</td><td>600 發</td><td>皮膚鬆弛</td></tr>\n          </tbody>\n        </table>\n        <table class="ttable">\n          <thead><tr><th>項目</th><th>內容</th></tr></thead>\n          <tbody>\n            <tr><td>儀器</td><td>Density（衛福部登記名稱：婕禧丹瑟緹諾電波系統）</td></tr>\n            <tr><td>能量模式</td><td>單極與雙極，同一發內依序釋放</td></tr>\n            <tr><td>加熱溫度</td><td>55–65°C</td></tr>\n            <tr><td>施打方式</td><td>臉部轉印格線後定點施打，不採滑打</td></tr>\n            <tr><td>效果顯現</td><td>雙極的膚質改善術後即見；深層緊緻需 1–3 個月膠原增生</td></tr>\n            <tr><td>探頭</td><td>愛神（眼周）、雅典娜（臉部）、宙斯（身體）</td></tr>\n            <tr><td>建議發數</td><td>眼周 600 發、臉部 1,000 發、身體 600 發</td></tr>\n          </tbody>\n        </table>\n        <table class="ttable">\n          <thead><tr><th>探頭</th><th>作用深度</th></tr></thead>\n          <tbody>\n            <tr><td>單極 HIGH</td><td>約 4.3 mm</td></tr>\n            <tr><td>單極 ALPHA</td><td>約 4.8 mm</td></tr>\n            <tr><td>雙極</td><td>約 1.0 mm</td></tr>\n          </tbody>\n        </table>\n        <p class="todo">臉部單極實際採 HIGH 或 ALPHA，待診所確認</p>\n      </div>\n    </section>\n\n    <section class="tsec reveal" id="care">\n      <div class="en-title">{{H:care}}</div>\n      <h2>療程規劃與照護</h2>\n      <div class="steps">\n        <div class="step-list">\n          <div class="step"><div class="no">01</div><h4>醫師評估</h4></div>\n          <div class="step"><div class="no">02</div><h4>療程規劃</h4></div>\n          <div class="step"><div class="no">03</div><h4>施作與照護</h4></div>\n        </div>\n        <figure class="machine">\n          <img src="{{IMG}}tx-rf.webp" alt="無雙電波 Density 主機與手握把" loading="lazy">\n          <figcaption>Density 主機</figcaption>\n        </figure>\n      </div>\n      <div class="care">\n        <div class="carecard">\n          <h4>BEFORE / 療程前</h4>\n          <div class="careitems">\n            <div><h5>術前評估與告知事項</h5><p>面診時請告訴醫師：是否長期使用非類固醇消炎止痛藥（NSAIDs）或皮質類固醇；是否懷孕或哺乳；有沒有糖尿病、自體免疫疾病、紅斑性狼瘡或癲癇。這些狀況需要醫師個別評估後再決定。</p><p>治療部位有刺青，或體內有不可吸收的金屬埋線線材（例如黃金線），也請事先告知。若要施作眼周，而你有近視雷射或白內障手術病史，建議間隔六個月以上，並先經眼科醫師評估。</p></div>\n            <div><h5>施作前準備</h5><p>治療前會在臉部轉印定位格線，使用 95% 酒精；對酒精過敏請先告知，可以不轉印。眼周療程當天請不要配戴隱形眼鏡。</p><p>療程採定點施打、不滑打，過程中儀器會依探頭偵測到的表皮溫度自動噴灑冷媒降溫。</p></div>\n            <div><h5>不適合施作的情況</h5><p>以下情況不可施作：體內有電子式植入設備，例如電子耳、心臟去顫器、電子義眼；治療部位有刺青（該處也不能貼迴路貼片）；體內有不可吸收的金屬埋線線材，例如黃金線。</p><p>青光眼與視網膜剝離患者不建議進行眼周療程。</p></div>\n          </div>\n        </div>\n        <div class="carecard">\n          <h4>AFTER / 療程後</h4>\n          <div class="careitems">\n            <div><h5>常見反應與恢復</h5><p>治療後可能出現暫時性泛紅與熱感，多數在數小時內緩解；一週內可能有輕微水腫。</p><p>效果分兩段出現：雙極帶來的膚質與細紋改善，術後一到兩天至一週就看得到；單極刺激的膠原蛋白與彈性纖維，約在術後一到三個月陸續生成。</p></div>\n            <div><h5>日常照護與注意事項</h5><p>保濕 —— 治療後加強保濕，一週內避免使用刺激性保養品。</p><p>防曬 —— 使用廣效防曬產品，避免長時間曝曬陽光。</p><p>如果想記錄前後變化，術後拍照請比照術前的距離、角度與光線，這樣對照才有意義。</p></div>\n            <div><h5>需要聯繫診所的狀況</h5><p>施作部位出現水泡、持續加劇的疼痛，或泛紅腫脹超過預期時間未緩解，請聯繫診所。</p></div>\n          </div>\n        </div>\n      </div>\n    </section>',
                      # 前後對比一組就好（2026-12-30 本人指示）。
                      # BA() 預設是兩組，所以這裡要明寫。
                      pics=[("ba-placeholder-before.webp",
                             "ba-placeholder-after.webp")]),
        faq=[
            ('無雙電波可以維持多久？',
             '<p class="lead">一次完整療程大約可以維持十二個月或更久。</p><p>實際狀況因人而異，作息、防曬與生活習慣都會影響維持的時間。單極刺激的膠原蛋白需要時間生成，約在術後一到三個月之間陸續出現，不是打完當下就到位。</p>'),
            ('做完需要恢復期嗎？',
             '<p class="lead">這是非侵入式療程，沒有傷口，幾乎不需要恢復期，做完可以直接回到日常。</p><p>少數人會出現泛紅、熱感或輕微腫癢，通常一週內緩解。如果泛紅腫脹超過預期時間未退，或出現水泡與持續加劇的疼痛，請與診所聯繫。</p>'),
            ('會很痛嗎？',
             '<p class="lead">痛感因人而異，但無雙在設計上做了兩件事來降低不適。</p><p>每一發以雙極脈衝收尾，把表層溫度鎖住，能量留在該去的深度而不往表面逸散；儀器另有可調節的冷卻系統，偵測到表皮溫度偏高時會自動噴灑冷媒。治療中醫師也會依你的回饋調整能量。</p><p>要提醒的是，為了讓冷卻確實發揮作用，這項療程不建議事先敷麻膏或使用睡眠麻醉。</p>'),
            ('可以和其他療程一起做嗎？',
             '<p class="lead">可以，由醫師評估後安排。</p><p>一般的原則是非侵入式的電波、音波先做，針劑類的侵入式療程之後再進行。複合式的安排要看你的膚況與需求，面診時可以一起討論。</p>'),
            ('眼周也可以做嗎？',
             '<p class="lead">可以，有專門的眼周探頭（愛神探頭），治療面積比臉部探頭小得多，設計上不需下壓。</p><p>眼周療程當天請不要配戴隱形眼鏡。如果你有近視雷射或白內障手術病史，建議間隔六個月以上，並先經眼科醫師評估。青光眼與視網膜剝離患者不建議施作眼周療程。</p>'),
        ],
    )
