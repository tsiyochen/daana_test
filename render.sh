#!/bin/bash
#
# 改完 site-src/ 之後用這支跑，不要直接跑 render.py。
#
#   ./render.sh              只更新測試站
#   ./render.sh --publish    連正式站一起更新（照規矩要先問過本人）
#
# 為什麼要包一層：
#
# 1. render.py 是全站重建，產出的 HTML 一定要和來源在同一個 commit。
#    只提交來源的話 git status 是乾淨的，看不出漏了什麼，但測試站不會
#    更新——2026-12-29 連續踩了兩次（a51ad61、1b76349）。
#
# 2. render.py 會順手叫 sheand-kol/build.py 重建那三頁 KOL 頁面，而那是
#    .github/workflows/rebuild.yml 每 15 分鐘從 Google Sheet 重建後自己
#    commit 的地盤。本機 Pillow 和 CI（ubuntu-latest）的 Pillow 壓出來的
#    WebP 位元組不一樣，所以每次本機重建都會冒出幾行假差異。本機產出是
#    固定的（跑兩次 md5 一樣），所以這不是隨機雜訊，是兩台機器在互相蓋。
#    提交下去也沒用，CI 15 分鐘內就會蓋回來，多一個垃圾 commit。
#

set -eo pipefail
cd "$(dirname "$0")"

# Action 的地盤，本機不該提交這三個檔
KOL_PAGES=(
  sheand-kol/dist/experience/index.html
  sheand-kol/preview/plan-01/index.html
  sheand-kol/preview/plan-02/index.html
)

# 跑之前先確認這三個檔是乾淨的，不然等一下分不出哪些差異是這次跑出來的
dirty_before=$(git status --porcelain -- "${KOL_PAGES[@]}")
if [ -n "$dirty_before" ]; then
  echo "⚠️  這三個檔在開跑前就已經有改動："
  echo "$dirty_before"
  echo
  echo "可能是別的 session 正在跑 render.py。先確認沒有人在動，再："
  echo "  git checkout -- ${KOL_PAGES[*]}"
  exit 1
fi

python3 render.py "$@"

echo
echo "── 還原 KOL 三頁的壓縮雜訊 ──"
for f in "${KOL_PAGES[@]}"; do
  git diff --quiet -- "$f" && continue
  # 只有「改動的每一行都含 base64」才還原。真有內容變動就留著不碰，
  # 那代表 Sheet 改了，不該被這支腳本默默丟掉。
  real=$(git diff -U0 -- "$f" | grep '^[+-]' | grep -v '^[+-][+-]' | grep -vc base64 || true)
  if [ "$real" -eq 0 ]; then
    git checkout -- "$f"
    echo "  還原  $f"
  else
    echo "  ⚠️  保留  $f（有 $real 行不是圖片資料，自己看過再決定）"
  fi
done

echo
echo "── 這次的改動 ──"
if [ -z "$(git status --porcelain)" ]; then
  echo "  沒有任何改動。"
  echo "  如果你剛改過 site-src/，那就是改到了不影響產出的地方（註解、被註解掉的區塊）。"
else
  git status --short
  echo
  echo "  來源（site-src/）和產出（index.html、cultivation/、treatments/）要一起提交。"
  echo "  確認上面兩邊都在，再 git add 指定檔案後 commit。"
fi
