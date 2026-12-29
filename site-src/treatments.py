"""療程頁的內容。版面共用 site-src/treatment.tpl.html，這裡只放每一頁不同的部分。

新增一個療程：
  1. 這裡加一筆，slug 用通用詞（hifu / rf / skin-booster），不要用儀器商品名
     —— 交接文件第八節，儀器品名是註冊商標
  2. site-src/make_headings.py 的 HEADINGS 加一條 "t-<slug>"，跑一次產出 SVG
  3. render.py 會自動把 TREATMENTS 的每一筆render成一頁，不用另外登記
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

TREATMENTS = [
    dict(
        slug="hifu", zh="海芙音波媚必提", entitle="t-hifu",
        hero="hifu-hero.webp",
        carepic="hifu-care.webp",   # 療程規劃段右側的照片（設計稿 1212:1532）
        desc="媚必提音波拉皮 Ultraformer MPT 是海芙音波系列中最新推出的旗艦級儀器，透過革命性的「微脈衝技術」，能在更短的時間內達到更佳的緊緻提拉效果。",
        index=INDEX,
        sections=BA_AFTER('    <section class="tsec reveal" id="overview">\n      <div class="en-title">{{H:overview}}</div>\n      <h2>療程介紹</h2>\n      <div class="body">\n        <p>媚必提音波拉皮 Ultraformer MPT 是海芙音波系列中最新推出的旗艦級儀器，透過革命性的「微脈衝技術」(Micro-Pulsed Technology)，能在更短的時間內達到更佳的緊緻提拉效果，可說是目前市場上最先進的音波拉提儀器之一。</p>\n        <p>不同於傳統海芙音波的標準模式，媚必提獨家的 MP 微脈衝模式能將每條熱能線再細分為 417 個精準熱凝結點，並以連續高速輸出的方式，大幅提高治療效率。加上 10 種探頭共 20 款組合模式，能夠全方位深入治療不同深度和部位，讓拉提效果無遺漏死角。</p>\n        <p>這個嶄新的治療概念，就宛如在肌膚下埋設穩固的「鋼索」，使熱能線能將 65-75°C 的高溫準確送達目標。不僅能立即收縮肌膚，更能長期刺激膠原蛋白重生，為你打造緊實的年輕輪廓。</p>\n      </div>\n    </section>\n\n    <section class="tsec tconcerns reveal" id="concerns">\n      <img src="{{IMG}}hifu-concerns.webp" alt="">\n      <div class="en-title">{{H:concerns}}</div>\n      <h2>適用需求與部位</h2>\n      <div class="tags">\n        <span>眼周細紋</span><span>法令紋</span><span>雙下巴</span><span>頸部鬆弛</span><span>雕塑線條</span>\n      </div>\n    </section>\n\n    <section class="tsec reveal" id="spec">\n      <div class="en-title">{{H:spec}}</div>\n      <h2>規格與技術</h2>\n      <table class="ttable">\n        <thead><tr><th>比較項目</th><th>海芙音波媚必提第四代</th><th>海芙音波第三代</th></tr></thead>\n        <tbody>\n          <tr><td>治療原理</td><td>MPT 技術使熱能更密集，分層疊加產生容積式加熱效果</td><td>透過聚焦 TCP 熱凝固點產生熱能</td></tr>\n          <tr><td>治療模式</td><td>標準模式、連續聚焦模式（MP 模式）</td><td>標準模式</td></tr>\n          <tr><td>探頭數量</td><td>10 種（7 種標準 + 3 種圓周探頭）</td><td>7 種標準探頭</td></tr>\n          <tr><td>擊發方式</td><td>雙向擊發，治療速度提升 2.5 倍</td><td>單向擊發</td></tr>\n          <tr><td>痛感程度</td><td>近乎無痛</td><td>輕微刺痛</td></tr>\n          <tr><td>維持時間</td><td>約 12-18 個月</td><td>約 12 個月</td></tr>\n          <tr><td>HIFU 導入功能</td><td>有</td><td>無</td></tr>\n        </tbody>\n      </table>\n      <p class="after">第四代的最大亮點在於 360 度零死角完全覆蓋治療，相比第三代的直線點陣模式，能夠更全面地處理治療區域。特別是新增的 3 種圓周探頭，能夠精準貼合肌膚弧度，達到更精細的治療效果。</p>\n\n      <div class="tsub">\n        <h3>「海芙音波 媚必提第四代」 探頭功能</h3>\n        <p>傳統音波探頭大多只能單點發熱，無法靈活應對不同部位的膚況與輪廓曲線，而媚必提第四代則搭載了 10 款探頭、20 種模式，無論是臉部輪廓、眼周細紋，或是大腿與腹部的肌膚鬆弛，都能量身打造最合適的拉提策略。</p>\n        <p>例如，有些顧客希望改善「雙下巴」，同時又不想錯過「眼周細紋撫平」的效果，在過去可能需要分別施作兩種療程。但第四代媚必提可透過 1.5mm 與 4.5mm 探頭的組合，一次完成表層緊緻與深層拉提，療程時間縮短，效果更全面。</p>\n      </div>\n      <table class="ttable">\n        <thead><tr><th>埋頭深度</th><th>功能說明</th><th>功能簡述</th></tr></thead>\n        <tbody>\n          <tr><td>1.5 mm</td><td>眼周、嘴角、頸紋</td><td>改善細紋、促進表層膠原蛋白新生</td></tr>\n          <tr><td>2.0 mm</td><td>前額、法令紋</td><td>表皮下層緊實</td></tr>\n          <tr><td>3.0 mm</td><td>臉頰、下巴</td><td>中層膠原蛋白增生、提升輪廓線清晰度</td></tr>\n          <tr><td>4.5 mm</td><td>下顎線、雙下巴、頸部</td><td>深層筋膜層拉提</td></tr>\n          <tr><td>6.0 mm</td><td>手臂、腰部</td><td>軟組織緊實</td></tr>\n          <tr><td>9.0 mm</td><td>腹部、大腿</td><td>深層緊膚、改善橘皮紋</td></tr>\n          <tr><td>13.0 mm</td><td>大腿後側、臀部</td><td>雕塑體態、減少脂肪堆積</td></tr>\n        </tbody>\n      </table>\n    </section>\n\n    <!-- 設計稿這一段整段是佔位（大標大標／內文內文）。\n         內容改用舊站 daesthetic.com.tw/ultraformer/ 的「探頭組合比較」段落，是診所自己的文案。 -->\n    <section class="tsec reveal" id="spec2">\n      <div class="en-title">{{H:spec}}</div>\n      <h2>規格與技術</h2>\n      <div class="tmachine">\n        <div class="tsub" style="margin-top:0">\n        <h3>海芙音波媚必提第四代探頭組合比較</h3>\n        <p>第四代海芙音波媚必提除了微脈衝技術之外，媚必提的探頭規格也是過去海芙音波系列所沒有的多元組合。首先，媚必提一次就集結了 7 層深度的標準探頭 (1.5mm-9.0mm)，不像其他電音波設備需要頻繁更換探頭纜線。</p>\n        <p>而最令人矚目的莫過於新增的 3 種圓周筆狀探頭 Ultrabooster Handpiece (1.5/3.0/4.5mm)，能夠補足標準棒狀探頭無法到達的區域與死角。特別是 1.5mm 的淺層探頭，能對真皮層做立體式容積加熱，對細紋、皺紋、膚色等問題都有一針見血的改善效果。</p>\n        </div>\n        <figure>\n          <img src="{{IMG}}tx-ultraformer.webp" alt="海芙音波媚必提 ULTRAFORMER MPT 主機與兩支手握把" loading="lazy">\n          <figcaption>ULTRAFORMER MPT 主機</figcaption>\n        </figure>\n      </div>\n      <table class="ttable">\n        <thead><tr><th>探頭種類</th><th>標準探頭 Ultra F Handpiece</th><th>圓周探頭 Ultrabooster Handpiece</th></tr></thead>\n        <tbody>\n          <tr><td>治療深度</td><td>1.5mm、2.0mm、3.0mm、4.5mm、6.0mm、9.0mm、10.5mm、13.0mm</td><td>1.5mm、2.0mm、3.0mm、4.5mm</td></tr>\n          <tr><td>應用特色</td><td>全面性治療各層膚質</td><td>精準補足死角與細部位</td></tr>\n        </tbody>\n      </table>\n      <p class="after">此外，除了加熱肌膚組織外，媚必提還開創了「DSB 導入精華」的功能，可以搭配圓周探頭將營養液滲透至真皮層，達到保濕美白的雙重照護。</p>\n    </section>\n\n    <section class="tsec reveal" id="care">\n      <div class="en-title">{{H:care}}</div>\n      <h2>療程規劃與照護</h2>\n      <div class="steps">\n        <div class="step-list">\n          <div class="step"><div class="no">01</div><h4>醫師評估</h4></div>\n          <div class="step"><div class="no">02</div><h4>療程規劃</h4></div>\n          <div class="step"><div class="no">03</div><h4>施作與照護</h4></div>\n        </div>{{CAREPIC}}\n      </div>\n      <div class="care">\n        <div class="carecard">\n          <h4>BEFORE / 療程前</h4>\n          <div class="careitems">\n            <div><h5>術前評估與告知事項</h5><p>面診時請主動告訴醫師：是否正在服用抗凝血藥物、有沒有凝血功能障礙；有沒有糖尿病、癲癇、心臟病或自體免疫疾病；治療部位有沒有單純皰疹或其他皮膚疾病；是否容易留下增生性疤痕；對局部麻醉藥膏有沒有過敏。</p><p>治療部位曾經施打過填充物，或體內有金屬支架、電子植入物，也請如實告知。這些狀況不一定不能做，但醫師需要據此調整深度與參數，或先安排進一步評估。未滿 18 歲須由監護人陪同並簽署同意書。</p></div>\n            <div><h5>施作前準備</h5><p>治療前一週請停用 A 酸、果酸、去角質等換膚類保養，並避免過度日曬。</p><p>如果近期曬傷，或有濕疹、毛囊炎、皮膚乾癢等狀況，請先告知，可能需要改期。治療當天不需特別準備，現場會清潔治療部位後塗上超音波凝膠。</p></div>\n            <div><h5>不適合施作的情況</h5><p>原廠仿單列為禁忌症的情況：孕婦或哺乳中的女性；治療部位有開放性傷口或病變；治療部位有嚴重粉刺或毛囊性丘疹；治療部位有金屬支架或電子植入物；體內植入生物可吸收性機械植入物；患有任何類型的皮膚感染；患有出血性疾病或血液功能障礙。</p><p>符合上述任何一項，都不建議進行這項療程。</p></div>\n          </div>\n        </div>\n        <div class="carecard">\n          <h4>AFTER / 療程後</h4>\n          <div class="careitems">\n            <div><h5>常見反應與恢復</h5><p>治療後可能出現泛紅，通常數小時內消退；輕微腫脹約一週內消退；治療過程中的不適感多在兩天內緩解；偶有輕微瘀青，約 48 至 72 小時消退。</p><p>部分人會有短暫的麻木、刺痛或局部肌肉無力，這來自神經的暫時性發炎，原廠仿單記載目前沒有造成顏面神經永久性損傷的紀錄。緊實感會隨時間漸進出現，多數人在第一到三週開始察覺變化，較完整的結果約在一到三個月後。</p></div>\n            <div><h5>日常照護與注意事項</h5><p>療程沒有傷口，多數人可以直接回到日常作息。治療後七到十天，皮膚的防禦力比平常低，照護掌握三件事：</p><p>保濕 —— 可加強保濕面膜或乳霜。</p><p>舒緩 —— 一週內避開果酸、A 酸、水楊酸、去角質、高濃度維他命 C 與含酒精的保養品；化妝以淡妝為主，三天後再上濃妝。</p><p>防曬 —— 使用 SPF 30 至 50 的防曬產品，外出每兩到三小時補擦，並搭配帽子、陽傘等物理性防曬。</p><p>作息、飲食與生活習慣會影響最終的效果，療程後請維持規律作息。</p></div>\n            <div><h5>需要聯繫診所的狀況</h5><p>治療部位的腫脹、壓痛、麻木或刺痛，如果持續超過一個月，或隨著時間加重，請與診所聯繫安排回診。</p><p>若出現水泡、灼傷、結痂，或明顯且持續的局部肌肉無力，也請盡快與我們聯絡。</p></div>\n          </div>\n        </div>\n      </div>\n    </section>',
                      pics=[("hifu-before-1.webp", "hifu-after-1.webp"),
                            ("hifu-before-2.webp", "hifu-after-2.webp")])  ,
        faq=[
            ("海芙音波媚必提會痛嗎？","海芙音波媚必提第四代擁有獨家微脈衝技術，治療過程溫和且近乎無痛。相比傳統音波療程，明顯改善了治療過程中可能產生的痠痛感和術後腫脹。大多數受試者反饋施打過程快速又舒適，整體治療時間縮短至 30 分鐘以內。"),
            ("海芙音波媚必提效果可以維持多久？","根據臨床數據顯示，海芙音波媚必提的效果平均可維持 12-18 個月。治療後當下就能立即感受到臉部變緊實、輪廓線拉提的效果，最佳效果在術後 3 個月呈現。期間因為膠原蛋白持續增生重組，可以觀察到毛孔逐漸縮小、膚質變好、輪廓線條立體等改善。"),
            ("海芙音波媚必提適合哪些部位？","海芙音波媚必提是台灣唯一獲得衛福部核准「適用全身肌膚」緊實的音波拉提儀器。臉部方面可應用於眼周、前額、雙頰、雙下巴、頸部；身體方面則適用於手臂、腹部、腰部、前胸、大腿、臀部等部位。"),
            ("海芙音波媚必提需要修復期嗎？","海芙音波媚必提屬於非侵入式療程，不會造成開放性傷口，無需術後修復期。治療完可立即上妝，不影響日常生活。少部分人可能出現術後治療部位輕微泛紅，屬正常現象，通常數小時內會自然消退。"),
        ],
    ),
    dict(
        slug="rf", zh="無雙電波", entitle="t-rf",
        hero="hero-placeholder.webp",
        desc="待補",
        index=INDEX,
        # 規格表只放儀器事實（能量模式、溫度、作用深度、施打方式）。
        # 參考來源 drxmedgroup.com.tw 是美上美皮膚科的站，不能照抄；
        # 該頁的「達鳳凰電波八成」「香奈兒等級」是比較性用語，
        # 廠商小鼠臨床數據（纖維隔膜厚度、脂肪小葉體積）是療效數據，
        # 兩類在醫療法 86 條下都不宜放，所以都沒收錄。
        sections=BA_AFTER('    <section class="tsec reveal" id="overview">\n      <div class="en-title">{{H:overview}}</div>\n      <h2>療程介紹</h2>\n      <div class="body"><p class="todo">待補\u3000請提供文宣資料</p></div>\n    </section>\n\n    <section class="tsec tconcerns reveal" id="concerns">\n      <img src="{{IMG}}hero-placeholder.webp" alt="">\n      <div class="en-title">{{H:concerns}}</div>\n      <h2>適用需求與部位</h2>\n      <div class="tags"><span>臉部鬆弛</span><span>下顎線</span><span>法令紋</span><span>毛孔粗大</span><span>眼周</span></div>\n    </section>\n\n    <section class="tsec reveal" id="spec">\n      <div class="en-title">{{H:spec}}</div>\n      <h2>規格與技術</h2>\n      <div class="body">\n        <p class="todo">以下只有儀器規格，敘述性文案待補</p>\n        <table class="ttable">\n          <thead><tr><th>項目</th><th>內容</th></tr></thead>\n          <tbody>\n            <tr><td>儀器</td><td>Density（衛福部登記名稱：婕禧丹瑟緹諾電波系統）</td></tr>\n            <tr><td>能量模式</td><td>單極與雙極，同一發內依序釋放</td></tr>\n            <tr><td>加熱溫度</td><td>55–65°C</td></tr>\n            <tr><td>施打方式</td><td>臉部轉印格線後定點施打，不採滑打</td></tr>\n            <tr><td>效果顯現</td><td>雙極的膚質改善術後即見；深層緊緻需 1–3 個月膠原增生</td></tr>\n            <tr><td>探頭</td><td class="todo-cell">待診所確認實際配置（臉部 HIGH／ALPHA、眼周、身體）</td></tr>\n            <tr><td>建議發數</td><td class="todo-cell">待診所確認分區發數方案</td></tr>\n          </tbody>\n        </table>\n        <table class="ttable">\n          <thead><tr><th>探頭</th><th>作用深度</th></tr></thead>\n          <tbody>\n            <tr><td>單極 HIGH</td><td>約 4.3 mm</td></tr>\n            <tr><td>單極 ALPHA</td><td>約 4.8 mm</td></tr>\n            <tr><td>雙極</td><td>約 1.0 mm</td></tr>\n          </tbody>\n        </table>\n      </div>\n    </section>\n\n    <section class="tsec reveal" id="care">\n      <div class="en-title">{{H:care}}</div>\n      <h2>療程規劃與照護</h2>\n      <div class="steps">\n        <div class="step-list">\n          <div class="step"><div class="no">01</div><h4>醫師評估</h4></div>\n          <div class="step"><div class="no">02</div><h4>療程規劃</h4></div>\n          <div class="step"><div class="no">03</div><h4>施作與照護</h4></div>\n        </div>{{CAREPIC}}\n      </div>\n      <p class="todo">以下是電波類療程的通用安全事項，上線前請醫師逐條確認與增補</p>\n      <div class="care">\n        <div class="carecard">\n          <h4>BEFORE / 療程前</h4>\n          <div class="careitems">\n            <div><h5>術前評估與告知事項</h5><p>體內裝有心臟節律器、去顫器或其他電子裝置者不適合施作。口內有金屬假牙、矯正器或植牙需於術前告知醫師。</p></div>\n            <div><h5>施作前準備</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>不適合施作的情況</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n          </div>\n        </div>\n        <div class="carecard">\n          <h4>AFTER / 療程後</h4>\n          <div class="careitems">\n            <div><h5>常見反應與恢復</h5><p>術後可能出現暫時性泛紅與熱感，多數在數小時內緩解；一週內可能有輕微水腫。</p></div>\n            <div><h5>日常照護與注意事項</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>需要聯繫診所的狀況</h5><p>施作部位出現水泡、持續加劇的疼痛，或泛紅腫脹超過預期時間未緩解，請聯繫診所。</p></div>\n          </div>\n        </div>\n      </div>\n    </section>')  ,
        faq=[],
    ),
    dict(
        slug="skin-booster", zh="德瑪莎水光", entitle="t-skin-booster",
        hero="hero-placeholder.webp",
        desc="待補",
        index=INDEX,
        # 規格表只放療程參數（注射層次、針徑、間隔、次數）——這些是事實，
        # 不是哪一家的文案。敘述段落留空：使用者給的參考網址
        # tresure-clinic.com 是粹究美學診所的站，頁尾有版權標示，
        # 而且掛著他們自己醫師的審閱與仿單聲明，不能照抄。
        sections=BA_AFTER('    <section class="tsec reveal" id="overview">\n      <div class="en-title">{{H:overview}}</div>\n      <h2>療程介紹</h2>\n      <div class="body"><p class="todo">待補\u3000請提供文宣資料</p></div>\n    </section>\n\n    <section class="tsec tconcerns reveal" id="concerns">\n      <img src="{{IMG}}hero-placeholder.webp" alt="">\n      <div class="en-title">{{H:concerns}}</div>\n      <h2>適用需求與部位</h2>\n      <div class="tags"><span>乾燥缺水</span><span>毛孔粗大</span><span>膚色黯沉</span><span>細紋</span><span>彈性不足</span></div>\n    </section>\n\n    <section class="tsec reveal" id="spec">\n      <div class="en-title">{{H:spec}}</div>\n      <h2>規格與技術</h2>\n      <div class="body">\n        <p class="todo">以下只有療程參數，敘述性文案待補</p>\n        <table class="ttable">\n          <thead><tr><th>項目</th><th>內容</th></tr></thead>\n          <tbody>\n            <tr><td>儀器</td><td>DermaShine Pro（德瑪莎肌膚之光）</td></tr>\n            <tr><td>注射方式</td><td>多孔針座搭配真空負壓，由儀器定點定量推注</td></tr>\n            <tr><td>注射層次</td><td>真皮層，約 1.2–2 mm</td></tr>\n            <tr><td>針徑</td><td>34G</td></tr>\n            <tr><td>建議間隔</td><td>每次間隔 4–6 週</td></tr>\n            <tr><td>建議次數</td><td>3–6 次為一個完整療程</td></tr>\n            <tr><td>可搭配成分</td><td class="todo-cell">待診所確認實際提供的品項</td></tr>\n          </tbody>\n        </table>\n      </div>\n    </section>\n\n    <section class="tsec reveal" id="care">\n      <div class="en-title">{{H:care}}</div>\n      <h2>療程規劃與照護</h2>\n      <div class="steps">\n        <div class="step-list">\n          <div class="step"><div class="no">01</div><h4>醫師評估</h4></div>\n          <div class="step"><div class="no">02</div><h4>療程規劃</h4></div>\n          <div class="step"><div class="no">03</div><h4>施作與照護</h4></div>\n        </div>{{CAREPIC}}\n      </div>\n      <div class="care">\n        <div class="carecard">\n          <h4>BEFORE / 療程前</h4>\n          <div class="careitems">\n            <div><h5>術前評估與告知事項</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>施作前準備</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>不適合施作的情況</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n          </div>\n        </div>\n        <div class="carecard">\n          <h4>AFTER / 療程後</h4>\n          <div class="careitems">\n            <div><h5>常見反應與恢復</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>日常照護與注意事項</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n            <div><h5>需要聯繫診所的狀況</h5><p class="todo">待補\u3000請提供文宣資料</p></div>\n          </div>\n        </div>\n      </div>\n    </section>')  ,
        faq=[],
    ),
]
