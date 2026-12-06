"""產生國小版、國中版學習單包（HTML），之後用 Chrome 印成 PDF。"""
import sys, pathlib, html
sys.stdout.reconfigure(encoding='utf-8')
MG = pathlib.Path(__file__).resolve().parents[1]  # money-garden 根目錄

def esc(s): return html.escape(s, quote=False)

def tbl(heads, rows=5, fill=None, widths=None, tall=False):
    h = ''.join(f'<th{(" style=width:"+widths[i]) if widths and widths[i] else ""}>{esc(x)}</th>' for i, x in enumerate(heads))
    body = ''
    if fill:
        for r in fill:
            body += '<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in r) + '</tr>'
    else:
        body = ('<tr>' + '<td></td>' * len(heads) + '</tr>') * rows
    return f'<table class="ws{" tall" if tall else ""}"><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table>'

def lines(label, n=2):
    return f'<div class="lbl">{esc(label)}</div>' + '<div class="ln"></div>' * n

def box(label, h=28):
    return f'<div class="lbl">{esc(label)}</div><div class="bx" style="height:{h}mm"></div>'

def check(items):
    return '<ul class="chk">' + ''.join(f'<li>□ {esc(i)}</li>' for i in items) + '</ul>'

def rub(levels):
    """levels: list of (名稱, 描述)"""
    return '<div class="rub"><b>自我檢核：我做到哪一級？</b><div class="lv">' + ''.join(
        f'<div><i>□ {esc(n)}</i>{esc(d)}</div>' for n, d in levels) + '</div></div>'

sys.path.insert(0, str(pathlib.Path(__file__).parent / 'pylib'))  # 沒有 pylib 就先 pip install segno
import segno
STAGE = 'es'
_QR = {}
def qr(stage):
    if stage not in _QR:
        url = f'https://chancey58-spec.github.io/money-garden/parent/?stage={stage}'
        _QR[stage] = segno.make(url, error='m').svg_inline(scale=1, border=2, dark='#3D3320')
        import re as _re; _QR[stage] = _re.sub(r'<svg width="(\d+)" height="(\d+)"', r'<svg viewBox="0 0 \1 \2" role="img" aria-label="家長版 QR code"', _QR[stage], count=1)
    return _QR[stage]
def alt(t):
    return (f'<div class="alt"><div class="alt-t"><b>替代做法</b>（沒有零用錢、家裡不方便或沒有大人陪也可以）：{esc(t)}</div>'
            f'<div class="pqr">{qr(STAGE)}<span>家長版：<br>在家陪孩子做</span></div></div>')

def sheet(course, tag, title, goal, body):
    return f'''<section class="sheet">
<header><span class="tag">{esc(tag)}</span><h2>{esc(title)}</h2>
<div class="who">班級＿＿＿＿　座號＿＿＿　姓名＿＿＿＿＿＿＿＿　日期＿＿＿＿＿</div></header>
<p class="goal">🎯 {esc(goal)}</p>
<div class="body">{body}</div>
<footer>原創設計：陳靜姿校長《{esc(course)}》學習單｜CC BY-NC-SA 4.0｜https://chancey58-spec.github.io/money-garden/</footer>
</section>'''

# ---------------- 國小版 ----------------
ES_C = '魔法金錢的秘密基地・國小版'
ES_LV = ['金牌小主人', '小主人', '小園丁', '見習生']
def esrub(*d): return rub(list(zip(ES_LV, d)))
STAGE = 'es'
es = []
es.append(sheet(ES_C, '第 1 站・兔兔', '發票分類表與家庭開銷長條圖', '能把消費分成「需要」和「想要」，分類整理並畫成長條圖。',
    tbl(['#', '買了什麼', '金額（元）', '需要／想要', '類別（食・衣・住・行・育樂・其他）'], 8, widths=['8%', '30%', '16%', '16%', '30%']) +
    tbl(['類別', '食', '衣', '住', '行', '育樂', '其他'], fill=[['合計（元）', '', '', '', '', '', '']]) +
    box('把各類別合計畫成長條圖（記得寫標題和單位）', 40) + lines('我的發現：', 2) +
    esrub('至少 10 筆（不夠寫在背面）、分類全對、圖有標題與單位，並寫出一個發現', '分類全對、圖表完整', '分類錯 1–2 張或圖缺單位', '還沒分類或畫圖') +
    alt('家裡發票不多，可以用老師提供的發票範例卡或超市廣告傳單；不需要寫真實的家庭金額。')))
