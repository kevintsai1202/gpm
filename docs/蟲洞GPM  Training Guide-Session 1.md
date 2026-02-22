<!-- Slide number: 1 -->
# GPM Training GuideSession 1-GPM系統規劃概念
2020

### Notes:

<!-- Slide number: 2 -->
# Agenda
| 課程項目 | 課程內容 | 課程類別 | 建議參與人員 |
| --- | --- | --- | --- |
| Section 1 GPM系統規劃概念說明 | 系統架構 As Is/To Be Impact Analysis 效益說明 | 內部使用者 | All |
| Section 2 綠色規則管理 | 化學物質管理 法規/綠色規範管理 拆解規則管理 必要檢測規則管理 | 內部使用者 | 法規管理者 客戶綠色規範窗口 |
| Section 3 主檔資料管理 | GPM各項主檔資料說明 主檔資料匯入功能說明 主檔資料查詢 | 內部使用者 | 零件工程/IT |
| Section 4 MCD 流程管理 | MCD流程開單 MCD流程設定 MCD流程審核 | 內部使用者 | MCD通知者(CE or Buyer) |
| Section 5 VDM 文件調查 | 文件類型設定(By Part、By Supplier) 文件調查(By Part、By Supplier) 文件查詢(By Part、By Supplier) | 內部使用者 | 文件調查使用者 |
| Section 6 供應商管理 | 供應商帳號/密碼 公告區(檔案下載與設定) 均質建立(檢測報告資訊, SVHC) MCD回覆 | 供應商管理窗口 | 供應商管理窗口 MCD審核人員(CE) |
| Section 7 查詢功能與統計報表 | 綠色零件查詢 均質反查功能 週報表功能 | 內部使用者 | 資料查詢者(All) |
‹#›

### Notes:

<!-- Slide number: 3 -->
# GPM 系統規劃概念說明
01
系統架構
As Is/To Be Impact Analysis
效益說明

### Notes:

<!-- Slide number: 4 -->
# 系統設置作業
需使用IE版本11
如已更新到11.0版,則可透過上方相容性檢視來使用系統.

![](images/GoogleShape93p4.png)

![一張含有 螢幕擷取畫面 的圖片 自動產生的描述](images/GoogleShape90p4.jpg)

### Notes:

<!-- Slide number: 5 -->
# 一般Green業務需求
一般企業的綠色思維
透過具體的零件盤查建立起綠色零件資料庫
建立研發人員綠色選料模式
建立具體環保狀態層級代碼架構(Env. Code)
透過IT確認產品符合綠色法規

![110_F_20470961_ihtt07vCCgIVzTmyjgp25PmexaQAgQGE.jpg](images/GoogleShape101p5.jpg)

![](images/GoogleShape107p5.jpg)

![](images/GoogleShape108p5.png)

![](images/GoogleShape104p5.jpg)

![](images/GoogleShape105p5.jpg)

![](images/GoogleShape106p5.jpg)

![](images/GoogleShape109p5.png)
環保法規調研
企業環保規範
零件合規匹配
綠色零件申報
綠色零件承認
產品綠色狀態卷積
IT Roadmap

建立綠色供應鏈基礎系統

導入有害物質管理模組
導入供應鏈碳足跡

### Notes:

<!-- Slide number: 6 -->
# Why Green-IT System
1. More and more hazardous substance will be controlled
	-- RoHS 6 controlled substances
	-- Halogen Free 2 controlled substances (Bromide & Chloride)
	-- REACH  SVHC 191 controlled substances
	-- HP (60+), SONY(60+),..., etc.
 Different acceptance levels even for one same controlled substance among customers

3. More and more environmental request for compliance to new official regulation, e.g. EuP, WEEE, GHG, …

| Spec. | Pb / Cr+6 / Hg / PBB / PBDE | Cd |
| --- | --- | --- |
| RoHS | 1000 ppm | 100 ppm |
| HP | 1000 ppm | 100 ppm |
| Sony | 1000 ppm | 5 ppm |

### Notes:
1.將控制越來越多的有害物質
- RoHS 6受控物質
- 無鹵素2受控物質（溴化物和氯化物）
- REACH SVHC 191受控物質
- HP（60 +），SONY（60 +），......等
2.甚至對於客戶中的同一受控物質也有不同的接受程度
3.越來越多的環境要求遵守新的官方規定，例如： EuP，WEEE，GHG，......

<!-- Slide number: 7 -->
# GPM系統的目標
RoHS Spec. (2002/95/EC)
Pb       Cd      Hg    Cr6+   PBB   PBDE
1000  100  1000  1000   1000 1000
Finished Goods
Parts: A
Semi-Finished Goods

Supplier 1

Supplier 2
Parts: B

Supplier 7

Supplier 8
目標：
針對購買的料件向供應商盤查化學物質的檢測值與檢測報告。
確認產品符合客戶綠色規範
累積綠色零件資料庫, 協助設計人員正確取料

### Notes:

<!-- Slide number: 8 -->
# Before All: 前置作業-資料匯入
GPM系統需要有料號、供應商資料、AVL(料件與供應商關係)
User要開MCD單給供應商填資料時才能列出清單,
因此前置作業時,User需利用Web介面匯入(或是藉由系統整合)以下資訊:

供應商基本資訊匯入
料件(料號)基本資訊匯入
AVL: 料件與供應商(代理商)關係維護
BOM表匯入(選擇性,非必要)

### Notes:

<!-- Slide number: 9 -->
# 供應商EXCEL資料匯入-示意圖
Excel 資料匯入🡪Excel Integration，可下載Excel範本，廠商、料號

![一張含有 螢幕擷取畫面 的圖片 自動產生的描述](images/GoogleShape188p9.jpg)

### Notes:

<!-- Slide number: 10 -->
# 導入重點功能快速導覽-GPM

Web Service

Integration

UGS
Windchill
Oracle Agile
SAP
Oracle ERP
AD LDAP
Output

 Green Part Query
 Compliance Analysis
 MCD Review
 GBOM Report
 Tracking Report

IPN/MPN

Sub Part

Homogeneous

Supplier Portal

Regulation
MCD Flow

GP管理規則設定
* 環保法規設定
* 材料拆解規則
* 綠色規則設定
* 必要上載文件設定

MCD流程管理
* 流程相關設定
* 線上審核、留言
* 逾期跟催
* 流程統計管理

供應商網站
* 供應商帳號建立
* 線上申報MCD調查表
* 建立及維護均質數據
* 維護MSDS
* 上載測試報告
查詢與報表分析
* 綠色零件查詢
* 材料反查
* 測試報告防偽驗證
* BOM報表(Excel)
* BOM分析

透過整合, 讓MCD開單自動通知供應商線上申報
由廠商協助建立材料基礎資料, 以供中心廠做風險分析

### Notes:

<!-- Slide number: 11 -->

# Major Integrated Master Data for MCD

![013](images/GoogleShape252p11.png)

ERP / PLM

GPM

Master Data
Business Rule 規則

* 用於發布MCD的部分條件
料號主檔
檢驗需求 = Yes
Item Master

Vendor Master
* 針對需要進行料件調查的供應商匯入 GPM
供應商主檔

*發布 MCD單的AVL條件
料號與供應商關係
AVL
* 發布MCD的BOM條件
1. 將BOM 從 ERP / PLM 匯入
BOM

### Notes:
整合主檔簡易說明

<!-- Slide number: 12 -->
# What is MCD(物質宣告單)?
 Green Management System

Material Composition Declaration
G-BOM Compliance Check/Report
Component Green Book
Vendor Survey Management
Regulation Management
Homogeneous Management

![C:\Program Files\Microsoft Office\MEDIA\CAGCAT10\j0285360.wmf](images/GoogleShape312p12.png)
Maker/Agent
MCD Request
物質宣告單流程
Mechanical

 Coating
 Plastic

 Lead Frame
 Body
 Wire…
MCD Response
 BOM(Sub Part)
 Homogeneous
透過本供應鏈管理系統,讓廠商將零件材質數據回饋並與各項法規比對分析回饋資訊給工程人員

EE Component

PLM
GPM

Regulation/Spec Check

Module

ERP

MCD Review

Compliance Status Return
Battery/Package

### Notes:
材料成分聲明                      供應商調查管理
G-BOM合規性檢查/報告  監管管理
組件綠皮書                          同質化管理

<!-- Slide number: 13 -->
# MCD routine procedure

MCD routine procedure-MCD物質宣告程序

RoHS,
REACH,HF

Fill data(ppm)by SPEC.

1
By Part MCD

Test report,
MSDS…etc.

Update attachment

RoHS,
REACH,HF

Fill data(ppm)by SPEC.

2
By BOM MCD
Test report,
MSDS…etc.

Update attachment

MCD開單流程說明：
1.選擇要依Part或依BOM表開單,並選擇供應商回覆期限,及MCD回覆後內部的審核流程
2.選擇本次要開單的法規,可選內建的國際法規(RoHS,REACH等),或user自行建立內部/客戶規範
3.選擇料號或依BOM來查找要開單的項目
4.選定後按下一步,即完成開單流程,並會顯示本次開出的MCD清單

### Notes:

<!-- Slide number: 14 -->
# MCD開單示意圖-依零件/產品(BOM)開單
建立零件宣告操作第一步(完整流程見Session 4-MCD流程管理)

![](images/GoogleShape367p14.png)

![一張含有 螢幕擷取畫面 的圖片 自動產生的描述](images/GoogleShape366p14.jpg)
1
2

要求廠商必回覆檔案在哪裡設定?(完整流程見Session 2-綠色規則管理-法規設定)

### Notes:

<!-- Slide number: 15 -->
# Issue & Collect MCD
Issue & Collect MCD

1. Create Vendor
Code
2. Log In
Supplier Portal/Create Account

Supplier

![pe02032_ 1](images/GoogleShape396p15.png)

![CONTRACTMAN](images/GoogleShape378p15.png)

![metals-foundry](images/GoogleShape381p15.png)

4. Declare MCD
3. Issue MCD

### Notes:

<!-- Slide number: 16 -->
# Glossary
GPM-Green Product Management (本系統)
PLM- Product Lifecycle Management(工程人員使用之系統)
ERP- Enterprise Resource Planning
Substance-化學物質
Regulation- 法規
Green Spec.- 綠色規範
Green Rule- 各項綠色拆解規則
Homogeneous-均勻材質
MCD-Material Composition Declaration 材料申報單

### Notes:

<!-- Slide number: 17 -->
# The EndThanks.

### Notes: