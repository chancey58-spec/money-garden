# 金錢的秘密基地（國小版・國中版・家長版）

理財素養互動闖關遊戲，陳靜姿校長製作。同一個網站有兩個年段和一個家長版，首頁先選，再進入各自的頁面與手冊：

| 年段 | 網址 | 內容 | 教師手冊 |
| --- | --- | --- | --- |
| 國小版（五年級） | `/elementary/` | 《金錢的秘密基地》10 站故事闖關：秘密花園（1–4 站）、魔法溫室（5–7 站）、世界花市港口（8–10 站） | [handbook.html](elementary/handbook.html)（[PDF](elementary/handbook.pdf)） |
| 國中版（七到九年級） | `/jh/` | 《金錢的秘密基地・國中版》10 站，連結國中數學與公民，建議一學年一區 | [handbook.html](jh/handbook.html)（[PDF](jh/handbook.pdf)） |
| 家長版（國小、國中情境） | `/parent/` | 陪孩子學理財：同一張十站地圖，每站有重點、在家可以這樣做、家長迷思破解、「孩子想要、你說不」感受練習、親子任務與聊天題；家長用錢習慣傾向自評；不計分，完成得徽章；可列印的家庭理財約定 | [家長指南與親師說明信](parent/handbook.html)（[PDF](parent/handbook.pdf)） |

國小版、國中版都有座號登入、第一次闖關計分的成績單、全班總表、成績檔匯出與合併、用錢習慣傾向前後測與每站感受辨識（SEL）。不需要帳號、不會上傳任何資料。**兩版的成績和離線快取分開存放**，在同一台裝置上切換年段也不會互相覆蓋。

家長版用孩子暱稱登入（不用座號，沒有老師總表），一台手機可以加好幾個孩子，每個孩子可切換國小或國中情境。紀錄同樣只存在裝置，與學生版分開。

- 授權：[CC BY-NC-SA 4.0](LICENSE)，素材出處見 [CREDITS.md](CREDITS.md)

---

## 老師：直接使用（不用懂程式）

1. 用瀏覽器打開網站首頁 `https://chancey58-spec.github.io/money-garden/`，選「國小版」或「國中版」。也可以把年段網址直接給學生（例如做成 QR Code）：
   - 國小版：`https://chancey58-spec.github.io/money-garden/elementary/`
   - 國中版：`https://chancey58-spec.github.io/money-garden/jh/`
   - 家長版：`https://chancey58-spec.github.io/money-garden/parent/`（可搭配 [家長指南](parent/handbook.html) 裡的親師說明信範本和回條，發給家長）
2. 第一次按「🧑‍🏫 老師登入」，設定老師密碼和提示問題。每台裝置、每個年段各設一次。
3. 學生按自己的座號開始玩。第一次登入會先做 8 題「用錢習慣傾向自評」（約 5 分鐘）。
4. 每節下課前，老師在「全班成績總表」按 **💾 匯出這台的成績檔**，存到雲端硬碟。好幾台裝置的成績檔可以匯入同一台合併。

## 家長：直接使用

1. 用手機或平板打開家長版 `https://chancey58-spec.github.io/money-garden/parent/`（也可以從首頁點「進入家長版」）。老師可以把網址連同 [家長指南](parent/handbook.html) 裡的親師說明信範本和回條一起發給家長。
2. 輸入孩子的暱稱，選「國小」或「國中」情境。一台手機可以加好幾個孩子，首頁底部的「資料設定」可以改暱稱或刪除孩子。
3. 對照孩子在學校玩到的站，每站讀重點、做一次「孩子想要、你說不」感受練習，完成親子任務就得到徽章。不計分、不分等級。
4. 十站之後和孩子一起訂「家庭理財約定」，可以列印或下載保存。紀錄只存在這支手機，換手機不會跟著過去。

### 裝置與瀏覽器需求

| 裝置 | 需求 |
| --- | --- |
| iPad | iPadOS 14.5 以上（2021 年後更新過的 iPad 都可以）。建議進入年段後，用 Safari 的「分享 → 加入主畫面」開啟，比較不會被清掉進度，也能離線玩。國小版、國中版、家長版會各有一個圖示。 |
| Chromebook／Windows／Mac | Chrome、Edge 近兩年版本；Safari 14.1 以上。 |
| 手機 | 學生版可玩，但畫面較小，建議用平板或電腦。家長版可以直接用手機開。 |

注意：

- 不要用**私密／無痕瀏覽**或 Chromebook **訪客模式**，關掉後進度會消失。瀏覽器不能存進度時，畫面上方會出現紅色提醒。
- 電腦教室若有**還原卡**，重開機會清掉進度，請每節下課前匯出成績檔。
- 第一次開啟需要網路；之後沒有網路也能玩（離線快取，各版本分開）。

---

## 上架到 GitHub Pages

1. 登入 GitHub，按右上角 **+ → New repository**，名稱填 `money-garden`，選 **Public**，建立。
2. 在新儲存庫按 **Add file → Upload files**，把本資料夾的**全部內容**拖進去，**要連同 `elementary`、`jh`、`parent` 三個資料夾一起拖**（用電腦版 Chrome 或 Edge 拖資料夾，GitHub 會保留資料夾結構），按 **Commit changes**。上傳後儲存庫最上層應該看到：`elementary/`、`jh/`、`parent/`、`index.html`、`sw.js`、`og-image.jpg`、`.nojekyll`、`LICENSE`、`CREDITS.md`、`README.md`。
   - `.nojekyll` 是隱藏檔，在 Windows／Mac 可能看不到。漏傳也能正常運作，只是上架稍慢。
3. 到 **Settings → Pages**，Source 選 **Deploy from a branch**，Branch 選 **main**、資料夾 **/(root)**，按 **Save**。
4. 等 1～2 分鐘，打開 `https://你的帳號.github.io/money-garden/`，點三個版本各進去看一下確認。
5. （LINE 分享預覽）四個 `index.html`（首頁、`elementary/`、`jh/`、`parent/`）裡的 `og:url`、`og:image` 都指向設計者的網址 `https://chancey58-spec.github.io/money-garden/…`。放到自己的帳號或改了儲存庫名稱時，搜尋 `og:` 把這兩行換成自己的網址（LINE 只認完整網址），改完記得也改該年段 `sw.js` 的 `VERSION`。

## 改作（非商業用途歡迎）

> 給老師的白話版：請看網站上的〈[改作指南](https://chancey58-spec.github.io/money-garden/adapt.html)〉，有哪些可以改、哪些建議保留、署名怎麼寫，以及 GitHub 複製步驟。

- 最簡單：在本儲存庫按 **Fork**，複製一份到自己的帳號，再照上面第 3 步開啟 Pages。
- 遊戲內容（故事、題目、挑戰題、感受題）都在各年段資料夾的 `index.html` 裡，用任何文字編輯器打開、搜尋要改的字即可。
- **改完一定要**把同一個資料夾裡 `sw.js` 的 `VERSION` 改成新的字串（例如換成當天日期），學生的裝置才會換成新版。**國小版的 VERSION 要以 `mg-` 開頭，國中版要以 `mgjh-` 開頭，家長版要以 `mgpa-` 開頭**，各版才不會清掉對方的離線快取。
- 改了首頁（根目錄 `index.html`），就改根目錄 `sw.js` 的 `VERSION`（要以 `mgroot-` 開頭）。
- 依授權條款：請保留「陳靜姿校長製作」署名與授權連結、註明你改了什麼、不可商業使用，改作後也以 CC BY-NC-SA 4.0 分享。
- 遊戲中請勿放入學校校名、校徽或學生真實照片。

## 檔案說明

| 位置 | 用途 |
| --- | --- |
| index.html | 首頁：選擇國小版、國中版或家長版 |
| og-image.jpg | 首頁的 LINE／Facebook 分享預覽圖（1200×630） |
| sw.js | 首頁的離線快取（只管首頁，VERSION 以 `mgroot-` 開頭） |
| elementary/ | 國小版（五年級）：遊戲、教師手冊、插畫、圖示、離線快取 |
| jh/ | 國中版（七到九年級）：遊戲、教師手冊、插畫、圖示、離線快取 |
| parent/ | 家長版：網頁、家長指南（含親師說明信與回條）、插畫、圖示、離線快取 |
| adapt.html | 改作指南：可改與要保留的部分、署名寫法、GitHub 複製步驟、正式名稱表 |
| first-lesson.html | 「第一次上課怎麼帶」教師流程卡（可列印 A4） |
| annual-numbers.js | 年度數字表：最低工資、利率上限、稅率等每年會變的數字（國中版、家長版讀這裡） |
| tools/ | 重新產生學習單包與 PDF 的程式（見下方「重新產生學習單與 PDF」） |
| LICENSE、CREDITS.md | 授權與素材出處 |
| .nojekyll | 告訴 GitHub Pages 直接發佈檔案，不要另外處理 |

每個資料夾裡都有同樣的檔案：

| 檔案 | 用途 |
| --- | --- |
| index.html | 整個網頁：國小版、國中版是闖關遊戲，家長版是陪孩子學理財的十站（程式、內容、樣式都在這一個檔案） |
| garden.webp、greenhouse.webp、harbor.webp | 三區破關插畫（AI 生成） |
| handbook.html、handbook.pdf | 國小版、國中版是教師手冊；家長版是家長指南（含親師說明信範本與家長回條） |
| og-image.jpg | 該年段的分享預覽圖 |
| manifest.webmanifest、sw.js、icon-192.png、icon-512.png | 加入主畫面與離線使用 |

## 正式名稱

| 名稱 | 指的是 |
| --- | --- |
| 陳靜姿校長｜教育實踐與課程研究空間（簡稱：陳靜姿校長教育研究空間） | 個人總站 |
| 金錢的秘密基地（副標：理財素養與 SEL 闖關網） | 本網站；版本名稱為「金錢的秘密基地・國小版／國中版／家長版」 |
| 校訂課程評鑑實戰網 | 姊妹站 |
| 課程評鑑五步走、用尺改課程、SEL 融入成效檢核 | 評鑑實戰網的三套工具 |
| 教師手冊、家長指南、學習單包、第一次上課流程卡、改作指南 | 本網站的文件 |

「魔法」只用在國小版遊戲世界裡的地名（例如魔法溫室），不放在網站名稱裡。

## 每年 1 月的數字檢查

最低工資、信用卡循環利率上限、營業稅、所得稅最低稅率等數字每年可能變動。每年 1 月（或勞動部公告新的最低工資後）請做一次：

1. 到勞動部、金管會、財政部官網確認最新數字。
2. 修改根目錄 `annual-numbers.js`：更新 `asOf`（確認時間）、`year`、`wageH`、`wageM` 等欄位；`next` 填下一年已公告但還沒生效的數字，沒有就把 `status` 改成空字串並調整 `note`。國中版、家長版遊戲裡的數字與計算題答案會自動跟著變。
3. 手冊等靜態頁面不會自動更新：搜尋舊數字（例如 `196`、`29,500`），一併修改 `jh/handbook.html`、`parent/handbook.html`，再重新產生 PDF。
4. 把根目錄、`jh/`、`parent/` 的 `sw.js` 的 `VERSION` 換成新字串，推送後到網站確認。

目前狀態（2026 年 12 月）：2026 年時薪 196 元、月薪 29,500 元；2027 年起預計調為時薪 205 元、月薪 30,900 元（勞動部審議通過，待行政院核定）。

## 重新產生學習單與 PDF

`tools/` 裡的程式用 Python 執行，需要先安裝：`pip install playwright pypdf segno`（電腦裝有 Google Chrome 就會用它，否則先執行 `playwright install chromium`）。在 money-garden 根目錄執行：

| 指令 | 做什麼 |
| --- | --- |
| `python tools/worksheets.py` | 重新產生 `elementary/worksheets.html`、`jh/worksheets.html`（學習單內容寫在這支程式裡） |
| `python tools/chk_ws.py` | 檢查每張學習單有沒有超出一頁 A4 |
| `python tools/make_pdfs.py` | 把三份手冊與兩份學習單包轉成 PDF，每頁加署名；只轉部分可加路徑，例如 `python tools/make_pdfs.py jh/handbook.html` |

PDF 一律用「微軟正黑體」排版（避免檔案變大）；沒有這個字型的電腦會改用其他中文字型，版面可能略有不同。產生後記得更新對應 `sw.js` 的 `VERSION`。

## 資料與隱私

學生成績只存在各台裝置的瀏覽器（localStorage）裡，不會傳到任何伺服器。國小版、國中版、家長版用不同的儲存名稱（`money-garden-v2`、`money-garden-jh-v1`、`money-garden-parent-v1`），互不影響。家長版的「孩子說了什麼」筆記和家庭理財約定也只存在家長自己的裝置。建議學生用暱稱或座號，不要填全名。老師密碼只是防止學生自己解鎖關卡，不是資安保護。