es.append(sheet(ES_C, '第 2 站・刺蝟阿刺', '三格儲蓄罐分配表（5:3:2）', '能依比例分配金錢，算出存到目標要幾週，並比較另一種分法。',
    '<p class="note">三格罐是「四個水桶」的簡化版：<b>緊急預備金先放在存錢格裡</b>，存錢格的一部分就是救急用的錢。</p>' +
    tbl(['這次拿到', '存錢格（5）', '花錢格（3）', '分享格（2）'], fill=[['100 元', '', '', ''], ['＿＿ 元', '', '', '']]) +
    lines('我的儲蓄目標是＿＿＿＿＿＿，需要＿＿＿＿元。每週存＿＿＿元，需要幾週？算式：', 2) +
    tbl(['另一種分法（例如 6:2:2）', '存錢', '花錢', '分享', '存到目標要幾週'], fill=[['＿:＿:＿', '', '', '', '']]) +
    lines('兩種分法比一比，我會選哪一種？為什麼？', 3) +
    esrub('5:3:2 金額正確，算出週數，並比較另一種比例', '金額與週數都正確', '金額正確、週數有誤', '分配不符合比例') +
    alt('沒有零用錢的同學，用虛擬 100 元或班級代幣來分配即可，同樣計分。')))
es.append(sheet(ES_C, '第 3 站・松鼠博士', '吃蛋 vs 養雞計算表', '能用具體數量比較「現在吃掉」和「讓它繼續生」的差別，說明時間的魔法。',
    '<p class="note">依遊戲第 3 站「吃蛋還是養雞」的規則，把每天的數量填進去。</p>' +
    tbl(['天數', '吃蛋做法：累計吃到幾顆蛋', '養雞做法：母雞有幾隻', '養雞做法：累計有幾顆蛋'], fill=[[str(d), '', '', ''] for d in (1, 2, 3, 5, 10, 15, 20)]) +
    lines('第 10 天和第 20 天，兩種做法差多少？', 2) + lines('什麼是「時間的魔法」？用自己的話說明：', 3) +
    esrub('10 天、20 天結果正確，並說明時間魔法', '兩個結果都正確', '一個結果正確', '都不正確') +
    alt('可以和同學一起用代幣或積木排出來，再填表。')))
es.append(sheet(ES_C, '第 4 站・白鴿', '借貸代價計算單＋家庭借貸規則', '能算出借錢的代價，並訂出清楚的借還規則。',
    '<p class="note">規則：借 10 顆種子，約定時間內要還 11 顆（多的 1 顆是謝禮，也就是利息）。依遊戲第 4 站的天數規則計算。</p>' +
    tbl(['借了多少', '借幾天', '要還多少', '多還了多少（代價）'], fill=[['10', '', '', ''], ['20', '', '', ''], ['50', '', '', '']]) +
    '<h3>我們家的借貸規則</h3>' + tbl(['規則', '內容'], fill=[['可以借給誰／向誰借', ''], ['什麼時候還', ''], ['要不要多還謝禮', ''], ['還不出來時怎麼辦', '']]) +
    esrub('不同天數的謝禮全對，規則寫明還款日與代價', '計算正確，規則完整', '計算有誤或規則缺項', '未完成') +
    alt('家裡不方便討論借錢時，可以改訂「班級借文具規則」。')))
es.append(sheet(ES_C, '第 5 站・蜂蜂隊長', '防詐演練＋我的防詐三句話卡', '能指出詐騙訊息的破綻，並說出「拒絕、離開、告訴大人」。',
    box('把一則可疑訊息（老師給的範例或自己想的）抄在這裡，用螢光筆圈出破綻', 40) +
    tbl(['我找到的破綻', '為什麼可疑（急迫？要帳密？太好康？）'], 3) +
    '<div class="card3"><div><b>① 拒絕</b><br>我會說：＿＿＿＿＿＿＿＿</div><div><b>② 離開</b><br>我會做：＿＿＿＿＿＿＿＿</div><div><b>③ 告訴大人</b><br>我會告訴：＿＿＿＿＿＿</div></div>' +
    '<p class="note">⚠️ 練習時不要寫真正的密碼或帳號。</p>' +
    esrub('指出 3 個以上破綻，三步驟完整', '指出 2 個破綻，三步驟完整', '能拒絕，步驟不完整', '演練中寫出了帳密') +
    alt('「告訴大人」可以是老師、學校護理師或任何信任的大人。')))
es.append(sheet(ES_C, '第 6 站・瓢蟲小點老闆', '小小創業提案單', '能從別人的煩惱想出服務，並說明合理的價格。',
    tbl(['項目', '我的提案'], fill=[['我訪問的人', ''], ['他的煩惱', ''], ['我的服務', ''], ['需要多少時間', ''], ['難不難（1–5）', ''], ['我的定價', ''], ['定價理由', '']], widths=['28%', '72%']) +
    lines('試行一次後，對方的回饋：', 2) + lines('下次我會怎麼改：', 2) +
    esrub('煩惱來自真實訪問，服務具體，定價有難度與時間依據，並試行', '煩惱、服務、定價理由齊全', '定價缺理由', '提案不完整') +
    alt('可以訪問同學或老師，服務改在學校試行（例如幫忙整理書櫃），用「感謝點數」代替錢。')))
es.append(sheet(ES_C, '第 7 站・烏龜爺爺', '魔法帳單＋冷靜罐紀錄卡', '想買東西時，先寫下來等 3 天，再說出自己的判斷。',
    '<h3>魔法帳單</h3>' + tbl(['我想要的東西', '價格', '3 天後還想要嗎？（預測）', '買了之後，花錢格會剩多少'], 1) +
    '<h3>冷靜罐紀錄</h3>' + tbl(['', '日期', '想要程度（1–5）', '我的想法'], fill=[['第 1 天', '', '', ''], ['第 2 天', '', '', ''], ['第 3 天', '', '', '']]) +
    lines('第 3 天的決定：□ 買　□ 不買　□ 再等等。原因（是「需要」還是「比較心」？）', 3) +
    esrub('完整等待 3 天，帳單正確，反思說出需要或比較心', '等待 3 天，帳單與反思完整', '未滿 3 天或反思簡略', '未執行') +
    alt('不需要真的花錢。只要記錄一個「想要的東西」3 天的心情變化就可以，同樣計分。')))
es.append(sheet(ES_C, '第 8 站・紅鶴', '零食價格調查＋換匯計算單', '能用實例說明通膨和匯率怎麼影響我們能買多少東西。',
    '<h3>價格時光機（訪問長輩）</h3>' + tbl(['東西', '以前的價格（大約哪一年）', '現在的價格', '變成幾倍'], 3) +
    '<h3>出國換錢</h3><p class="note">匯率：1 單位外幣 ＝ ＿＿＿ 元（依遊戲第 8 站或老師給的數字）</p>' +
    tbl(['想買的東西', '外幣價格', '換成台幣是多少', '算式'], 3) +
    lines('通膨（縮小藥水）讓我的種子發生什麼事？', 2) +
    esrub('三項今昔價格比較完整，換匯全對，能說明通膨影響', '調查與換匯正確', '換匯有 1–2 題錯誤', '未完成') +
    alt('沒有長輩可以訪問時，用老師提供的「舊價格卡」或查圖書館的舊報紙廣告。')))
