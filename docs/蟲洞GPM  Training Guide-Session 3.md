<!-- Slide number: 1 -->
# GPM Training GuideSession 3-GPM資料匯入
2020

### Notes:

<!-- Slide number: 2 -->
# GPM 資料匯入
03
GPM各項主檔資料說明
主檔資料匯入功能說明
主檔資料查詢
如已透過系統整合方式匯入ERP或PLM中料號及供應商資料,
則可略過本章節匯入工作,僅作為練習即可

### Notes:

<!-- Slide number: 3 -->
# Green Data Structure
Series Parts

Vendor

Compliance Check
IPN 1A
IPN 1B
A-BU

MPN

Sub Part

Homogeneous

Substances

IPN 2
B-BU
IPN-Internal P/N
MPN-Manufacturer P/N
Import Data

### Notes:

<!-- Slide number: 4 -->
# Section 3: 料號匯入AVL對照
料件基本資訊匯入
AVL: 料件與供應商關係維護
BOM關係匯入

### Notes:

<!-- Slide number: 5 -->
# 料號匯入AVL對照
料號匯入的各主檔欄位列表
打勾者為必要匯入資料的欄位
料號(首頁)
料件編號
內部料件描述
建立人員
建立時間
檢驗需求
單位
重量
BU
廠區
料號(AVL)
內部料件編號
供應商代碼
供應商名稱
電子信箱
公司型態
廠區
聯絡人
建立日期
建立人員
合格狀態
供應商狀態
注意: 匯入料號前應先建立供應商主檔,否則AVL關係將無法正確建立.

![](images/GoogleShape143p5.png)

![](images/GoogleShape144p5.png)

![](images/GoogleShape145p5.png)

![](images/GoogleShape146p5.png)

### Notes:

<!-- Slide number: 6 -->
# 代理商主檔建立
代理商主檔建立的各欄位列表
打勾者為必要匯入資料的欄位
代理商(首頁)
代理商號碼
代理商名稱
代理商狀態
國家
郵遞區號
州
聯絡人
電話
傳真
電子信箱
網頁位置
公司地址
建立日期
建立人員

![](images/GoogleShape154p6.png)
說明：代理商狀態必須設定為Active，該代理商資訊才可為系統所使用，如果該欄位為空白或其他值，則系統將無法存取並通知該代理商。

![](images/GoogleShape155p6.png)
Active

### Notes:

<!-- Slide number: 7 -->
# 供應商主檔建立操作畫面及步驟(1)
先進入Excel Integration後，下載廠商匯入範本

![](GoogleShape164p7.jpg)

![](images/GoogleShape165p7.png)
2

1

### Notes:

<!-- Slide number: 8 -->
# 供應商主檔建立操作畫面及步驟(2)
1.於Excel中編輯頁面輸入廠商資訊。

![](images/GoogleShape179p8.png)
1.

![](images/GoogleShape176p8.png)

2.選擇剛剛編輯好的Excel後，上傳檔案。

### Notes:

<!-- Slide number: 9 -->
# 料件匯入操作畫面及步驟(1)
先進入Excel Integration後，下載料件匯入範本

![](images/GoogleShape190p9.png)

![](images/GoogleShape192p9.png)
2

1

### Notes:

<!-- Slide number: 10 -->
# 料件匯入操作畫面及步驟(1)
1.於Excel中編輯頁面輸入料號主檔資訊。

![](images/GoogleShape203p10.png)

![](images/GoogleShape204p10.png)
目的：在GPM系統中建立中心廠內部料號，提供盤查供應商作業(MCD流程)與未來法規符合分析之用。

### Notes:

<!-- Slide number: 11 -->
# 料件匯入操作畫面及步驟(2)
2.料號匯入(AVL)：料件與供應商對應

![](images/GoogleShape230p11.png)
Example

![](images/GoogleShape228p11.png)
3. 提供實驗室檢測資料
中心廠

目的：在GPM系統中建立料號與供應商之間的對應，提供盤查供應商作業(MCD流程)之用 。
Supplier 1
2. 向他買
Z-001
1. 料號向誰買？
Supplier 2

![](images/GoogleShape229p11.png)
2. 向他買
3. 提供實驗室檢測資料

### Notes:

<!-- Slide number: 12 -->
# 料件匯入操作畫面及步驟(3)-完成
3.料號匯入(產品結構)：料件BOM結構建立

![](images/GoogleShape239p12.png)

![](images/GoogleShape235p12.png)

![](images/GoogleShape242p12.png)

目的：在PECM系統中建立成品料號與內部料號之間的對應，提供未來法規符合分析之用或客戶報表產出之用。
編輯完Excel後，上傳檔案，
成功後會跳Import Data Done!!

### Notes:

<!-- Slide number: 13 -->
# 主檔資料查詢

![](images/GoogleShape251p13.png)

![](images/GoogleShape253p13.png)
輸入查詢項目
2
1

如查詢條件不完整，則查詢欄可在名稱後輸入%做模糊查詢

### Notes:

<!-- Slide number: 14 -->
# GPM使用者帳號快速匯入操作步驟
1.內部使用者帳號批次匯入

![](images/GoogleShape264p14.png)
3.點擊瀏覽選擇完成之清單，並點擊【上傳檔案】匯入資料，完成。
3

1
2.使用範本自行建立帳號清單及勾選預設權限群組。
2

![](images/GoogleShape267p14.png)

### Notes:

<!-- Slide number: 15 -->
# 總結
請嘗試手動匯入供應商
請嘗試手動匯入料號+AVL，並在此流程完成後查詢(驗証)是否皆已建立完成

### Notes:

<!-- Slide number: 16 -->
# The EndThanks.

### Notes: