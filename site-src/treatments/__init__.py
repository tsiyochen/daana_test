"""療程頁的內容。一個療程一個檔。

拆成一個療程一個檔，是為了讓多個 session 可以同時做不同療程頁而不互相
覆蓋——以前三頁擠在 treatments.py，兩邊同時改會整檔蓋掉對方，而且因為
只有一個工作目錄，git 也擋不住，是無聲的。

新增一個療程：
  1. 這個資料夾裡新增 <slug>.py，照既有的寫，匯出 DATA
     slug 用通用詞（hifu / rf / skin-booster），不要用儀器商品名
     —— 交接文件第八節，儀器品名是註冊商標
  2. 下面 import 進來，加進 TREATMENTS
  3. site-src/make_headings.py 的 HEADINGS 加一條 "t-<slug>"，跑一次產出 SVG
  4. render.py 會自動把 TREATMENTS 的每一筆 render 成一頁，不用另外登記

共用的東西：版面在 ../treatment.tpl.html，片段在 _common.py。
那兩個改下去三頁都會變，動之前先確認。
"""

from . import hifu, rf, skin_booster

# 順序決定 sitemap 的排列。每一頁的內容在上面各自的模組裡，
# 要改某個療程就改那個檔，這裡不用動。
TREATMENTS = [hifu.DATA, rf.DATA, skin_booster.DATA]