es.append(sheet(ES_C, '第 9 站・熊熊船長', '一次買 vs 分批買比較表', '能比較兩種做法在價格回來與沒回來時的結果，說出各自的風險。',
    '<p class="note">📌 珍奶股是虛構的情境，這張單是用來比較做法，<b>不是投資建議</b>。兩種做法各有條件，沒有標準答案。</p>' +
    tbl(['月份', '1', '2', '3', '4', '5'], fill=[['每股價格', '50', '40', '40', '45', '50']]) +
    tbl(['做法', '總共花了', '買到幾股', '最後價格 50 時值多少', '最後停在 40 時值多少'], fill=[['一次買（第 1 個月花 500）', '', '', '', ''], ['分批買（每月 100）', '', '', '', '']]) +
    lines('價格回來時，哪一種比較好？價格沒回來時呢？', 2) +
    lines('如果是你，你會怎麼選？要先想清楚哪些條件（錢多久用不到？能不能接受變少？）', 3) +
    esrub('比較正確，並說明兩種做法的風險與適用條件', '比較正確', '比較有誤，結論方向正確', '未完成') +
    alt('全部在課堂完成即可，不需要家裡有投資經驗。')))
es.append(sheet(ES_C, '第 10 站・鹿村長', '魔法花園契約書＋分享計畫', '能寫出清楚的約定並做到，也規劃一次分享。',
    '<h3>魔法花園契約書</h3>' + tbl(['', '內容'], fill=[['我答應做的事', ''], ['可以得到的（種子、點數或其他）', ''], ['期限', ''], ['做不到時怎麼辦', ''], ['雙方簽名', '甲方：＿＿＿＿＿　乙方：＿＿＿＿＿']], widths=['32%', '68%']) +
    tbl(['週次', '有做到的日子（打勾）', '備註'], fill=[['第 1 週', '一 二 三 四 五 六 日', ''], ['第 2 週', '一 二 三 四 五 六 日', '']]) +
    '<h3>我的分享計畫</h3>' + lines('我想幫助誰？可以怎麼做（不一定要花錢，時間和行動也可以）？', 3) +
    esrub('契約寫明工作、報酬、期限，履行兩週有紀錄，並完成分享計畫', '契約完整且履行', '契約完整，履行未滿兩週', '未簽署或未履行') +
    alt('可以和學校大人或同學簽約（例如照顧班級植物兩週），分享計畫可以是做一件服務。')))

# 評量工具（兩版共用格式）
def tools(course, units, levels):
    out = []
    out.append(sheet(course, '評量工具', '單元自評表', '回頭看自己這個單元學到什麼、還想加強什麼。',
        tbl(['我能……', '還不太會', '大概會', '很有把握'], fill=[[u, '□', '□', '□'] for u in units]) +
        lines('這個單元我最有感的一站是＿＿＿＿，因為：', 3) + lines('我還想再練習的是：', 2) +
        lines('我用錢的習慣有沒有改變？舉一個例子：', 3) +
        '<p class="note">自評不計入分數高低，只用來和老師一起找出下一步。</p>'))
    out.append(sheet(course, '評量工具', '同儕互評表', '看見同學的優點，給一個具體建議。',
        tbl(['評的同學', '概念說得清楚', '理由有根據', '願意聽不同想法', '一個優點（具體寫出來）', '一個建議'], 6, widths=['14%', '11%', '11%', '13%', '26%', '25%']) +
        '<p class="note">前三欄用 ★ 到 ★★★ 表示。給建議時說「你可以……」，不說「你不好」。</p>'))
    out.append(sheet(course, '評量工具', '參與檢核表（老師用）', '每節觀察，作為「課堂參與與反思 15%」的依據。',
        tbl(['座號', '專心聆聽', '發表至少一次', '小組合作', '按時完成遊戲練習', '完成單元自評', '備註（感受題、特殊狀況）'], 14, widths=['8%', '11%', '12%', '11%', '13%', '12%', '33%']) +
        '<p class="note">每項 20 分。家中無法配合的學生，回家任務改以替代任務或在校完成計分，不因家長未簽名扣分。</p>'))
    return out

es += tools(ES_C, ['分辨需要和想要', '依比例分配零用錢', '說明複利和借錢的代價', '辨識詐騙並拒絕', '用冷靜期管理衝動', '說明通膨和匯率的影響', '比較一次買和分批買的風險'], ES_LV)

# ---------------- 國中版 ----------------
JH_C = '金錢的秘密基地・國中版'
JH_LV = ['金牌理財長', '理財達人', '理財規劃師', '理財見習生']
def jhrub(*d): return rub(list(zip(JH_LV, d)))
GEN = ('能正確計算並說明理由，且能遷移到新情境', '能正確計算，理由大致合理', '計算或理由有部分錯誤，經提示可修正', '需要老師引導才能完成')
STAGE = 'jh'
jh = []
jh.append(sheet(JH_C, '第 1 站・七年級', '一週消費紀錄表＋機會成本反思', '能記錄消費、算出需要與想要的百分率、畫成圓形圖，並說出選擇的機會成本。',
    tbl(['日期', '買了什麼', '金額', '需要／想要', '付款方式（現金・行動支付・儲值卡）'], 8) +
    tbl(['', '需要', '想要', '合計'], fill=[['金額', '', '', ''], ['百分率', '', '', '100%']]) +
    box('需要／想要圓形圖', 34) + lines('這週我做的一個選擇，放棄了什麼（機會成本）？', 2) + jhrub(*GEN) +
    alt('沒有零用錢的同學，改記「一週看到的廣告或想要的東西，以及大約價格」，同樣可以算百分率和機會成本。')))
jh.append(sheet(JH_C, '第 2 站・七年級', '一個月預算表（先存後花）', '能用比例式分配收入、列出儲蓄目標的式子，並保留緊急預備金。',
    '<p class="note">情境：每月收入 2,000 元（虛擬）。四個水桶：生活花費、儲蓄、緊急預備金、自由運用與分享。</p>' +
    tbl(['水桶', '比例（%）', '金額（元）', '計算式'], fill=[['生活花費', '', '', ''], ['儲蓄', '', '', ''], ['緊急預備金', '', '', ''], ['自由運用與分享', '', '', ''], ['合計', '100%', '2,000', '']]) +
    lines('儲蓄目標：＿＿＿＿＿＿＿＿元。用 y ＝ a ＋ bx 寫出存款與月數的關係，並算出幾個月達成：', 3) +
    lines('「收入 − 花費 ＝ 儲蓄」和「收入 − 儲蓄 ＝ 花費」差在哪裡？', 2) + jhrub(*GEN) +
    alt('一律使用虛擬金額，不需要填自己真實的零用錢或打工收入。')))
jh.append(sheet(JH_C, '第 3 站・七／八年級', '單利與複利試算表', '能用表格（與一次函數、等比數列）比較 10 年單利與複利，說出 1.1ⁿ 的意義。',
    '<p class="note">本金 10,000 元，年利率 10%（教學用的假設數字）。</p>' +
    tbl(['第幾年', '單利：本利和', '複利：本利和', '差距'], fill=[[str(y), '', '', ''] for y in (0, 1, 2, 3, 5, 7, 10)]) +
    lines('單利的式子是＿＿＿＿＿＿＿；複利的式子是＿＿＿＿＿＿＿。1.1ⁿ 代表什麼？', 2) +
    lines('用 72 法則估計，年利率 10% 大約幾年翻倍？用計算機驗證：', 2) + jhrub(*GEN) + alt('全部在課堂用計算機完成即可。')))
jh.append(sheet(JH_C, '第 4 站・七年級', '帳單判讀小任務（信用卡與先買後付）', '能讀懂帳單，算出只繳最低應繳的代價，說明先買後付也是借錢。',
    tbl(['帳單上的項目', '金額或日期', '這是什麼意思'], fill=[['本期應繳總額', '', ''], ['最低應繳金額', '', ''], ['繳款截止日', '', ''], ['循環利率', '', '']]) +
    tbl(['情況', '一年後大約要付多少', '算式'], fill=[['每月全額繳清', '', ''], ['每月只繳最低應繳', '', '']]) +
    lines('「先買後付」和信用卡有什麼相同？要注意什麼？', 2) + jhrub(*GEN) +
    alt('使用老師提供的範例帳單，不需要看家裡真實的帳單。')))
jh.append(sheet(JH_C, '第 5 站・八年級', '停・看・問 防詐卡＋家庭資安健檢', '能拆解詐騙的急、貪、怕，知道出借帳戶的法律責任，記得 165。',
    tbl(['訊息內容（遮蔽個資）', '急？貪？怕？', '我發現的破綻'], 3) +
    '<div class="card3"><div><b>停</b><br>先不點、不回、不轉帳</div><div><b>看</b><br>看網址、看帳號、看要求什麼</div><div><b>問</b><br>打 165 或問信任的大人</div></div>' +
    check(['手機與常用帳號都有開兩步驟驗證', '不把帳戶、提款卡、驗證碼交給別人', '知道出借帳戶可能觸法（人頭帳戶）', '知道 165 反詐騙專線、110 報案']) +
    jhrub(*GEN) + alt('資安健檢可以只檢查自己的帳號，或用老師提供的情境完成。')))
jh.append(sheet(JH_C, '第 6 站・八年級', '市集攤位企劃書（成本、利潤與損益兩平）', '能算出成本、利潤與損益兩平點，並知道打工的法定權益。',
    tbl(['項目', '內容'], fill=[['想解決的需求', ''], ['商品或服務', ''], ['固定成本（攤位、器材）', ''], ['每份變動成本', ''], ['售價', ''], ['損益兩平：賣幾份？（列一元一次方程式）', ''], ['預估利潤', '']], widths=['40%', '60%']) +
    '<h3>打工權益快問快答</h3>' + tbl(['問題', '我的答案'], fill=[['15 歲以上未滿 16 歲，每天最多工作幾小時？', ''], ['童工幾點到幾點不能工作？', ''], ['今年最低工資時薪多少？（開課前查最新數字）', '']]) +
    jhrub(*GEN) + alt('企劃可以是班級或校內活動，不需要真的打工。')))
jh.append(sheet(JH_C, '第 7 站・八年級', '3 天冷靜清單', '能拆解行銷設計，用冷靜期和數學判斷要不要買。',
    tbl(['想要的東西', '價格', '第 1 天想要程度（1–5）', '第 3 天想要程度（1–5）', '決定'], 3) +
    tbl(['我看到的行銷設計', '例子'], fill=[['倒數計時、限量', ''], ['免運門檻', ''], ['轉蛋、抽卡（機率＿％，平均要抽幾次？）', '']]) +
    lines('網購 7 天猶豫期適用嗎？有哪些例外？', 2) + jhrub(*GEN) +
    alt('不需要真的購物，只要記錄「想要的東西」3 天的想要程度變化。')))
jh.append(sheet(JH_C, '第 8 站・九年級', '三代物價訪談單＋實質利率', '能說明通膨、實質利率與匯率對購買力的影響。',
    tbl(['東西', '祖父母那一代', '父母那一代', '現在', '漲了幾倍'], 4) +
    tbl(['', '數字', '出處（查詢日期）'], fill=[['最新消費者物價年增率', '', ''], ['一年期定存利率', '', ''], ['實質利率 ≈ 名目利率 − 通膨率', '', '']]) +
    lines('用 72 法則估計：物價每年上漲＿＿%，大約幾年會翻倍？', 2) + jhrub(*GEN) +
    alt('沒有長輩可以訪問時，改用老師提供的舊價格資料或圖書館舊報紙廣告。')))
jh.append(sheet(JH_C, '第 9 站・九年級', '一次投入 vs 定期定額試算表', '能比較兩種做法在上漲、下跌和沒回來時的結果，說明風險、分散與成本。',
    '<p class="note">📌 價格是虛構的，這張單只用來比較做法，<b>不是投資建議</b>；未成年人開證券戶需法定代理人同意。</p>' +
    tbl(['月份', '1', '2', '3', '4', '5', '6'], fill=[['價格（元）', '', '', '', '', '', '']]) +
    tbl(['做法', '總投入', '買到單位數', '平均成本', '最後價值', '報酬率'], fill=[['一次投入 6,000', '', '', '', '', ''], ['每月 1,000 定期定額', '', '', '', '', '']]) +
    lines('如果最後價格比第 1 個月低，兩種做法各怎樣？單押一檔和分散買有什麼差別？', 3) +
    lines('「保證獲利」的投資訊息，為什麼要特別小心？', 2) + jhrub(*GEN) + alt('全部在課堂完成即可，不需要家裡有投資經驗。')))
jh.append(sheet(JH_C, '第 10 站・九年級', '發票稅額計算單＋一張發票的旅行', '能算出營業稅，說明稅收和勞健保怎麼變成公共服務。',
    tbl(['發票上的商品', '含稅金額', '營業稅（5%）約多少', '算式'], 4) +
    lines('這些稅最後可能用在哪些公共服務？（可查縣市預算）', 3) +
    lines('勞健保保障了哪些人？如果沒有會怎樣？', 2) + jhrub(*GEN) +
    alt('使用老師提供的發票範例即可，不需要自家發票。')))
jh += tools(JH_C, ['用機會成本說明選擇', '用比例做預算並先存後花', '比較單利與複利', '算出循環利息的代價', '辨識詐騙與人頭帳戶陷阱', '說明打工權益與損益兩平', '比較一次投入與定期定額的風險'], JH_LV)

CSS = '''
@page{size:A4;margin:12mm 13mm}
*{box-sizing:border-box}
body{margin:0;background:#EEF3EC;font-family:"PingFang TC","Microsoft JhengHei","Noto Sans TC",sans-serif;color:#1F2A1D;line-height:1.5}
.top{max-width:210mm;margin:0 auto;padding:18px 16px 4px}
.top h1{font-size:1.5rem;margin:0 0 6px}
.top p{margin:4px 0;color:#4A5A46}
.top a{color:#1E6AB0}
.top .btn{display:inline-block;margin:8px 8px 0 0;padding:8px 16px;border-radius:12px;background:#2E9E4F;color:#fff;text-decoration:none;font-weight:700;border:0;font-size:1rem;cursor:pointer}
.toc{columns:2;font-size:.95rem;margin:8px 0}
.sheet{width:184mm;min-height:270mm;margin:14px auto;background:#fff;padding:10mm 11mm 8mm;display:flex;flex-direction:column;box-shadow:0 4px 18px rgba(0,0,0,.08);border-radius:6px}
header{border-bottom:2px solid #2E9E4F;padding-bottom:6px;margin-bottom:6px}
.tag{display:inline-block;font-size:.8rem;font-weight:700;color:#22763B;background:#DDF4E2;border-radius:999px;padding:1px 10px}
h2{font-size:1.35rem;margin:4px 0}
h3{font-size:1.02rem;margin:10px 0 4px}
.who{font-size:.9rem;color:#333}
.goal{margin:4px 0 6px;font-size:.95rem;font-weight:700;color:#22763B}
.body{flex:1}
table.ws{width:100%;border-collapse:collapse;margin:6px 0;font-size:.88rem}
table.ws th,table.ws td{border:1px solid #9DB59A;padding:4px 6px;height:8.5mm;vertical-align:top}
table.ws th{background:#EEF7EF;height:auto;text-align:left}
.lbl{font-size:.9rem;font-weight:700;margin-top:8px}
.ln{border-bottom:1px solid #9DB59A;height:8mm}
.bx{border:1px dashed #9DB59A;border-radius:6px;margin-top:4px;background:repeating-linear-gradient(0deg,transparent 0 4.9mm,#EEF3EC 4.9mm 5mm)}
.note{font-size:.86rem;background:#FFF7E8;border:1px solid #F1DFC0;border-radius:6px;padding:4px 8px;margin:6px 0}
.chk{list-style:none;padding:0;margin:6px 0;font-size:.92rem}
.card3{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:8px 0;font-size:.9rem}
.card3 div{border:1.5px solid #2C8BDD;border-radius:8px;padding:6px 8px;min-height:20mm}
.rub{margin-top:8px;font-size:.8rem;border:1px solid #CFE0CB;border-radius:6px;padding:5px 7px;background:#F8FBF7}
.rub .lv{display:grid;grid-template-columns:repeat(4,1fr);gap:4px;margin-top:3px}
.rub i{display:block;font-style:normal;font-weight:700;color:#22763B}
.alt{margin-top:6px;font-size:.8rem;color:#5A4A1E;background:#FFFBEF;border-left:3px solid #E5B04D;padding:4px 8px}.alt{display:flex;gap:8px;align-items:center}.alt-t{flex:1}.pqr{flex:none;display:flex;align-items:center;gap:4px;font-size:.62rem;line-height:1.25;color:#5A4A1E}.pqr svg{width:15mm;height:15mm;display:block}
footer{margin-top:8px;padding-top:4px;border-top:1px solid #ddd;font-size:7.5pt;color:#888;text-align:center}
@media print{body{background:#fff}.top{display:none}.sheet{width:auto;min-height:0;height:271mm;margin:0;padding:0;box-shadow:none;border-radius:0;page-break-after:always;break-after:page}.sheet:last-of-type{page-break-after:auto;break-after:auto}}
'''

def page(course, sheets, intro, back, pdf):
    names = []
    import re
    for s in sheets:
        m = re.search(r'<span class="tag">(.*?)</span><h2>(.*?)</h2>', s)
        names.append(f'{m.group(1)}：{m.group(2)}')
    toc = ''.join(f'<li>{n}</li>' for n in names)
    return f'''<!DOCTYPE html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<!-- 原始碼數位指紋｜原創設計者：陳靜姿校長｜官方源頭：https://chancey58-spec.github.io/money-garden/｜CC BY-NC-SA 4.0｜CHANCEY-MONEY-GARDEN-2026-ORIGINAL -->
<title>{course}｜學習單包</title>
<meta name="description" content="{course}可列印學習單包：各站實作任務學習單、自我檢核規準與替代做法，另附單元自評表、同儕互評表與參與檢核表。陳靜姿校長製作，CC BY-NC-SA 4.0。">
<link rel="canonical" href="https://chancey58-spec.github.io/money-garden/{back}worksheets.html">
<style>{CSS}</style></head><body>
<div class="top"><h1>📝 {course}｜學習單包</h1>
<p>{intro}</p>
<p>每張學習單都附「自我檢核」等級與<b>替代做法</b>：沒有零用錢、家裡不方便或沒有大人陪伴的孩子，也能完成並同樣計分。</p>
<a class="btn" href="{pdf}">⬇️ 下載 PDF</a><button class="btn" type="button" onclick="print()">🖨️ 直接列印</button><a class="btn" style="background:#1E6AB0" href="handbook.html">📘 回到教師手冊</a>
<ol class="toc">{toc}</ol></div>
{''.join(sheets)}
</body></html>'''

for folder, course, sheets, intro in [('elementary', ES_C, es, '國小五年級 10 站實作任務學習單（每站一張）與 3 種評量工具，共 13 張，A4 直式。'),
                                       ('jh', JH_C, jh, '國中七到九年級 10 站實作任務學習單（每站一張）與 3 種評量工具，共 13 張，A4 直式。')]:
    out = page(course, sheets, intro, folder + '/', 'worksheets.pdf')
    (MG / folder / 'worksheets.html').write_text(out, encoding='utf-8', newline='')
    print('wrote', folder, len(sheets))
