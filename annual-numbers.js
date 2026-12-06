/* 金錢的秘密基地・年度數字表
   每年 1 月檢查一次（步驟見 README.md「每年 1 月的數字檢查」）。
   國中版與家長版的遊戲文字都從這裡讀數字；手冊等靜態頁面的數字請一併搜尋更新。 */
window.MG_NUM = {
  asOf: '2026 年 12 月',          // 數字最後確認的時間
  year: 2026,                      // 目前題目採用的年度
  wageH: 196,                      // 最低工資：時薪（元）
  wageM: 29500,                    // 最低工資：月薪（元）
  cardRateCap: 15,                 // 信用卡循環利率上限（%）
  vat: 5,                          // 營業稅（%）
  taxLow: 5,                       // 綜合所得稅最低稅率（%）
  next: { year: 2027, wageH: 205, wageM: 30900, status: '勞動部審議通過，待行政院核定' }
};
window.MG_NUM.note = '（數字更新至 ' + MG_NUM.asOf + '；' + MG_NUM.next.year + ' 年起預計調為時薪 ' + MG_NUM.next.wageH +
  ' 元、月薪 ' + MG_NUM.next.wageM.toLocaleString('en-US') + ' 元，' + MG_NUM.next.status + '）';
