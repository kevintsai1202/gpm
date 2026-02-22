<!-- Slide number: 1 -->
# GPM Training GuideSession 4-GPM流程管理
2020

### Notes:

<!-- Slide number: 2 -->
# GPM 流程管理
04
MCD流程開單
MCD流程設定
MCD流程審核
MCD自動開單

### Notes:

<!-- Slide number: 3 -->
# 審核流程設定-MCD審核站別概念
供應商宣告

審核流程A

MCD
Release

![](images/GoogleShape102p3.png)

![](images/GoogleShape91p3.png)

![](images/GoogleShape92p3.png)
IQA部門
Sunny
Nick
James

Hank(COC)

![](images/GoogleShape97p3.png)

Sam(COC)
3
2
1
MCD
審核流程B

![](images/GoogleShape104p3.png)

![](images/GoogleShape99p3.png)

![](images/GoogleShape95p3.png)
COC部門
Sam
Sandy
Hank
MCD
Sunny(IQA)

1
2

### Notes:

<!-- Slide number: 4 -->
# 審核流程設定-MCD審核站別
By [Flow Condition] 定義流程
審核流程A

![](images/GoogleShape131p4.png)
使用者帳號指定

![](images/GoogleShape124p4.png)
IQA部門

Sunny
Nick
James

![](images/GoogleShape126p4.png)

![](images/GoogleShape127p4.png)
Sam(COC)
Hank(COC)
By [Organization] 定義部門

### Notes:

<!-- Slide number: 5 -->
# 審核流程設定-MCD審核站別
審核流程A

![](images/GoogleShape153p5.png)

![](images/GoogleShape150p5.png)
IQA部門
Sunny
Nick
James
By [Flow Condition] 定義流程

![](images/GoogleShape151p5.png)
Sam(COC)

![](images/GoogleShape138p5.png)
By [Organize] 定義部門
使用者帳號指定

### Notes:

<!-- Slide number: 6 -->
# 審核流程設定-[Flow Condition] 新增設定操作
Flow Condition為流程設定依據通常因不同廠區或不同事業處會有不同的料件審核流程。
Flow Condition為部門下之一子類別

![](images/GoogleShape163p6.png)

![](images/GoogleShape164p6.png)
3

1
2

### Notes:

<!-- Slide number: 7 -->
# 審核流程設定-[Flow Condition] 新增設定操作(續)

![](images/GoogleShape177p7.png)
1
2

![](images/GoogleShape175p7.png)
務必將部門辨別選擇為Flow Condition

儲存結果後，即新增完成

### Notes:

<!-- Slide number: 8 -->
# 審核流程設定-[Organization] 新增設定操作
以Organize屬性為流程審核部門之依據,名稱也可以是帳號所依屬的組織部門。

![](images/GoogleShape189p8.png)
1
5

![](images/GoogleShape192p8.png)

2
維護部門代號與名稱
4
3
選擇【Organize】物件
狀態設定為【Active】

### Notes:

<!-- Slide number: 9 -->
# 審核流程設定-[Organization] 新增設定操作(續)
以Organize屬性為流程審核部門之依據,名稱也可以是帳號所依屬的組織部門。

1

![](images/GoogleShape207p9.png)
進入使用者頁面

![](images/GoogleShape208p9.png)
3
2

點擊新增加入使用者
選擇使用者

4

![](images/GoogleShape209p9.png)
已加入使用者, 按【儲存】

### Notes:

<!-- Slide number: 10 -->
# 審核流程設定-設定流程站別
表單分類
Flow Condition
Flow Steps

![](images/GoogleShape245p10.png)
TW-1

HSF
TW-2

CN

![](images/GoogleShape225p10.png)
1
分類選HSF, Flow 選之前新增的TW-1
2
選擇流程相關資訊
預設會有兩個站別(供應商申報及Release)

### Notes:

<!-- Slide number: 11 -->
# 審核流程設定-流程站別定義與設定

![](images/GoogleShape256p11.png)
5.可再重覆步驟新增站別,完成後按【儲存】
1
1.按【新增一列】可於Supplier Declaration 與Release之間加入站別
5
2.設定簽核部門(剛剛設定的Organize)
2
4
3
4.其他設定如是否Approve後通知供應商等等
3.或依帳號設定

### Notes:

<!-- Slide number: 12 -->
# 審核流程設定-流程站別定義與設定(解釋)

![](images/GoogleShape272p12.png)
簽核者 & 簽核部門需擇一設定，若都有設定的狀況下，廠商送審時只會發信通知簽核部門人員。
簽核者：站別的審查人員，只可設定一位審查者，若要設定多位審查者，需設定簽核部門。
簽核部門：站別的審查部門，部門中的所有人員都擁有該站別的審查權限。
通知供應商：單一站別核准後是否通知供應商。
退件重新審查：退件至廠商端後，廠商再重新送審時是否從第一站開始審查。
狀態：設定站別的有效狀態，設定為No的站別會跳過該站別。
退件回上一站：退件時不直接退回供應商，而是退回上一審查站別，若退件站別已是第一站，則會將宣告單直接退回廠商端。

### Notes:

<!-- Slide number: 13 -->
# 審核流程設定-總結
固定站別
固定站別

MCD
Release
供應商宣告

審核流程A

![](images/GoogleShape292p13.png)

![](images/GoogleShape296p13.png)

![](images/GoogleShape290p13.png)

![](images/GoogleShape291p13.png)
CE部門

Sunny
Nick
James

Sam(DC)
Hanks(DC)
MCD
2
3
1
Flow Condition
1.審核站別設定審核部門者，則系統將通知(Email)該部門所有成員進行審核。
2. And  3. 審核站別設定審核帳號者，則系統將通知(Email)該帳號進行審核。

### Notes:

<!-- Slide number: 14 -->
# 4.2. MCD流程管理- 流程啟動

### Notes:

<!-- Slide number: 15 -->
# MCD開單- 建立零件宣告
By Part 發出MCD request 給供應商進行宣告(申報)
887-9035590-409
AVL

Vendor 1

![](images/GoogleShape337p15.png)
規範：RoHS

![](images/GoogleShape333p15.png)

![](images/GoogleShape334p15.png)
887-9035580-404
AVL

Vendor 2

![](images/GoogleShape338p15.png)
規範：HF

![](images/GoogleShape335p15.png)

![](images/GoogleShape336p15.png)

Vendor 3

![](images/GoogleShape339p15.png)
887-9035570-431
AVL
規範：RoHS + HF

### Notes:

<!-- Slide number: 16 -->
# MCD開單-依零件開單
建立零件宣告操作 Step 1
2

![](images/GoogleShape347p16.png)

![](images/GoogleShape346p16.png)
1

### Notes:

<!-- Slide number: 17 -->
# MCD開單-依零件開單(續)
建立零件宣告操作 Step 2

![](images/GoogleShape356p17.png)

Flow Condition, 若使用者權限只有單一選項, 會預設帶出。
設定預計完成時間，此時間到期，系統將會發出催繳信件給MCD流程當站負責人。
Memo：誰可以選擇流程，請見下頁使用者部門設定說明。

預計完成時間.系統預設為開單日起算.供應商一個月內需回覆

### Notes:

<!-- Slide number: 18 -->
# MCD開單-依零件開單(續)
建立零件宣告操作 Step 3

![](images/GoogleShape369p18.png)
選擇此次MCD Request要規範的法規。

### Notes:

<!-- Slide number: 19 -->
# MCD開單-依零件開單
建立零件宣告操作 Step 4
要宣告的料件。
可輸入料號or供應商代碼查詢。

![](images/GoogleShape377p19.png)

### Notes:

<!-- Slide number: 20 -->
# MCD開單-依零件開單
建立零件宣告操作 Step 5

![](images/GoogleShape387p20.png)

![](images/GoogleShape389p20.png)

![](images/GoogleShape388p20.png)

### Notes:

<!-- Slide number: 21 -->
# MCD開單- 建立產品宣告
By 成品篩選Part List 發出 MCD request 給供應商進行宣告(申報)
887-900008-001
規範：RoHS

Vendor 1

![](images/GoogleShape417p21.png)

![](images/GoogleShape413p21.png)
887-9035590-409

![](images/GoogleShape414p21.png)
AVL

Vendor 2

![](images/GoogleShape418p21.png)

![](images/GoogleShape415p21.png)

![](images/GoogleShape416p21.png)
887-9035580-404
AVL

Vendor 3

![](images/GoogleShape419p21.png)
887-9035570-431
AVL

### Notes:

<!-- Slide number: 22 -->
# MCD開單-依產品開單
建立產品宣告操作 Step 1

![](images/GoogleShape431p22.png)

![](images/GoogleShape429p22.png)
2
1
流程解說畫面

### Notes:

<!-- Slide number: 23 -->
# MCD開單-依產品開單(續)
建立產品宣告操作 Step 2

![](images/GoogleShape440p23.png)

Flow Condition, 若使用者權限只有單一選項, 會預設帶出。
設定預計完成時間，此時間到期，系統將會發出催繳信件給MCD流程當站負責人。

預計完成時間.系統預設為開單日起算.供應商一個月內需回覆

### Notes:

<!-- Slide number: 24 -->
# MCD開單-依產品開單(續)
建立產品宣告操作 Step 3

![](images/GoogleShape452p24.png)
選擇此次MCD Request要規範的法規。

### Notes:

<!-- Slide number: 25 -->
# MCD開單-依產品開單
建立產品宣告操作 Step 4-1
若不知[成品/半成品] 料號可利用搜尋功能瀏覽。

![](images/GoogleShape461p25.png)

![](images/GoogleShape463p25.png)
選取欲開單的成品

### Notes:

<!-- Slide number: 26 -->
# MCD開單-依產品開單
建立產品宣告操作 Step 4-2
直接輸入成品/半成品料號，按【Get BOM】展開並列出BOM結構內所有的料號，選擇此次MCD Request要宣告的料件。

![](images/GoogleShape472p26.png)

### Notes:

<!-- Slide number: 27 -->
# MCD開單-依產品開單
建立產品宣告操作 Step 5

![](images/GoogleShape481p27.png)

![](images/GoogleShape483p27.png)

![](images/GoogleShape482p27.png)

### Notes:

<!-- Slide number: 28 -->
# 4.3. MCD流程管理- 審核

### Notes:

<!-- Slide number: 29 -->
# MCD流程管理-MCD審核
流程中設定的人員或部門
更新待審清單：刷新待審清單 (重新整理畫面)。
核准：核准「選項」為勾選的MCD。
退件：退件「選項」為勾選的MCD。
歷史記錄：查詢MCD審核的記錄。
查詢MCD資訊：開啟MCD細部資訊。
轉單至代理人：將MCD轉單至其它人員代為審查。(需先在下面欄位設定代理人)
Mail 通知審核者

![C:\Program Files\Microsoft Office\MEDIA\CAGCAT10\j0240719.wmf](images/GoogleShape499p29.png)

![](images/GoogleShape505p29.png)

![](images/GoogleShape504p29.png)

### Notes:

<!-- Slide number: 30 -->
# MCD流程管理-MCD審核

![](images/GoogleShape514p30.png)
可填寫訊息給下一站檢視或退回供應商(只有審核一站時)

範例：1.測試報告請更正。2.SDS資料請更正，第xx節，第xx項。3.成分組成「xxxx」請改正。QA ：Allison

選擇核准或退件理由

### Notes:

<!-- Slide number: 31 -->
# MCD流程管理-轉發給代理人

![](images/GoogleShape527p31.png)
2
點擊【轉單至代理人】

1

選擇欲轉單的代理人

![](images/GoogleShape526p31.png)

轉單完成後,MCD不會從清單消失,並會顯示轉單至何人,及設定人員(轉單者)

![](images/GoogleShape534p31.png)

### Notes:

<!-- Slide number: 32 -->
# 4.4. MCD自動開單

### Notes:

<!-- Slide number: 33 -->
# MCD自動開單

![](images/GoogleShape550p33.png)
MCD編碼字首：
     此編碼可做為自動MCD開單識別的依據。
Ex:MCD單號預設為MDO-201310-XXXXX，若設定「MCD編碼字首為TS」，則由此規則開出的MCD其單號編碼則為TSMDO-201310-XXXXX。
料件規則：只有符合料件規則設定的料件才自動開單。最後一個設定為NONE。
供應商規則：只有符合供應商規則設定的料件才會自動開單。
法規編號：設定開單時所使用的法規。
流程：設定供應商回覆後審查的流程。
是否啟用：未啟用的規則在系統自動開單時不會納入開單條件。

### Notes:

<!-- Slide number: 34 -->
# 課後重點提示
Section 4 –Lab:請嘗試建立MCD流程.並將此流程之審查流程建立、在建立之前請確認部門資料、使用者是否皆已建立完畢

MCD狀態：
Approve (已核准)
Cancel (取消)
In Process (廠商維護中)
Reject (退件)
Review (審查中)

### Notes:

<!-- Slide number: 35 -->
# The EndThanks.

### Notes: