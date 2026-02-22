<!-- Slide number: 1 -->
# GPM Training GuideSession 2-GPM綠色規則管理
2020

### Notes:

<!-- Slide number: 2 -->
# GPM 綠色規則管理
02
化學物質管理
法規/綠色規範管理
拆解規則管理
必要檢測規則管理

### Notes:

<!-- Slide number: 3 -->
# 綠色規則管理
GPM系統上為了管理好不同客戶的綠色規範、不同零件的拆解組成, 必須定義好規則, 才不致讓廠商輸入錯誤資料, 或對於超標/合格誤判, 而這些規則分述如下：
1.針對化學物質測試值作超標與否的判定規則：
國際法規
RoHS, HF, SVHC….- 此部分資料已預設於系統
內部綠色規範
ABC001
客戶綠色規範
 如HP綠色規範 General Specification for the Environment (GSE)
2.拆解規則
定義何種零件應該拆解成何種均勻材質(定義請參考下頁)的規則
3.必要檢測物質
定義各種拆解均勻物質必須檢測的化學物質

### Notes:

<!-- Slide number: 4 -->
# 均勻物質(Homogeneous)定義
| RoHS2.0（2011/65/ EU）限制物質 | 濃度限值 |
| --- | --- |
| 鉛（Pb）的 | 0.10% |
| 汞（Hg）的 | 0.10% |
| 鎘（Cd）的 | 0.01% |
| 六價鉻（六價鉻） | 0.10% |
| 多溴聯苯（PBB） | 0.10% |
| 多溴二苯醚（PBDE） | 0.10% |
|  |  |
| RoHS2.0 ((EU)2015/863新增)限制物質 | 濃度限值 |
| 鄰苯二甲酸二（2-乙基己基）酯（DEHP） | 0.10% |
| 鄰苯二甲酸甲苯基丁酯（BBP） | 0.10% |
| 鄰苯二甲酸二丁基酯（DBP） | 0.10% |
| 鄰苯二甲酸二異丁酯（DIBP） | 0.10% |
RoHS 2.0（2011/65/ EU）
RoHS 2.0（2015/863）
歐盟於2015年6月4日正式公告RoHS（recast）禁用物質清單（Annex II）新增下列四項鄰苯二甲酸酯：
鄰苯二甲酸二(2-乙基己基)酯 (DEHP) 、鄰苯二甲酸丁酯苯甲酯 (BBP) 、鄰苯二甲酸二丁酯 (DBP) 、鄰苯二甲酸二異丁酯 (DIBP)
歐盟成員國必須在2016年12月31日前將指令轉化為國家法令。執行日期為2019年7月22日所有輸歐電子電器產品均需滿足該限制要求（醫療設備和監控儀器2021年7月22日）。
均質物料的定義
指一物料無法再以機械方法拆解成單一均質物料。
以下為電解電容拆解成各項均勻物質的範例(來源為JIG)

![Noname.tif](images/GoogleShape89p4.png)

### Notes:
無鹵(Halogen Free)
氯(Cl)900 ppm
溴(Br)900 ppm
氯(Cl)+ 溴(Br)1500 ppm

<!-- Slide number: 5 -->
# 必要檢測物質定義

![Noname.tif](images/GoogleShape97p5.png)

端子為金屬類, 一般須檢測Pb, Cd, Hg, Cr6+

本體為塑膠類, 一般須檢測除了四項外, 需再測試PBB, PBDEs
而依不同均勻物質分類定義好必要檢測物質項目後, 供應商填寫MCD時, 系統才能要求廠商填寫內部必要的資訊, 避免到審核人員才去檢查又要退件的麻煩

### Notes:

<!-- Slide number: 6 -->
# 各種綠色規則關聯說明
化學物質上限值
排外條款
必要提供檔案

法規/綠色規範

Part對應
Component Type
從Component Type對應到Homogeneous Material
必要檢測化學物質項目

1
料件拆解規則

內部料件

2

申報時會展開要求法規的化學物質, 以及拆解規則來要求廠商
要求廠商申報MCD組成及化學物質成分
‹#›

### Notes:

<!-- Slide number: 7 -->
# 綠色規範建立流程
End
N
Start
New
Substance?
新增化學物質
CE
Close
Y
準備客戶綠色規範
PM/Sales
Y
New
Spec?
維護排外條款
必要檔案設定
上載法規檔案
維護限制化學物質
新增規範
CE
N
CE
CE
CE
End

排外條款設定
進入【法規】->【排除條款】頁面
新增欲限制的排外條款
可先按【儲存】
必要檔案設定
1.進入【法規】->【必要檔案設定】頁面
2. 按【新增一列】
3. 設定文件類型及名稱
4. 可先按【儲存】

進入【法規】->【物質成分】頁面
新增欲限制的化學物質
設定上限值(可依均勻物質設定)
進入【HSF管理】->【MCD規則設定】->【法規設定】
方法一：
按【新增】法規
方法二：
選擇複製法規
按法規上的【複製】即可複製此法規再進行內容測試
進入【法規】->【附件】頁面
點擊【上載檔案】
 維護檔案敘述等欄位

### Notes:

<!-- Slide number: 8 -->
# Section 2-1:化學物質管理
化學物質主檔說明
法規設定說明

### Notes:

<!-- Slide number: 9 -->
# 新增化學物質

End
N
Start
New
Substance?
新增化學物質
CE
Close
Y
準備客戶綠色規範
PM/Sales
Y
New
Spec?
維護排外條款
必要檔案設定
上載法規檔案
維護限制化學物質
新增規範
CE
N
CE
CE
CE
End
說明：物質狀態必須設定為Active，該物質資訊才可為系統所使用，如果該欄位為空白或其他值，則系統將無法辨識該物質。

打勾者為必要欄位(系統旁有*顯示)
物質資訊主檔頁面
物質名稱
描述
物質類別
物質狀態
物質編號(JIG No.)
CAS No.
物質分級
類型
設定規則
物質縮寫

![](images/GoogleShape197p9.jpg)

![](images/GoogleShape202p9.jpg)
Active

![](images/GoogleShape198p9.jpg)

![](images/GoogleShape203p9.jpg)

![](images/GoogleShape205p9.jpg)
‹#›

### Notes:

<!-- Slide number: 10 -->
# 物質資訊
維護物質資訊，進入主檔資訊--->物質資訊中維護

![](images/GoogleShape249p10.png)

![](images/GoogleShape250p10.png)

1
2
本頁面亦可輸入關鍵字搜尋已存在的化學物質

### Notes:

<!-- Slide number: 11 -->
# 新增物質資訊
接上步驟按完【新增】後可於下畫面輸入化學物質屬性

![](images/GoogleShape260p11.png)
Active
Inactive
Mixture
Substance
設定是否出現在必要化學物質之設定頁面Yes/No

### Notes:

<!-- Slide number: 12 -->
# 新增物質資訊
維護完畢後按【儲存】

![](images/GoogleShape273p12.png)

一般輸入簡易物質名稱
輸入更清楚的描述
JIG分類
JIG類型

### Notes:

<!-- Slide number: 13 -->
# 法規設定—法規主檔
End

N
Start
New
Substance?
新增化學物質
CE
Close
Y
準備客戶綠色規範
PM/Sales
Y
New
Spec?
維護排外條款
必要檔案設定
上載法規檔案
維護限制化學物質
新增法規規範
CE
N
CE
CE
CE
End
法規主檔各頁面(說明打勾者為必要欄位)

(物質成分)
物質清單

均質類別
規範值(PPM)
(首頁)
法規編號
法規名稱
法規類型
狀態
描述
報告有效期間(月)
(必要檔案設定)
文件類型
檔案名稱
檔案索引
檔案描述
收集方式
是否啟用
(排外條款)
條款編號
條款描述
物質編號
物質名稱
有效時間
備註
(自訂屬性)
均質預設法規
物質盤查方式
是否同時盤查SVHC

![](images/GoogleShape338p13.jpg)

![](images/GoogleShape296p13.jpg)

![](images/GoogleShape340p13.jpg)

![](images/GoogleShape339p13.jpg)

![](images/GoogleShape298p13.jpg)

![](images/GoogleShape341p13.jpg)

![](images/GoogleShape299p13.jpg)

![](images/GoogleShape342p13.jpg)

![](images/GoogleShape300p13.jpg)

![](images/GoogleShape343p13.jpg)

### Notes:

<!-- Slide number: 14 -->
# 法規中限制物質上限值說明
限用物質一般設定
RoHS Spec.
Halogen Free
Pb
Cd
Hg
Cr6+
PBB
PBDE
Br
Cl
1000
100
1000
1000
1000
1000
900
900
加入材質管制設定
RoHS Spec.
Pb
Cd
Hg
Cr6+
PBB
PBDE
coating
battery
Else
1000
100
1000
1000
1000
0
500
1000
設定均質類別
‹#›

### Notes:

<!-- Slide number: 15 -->
# 法規設定
點選HSF管理，進入MCD規則設定--->法規設定

![](images/GoogleShape397p15.png)

![](images/GoogleShape398p15.png)

1
2

### Notes:

<!-- Slide number: 16 -->
# 法規設定-新增法規畫面

![](images/GoogleShape409p16.png)

分成內部規範/客戶規範/政府法規/IQC法規
必需確認狀態為Active
報告有效期間的運用：供應商申報時所附載的實驗室檢測報告，透過此設定規範限制其上傳的測試報告有效期間。

### Notes:

<!-- Slide number: 17 -->
# 法規設定-自訂屬性

![](images/GoogleShape420p17.png)
均質預設法規-
YES：會套用在供應商均質維護自行先填均質的檢核功能。
NO：不套用在均質維護上檢核
物質盤查方式
需送檢測：含有哪些有害物質需送第三方檢測。
回報是否含有：只需回報是否含有。
是否同時盤查SVHC, 當設為Yes後,則表示此規範須與另一個有設為SVHC狀態的法規會相關連,盤查項目會連動。

### Notes:

<!-- Slide number: 18 -->
# 法規設定-物質成分

![](images/GoogleShape433p18.png)
1
2. 輸入查詢關鍵字 (如compound)後按【搜尋】

![](images/GoogleShape437p18.png)
1. 按【新增一列】新增限制之化學物質
2
4

3. 勾選要加入的物質
3
4. 按【選取】

### Notes:

<!-- Slide number: 19 -->
# 法規設定操作-物質成分

![](images/GoogleShape451p19.png)
若同一物質針對不同材質規範不同上限值, 可再新增一列化學物質, 點擊均質按鍵後挑選設定。
設定各項物質之上限值

### Notes:

<!-- Slide number: 20 -->
# 法規設定-排外條款

![](images/GoogleShape462p20.png)
新增或刪減排外條款
1

2
編輯條款內容。
若排外條款有限制日期可輸入有效期限。

### Notes:

<!-- Slide number: 21 -->
# 法規設定-必要檔案設定
法規的維護，必要檔案設定的維護畫面：
規範供應商進行料件申報時，一定要上載的文件。

![](images/GoogleShape476p21.png)
勾選者代表此項規則生效（Active）。
系統內使用者設定的文件蒐集方式
設定為Homogeneous代表每個供應商料件都要附文件
設定為MPN代表每個中心廠料件僅需附一份此文件。
手動輸入顯示名稱，代表供應商網站會看到的要求文件名稱。
Part Attachment type：系統內使用者設定的文件類別

### Notes:

<!-- Slide number: 22 -->
# 法規設定-儲存
維護完畢後按【儲存】即完成法規建立

![](images/GoogleShape491p22.png)

### Notes:

<!-- Slide number: 23 -->
# 法規-複製

![](images/GoogleShape498p23.png)
1

2
1. 點擊【複製】
2. 點擊【確定】確認複製

### Notes:

<!-- Slide number: 24 -->
# 法規設定-操作

![](images/GoogleShape509p24.png)
3
3.輸入法規編號後按【確定】
4.稍待後系統會出現複製成功訊息, 再按【確定】

### Notes:

<!-- Slide number: 25 -->
# 法規設定-操作

![](images/GoogleShape518p25.png)
5

5.稍後法規會自動refresh, 並顯示複製後的編號,此時可接著維護內容

### Notes:

<!-- Slide number: 26 -->
# 法規設定-法規版本
當法規有變更時，使用進階版本，更新舊有法規。

![](images/GoogleShape528p26.png)
1
2

3

![](images/GoogleShape533p26.png)

### Notes:

<!-- Slide number: 27 -->
# 法規設定-法規版本

![](images/GoogleShape541p27.png)
4

4.成功更新版本後舊版法規的狀態會顯示”Inactive”

### Notes:

<!-- Slide number: 28 -->
# 拆解規則說明
以下為IC半導體的拆解範例,因此再發送給廠商讓他們可正確回覆拆解項目前,我們須在系統設定好規則,有三個重點：
要讓GPM知道甚麼是IC?
當碰到IC類資料時, 均勻物質應該有哪些項目?
各個項目要測哪些化學物質?
因此花些時間在開始設定好規則後, 系統資料會正確, 系統可防呆, 減輕內部審核人員的loading

![](images/GoogleShape551p28.png)

### Notes:

<!-- Slide number: 29 -->
# 拆解規則說明

拆解規則功能是基於內部料件分類規則來拆解成對應之均勻物質
如下圖所示為IC之範例：
對應各項拆解均勻物質的必要檢測項目
(呈現在供應商網站為必填欄位)
Example
料件： Part No. = 903-123456-WHS
Part Type = IC
Pb      Cd      Hg    Cr6+   PBB    PBDE
(1000)  (100)  (1000) (1000)   (1000)   (1000)
IC
均勻物質名稱(均勻物質類別)

V
V
V
V
Module Resin(Plastic)
V
V

Lead Frame (Metal)
V
V
V
V
晶圓(Die)

V
V
V
V

V
V
Die Attach(Die Attach)
V
V

### Notes:

<!-- Slide number: 30 -->
# 拆解規則建立流程
Manual Process
End
N
GPM Process
新增均質類型
CE
New
Homogeneous?
Start
Y
準備內部拆解規則
CE
Y
驗證結果
CE
維護規則內容
CE
New
Green Rule?
設定必要檢測物質
CE
新增拆解規則
CE
Close

進入【 HSF管理】->【 MCD規則管理】->【均質類型設定】
1.進入【 清單】頁面
2.點擊【新增】後輸入欲新增的均質名稱
N
End

進入供應商網站, 選擇IC類的廠商登入後進行MCD申報
確認展開的均勻物質類別是否與設定相同
以上請參考T5-8-1執行

檢測物質設定
進入【檢測物質】頁面
點擊【新增一列】，查出欲必檢測的物質，並選取
勾選【需要檢測狀態】
按【儲存】

設定【 Component Type 】(例如選擇IC)
設定【料件規則】(例如Part No. START WITH 903 或 Part Type=“IC”
點擊挑選【均勻物質】
 按【儲存】

進入【HSF管理】->【MCD規則管理】->【綠色規則設定】
點擊【新增】,新增一項新的綠色規則
 輸入規則名稱及描述後按【儲存】

### Notes:

<!-- Slide number: 31 -->
# 均勻物質拆解
以下說明建立拆解規則的程序
均勻材質：均質類別與均質
料件規則與均質拆解
料件規則與必要檢測物質設定

內部料件

製造商料號
化學物質1

![](images/GoogleShape697p31.jpg)

Green Rule
均勻物質
化學物質2

![](images/GoogleShape696p31.jpg)
設定當Component Type=IC時, 含有哪些均勻物質的規則

化學物質3

![](images/GoogleShape695p31.jpg)

### Notes:

<!-- Slide number: 32 -->
# 均勻物質拆解
IC
Component Type
| Pb | Cd | Hg | Cr6+ | PBB | PBDE |
| --- | --- | --- | --- | --- | --- |
| 1000 | 100 | 1000 | 1000 | 1000 | 1000 |
Plastic

plastic molding

均質描述
tin-electroplating coatings
| Pb | Cd | Hg | Cr6+ |
| --- | --- | --- | --- |
| 1000 | 100 | 1000 | 1000 |
Coating

均質描述
| Pb | Cd | Hg | Cr6+ |
| --- | --- | --- | --- |
| 1000 | 100 | 1000 | 1000 |
lead frame alloy
Metal

gold-bonding wires
均質描述
Homogeneous

### Notes:
塑料成型、塑料
電鍍錫塗層、塗層
導線架、金屬
銲線

<!-- Slide number: 33 -->
# 建立均質類別

Manual Process
End
N
GPM Process
新增均質類型
CE
New
Homogeneous?
Start
Y
準備內部拆解規則
CE
Y
驗證結果
CE
維護規則內容
CE
New
Green Rule?
設定必要檢測物質
CE
新增拆解規則
CE
Close

![](images/GoogleShape732p33.png)

![](images/GoogleShape772p33.png)
依序執行到步驟3處-進入清單畫面
1
3

2

### Notes:

<!-- Slide number: 34 -->
# 建立均勻材質類別清單

![](images/GoogleShape786p34.png)
維護完畢後按【儲存】
5

4

![](images/GoogleShape794p34.png)

不可輸入中文或空白鍵及特殊字元等,如輸入錯誤則會如右圖有警告視窗做提醒.

### Notes:

<!-- Slide number: 35 -->
# 建立均質類別

Manual Process
End
N
GPM Process
新增均質類型
CE
New
Homogeneous?
Start
Y
準備內部拆解規則
CE
Y
驗證結果
CE
維護規則內容
CE
New
Green Rule?
設定必要檢測物質
CE
新增拆解規則
CE
Close

![](images/GoogleShape800p35.png)

![](images/GoogleShape843p35.png)
3
1

2

### Notes:

<!-- Slide number: 36 -->
# 維護拆解規則

![](images/GoogleShape853p36.png)
1
2
輸入命名與描述。
切換狀態：
生效=Active,
失效=Inactive。

設定Component Type。
3

4

設定均質
5

設定料件邏輯規則。

### Notes:

<!-- Slide number: 37 -->
# 拆解規則設定操作—加入均勻物質(上頁步驟4)

![](images/GoogleShape875p37.png)
設定方法：在匯入均質的功能中，點選該拆解規則應規範之均質，選擇完畢後離開。

### Notes:

<!-- Slide number: 38 -->
# 拆解規則設定操作—設定料件規則邏輯(接步驟5)
1

![](images/GoogleShape884p38.png)
其他輔助按鍵說明：
【AND】【OR】【()】- 當有多項條件可勾選該條件後點擊設定
【搜尋】- 條件設定完後可點擊確認結果是否正確

![](images/GoogleShape886p38.png)

![](images/GoogleShape883p38.png)
2
7

4
3
5
3.選擇欄位條件(例如料號編號或Component Type)
4.設定邏輯條件, 如下說明：
STRAT WITH(開頭為)
EQUAL TO(等於)
CONTAIN(包含)
5.輸入值或選單(選單會依設定EQUAL TO後顯示)
6
6.若有多項條件可按【+】新增(後續可按【-】刪除)
7.按【確認】完成設定

### Notes:

<!-- Slide number: 39 -->
# 拆解規則設定—必要檢測物質設定

![](images/GoogleShape908p39.png)
1

2

![](images/GoogleShape913p39.png)

3
4

進入檢測物質頁面
點擊【新增一列】
出現物質搜尋畫面後勾選後按【選取】(此畫面只會出現設定規則欄位設定為Yes的物質)
設定完的範例

### Notes:

<!-- Slide number: 40 -->
# 有害物質快速匯入操作畫面及步驟
系統資料更新：選擇更新“有害物質資訊”
是否取代相同JIG編號物質：如選擇YES會將相同編號物質取代，如選擇NO則會有兩筆相同編號物質重複。

![](images/GoogleShape926p40.png)

![](images/GoogleShape925p40.png)

![](images/GoogleShape927p40.png)
有害物質更新成功畫面

如新法規有增加新的有害物質,需優先更新有害物質清單再匯入法規.

### Notes:

<!-- Slide number: 41 -->
# 法規快速匯入操作畫面及步驟
系統資料更新：選擇更新“法規”

![](images/GoogleShape937p41.png)

![](images/GoogleShape940p41.png)
將下載之法規EXCEL，或自行編輯之內部法規EXCEL檔匯入即可。

![](images/GoogleShape939p41.png)

### Notes:

<!-- Slide number: 42 -->
# 課後重點提示
EX:請嘗試建立測試用內部法規.此法規可用於後續課程時,開立MCD單時測試用.

請確認是否了解化學物質(Substance)與法規或綠色規範的關係
請確認未來若要新增限制物質項目及調整上限值時知道如何設定
若除了測試報告、MSDS文件外有其他要求文件,請確認在何處設定(必要檔案設定)
請確認不同料件與均勻材質的關係如何設定
若要依據不同均質設定必要檢測化學物質, 請確認知道於何處設定
請確認知道設定了本章的綠色規則後, 會應用於何處來檢查MCD資料

### Notes:

<!-- Slide number: 43 -->
# The EndThanks.

### Notes: