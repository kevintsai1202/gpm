# GPM 規格書（Spec）

## 0. 文件資訊
- 版本：v0.1（規劃草案）
- 日期：2026-02-22
- 來源依據：`docs/GPM系統規劃與AI架構設計.md`、`docs/RoadMap.md`、`docs/蟲洞GPM  Training Guide-Session 1~7.md`
- 範圍：Next-Gen GPM Phase 1（核心）+ Phase 2（AI/整合）規劃

## 1. 架構與選型
- 前端：React（供應商入口 + 內部管理後台）
- 後端：Java 21 + Spring Boot 3.x（RESTful API）
- 認證授權：Spring Security + JWT，並可整合 AD/LDAP
- 資料庫：PostgreSQL / Oracle（透過 JPA 抽象）
- 快取：Redis（字典資料、查詢結果、流程快取） + Caffeine（L1 記憶體快取，加速法規運算）
- 訊息佇列 (MQ)：RabbitMQ 或 Kafka（非同步通知、ERP/PLM拋轉與解耦）
- 文件儲存：Object Storage（S3 相容）+ metadata DB
- AI：Spring AI（LLM、RAG、報告解析）
- API 契約與測試：OpenAPI (Swagger) + Mock Server
- 部署：容器化（Docker/K8s 或 VM + 反向代理）
- Java 路徑（Windows 開發環境）：
  - Java 8：`D:\java\jdk8u432-b06`（若需相容舊工具）
  - Java 21：`D:\java\jdk-21`（主開發版本）

## 2. 資料模型（核心實體）
- `Supplier`：供應商主檔、狀態、聯絡資訊
- `SupplierUser`：供應商帳號（主帳號/子帳號）、角色
- `Part`：料號主檔、料件類型、環境代碼
- `AvlMapping`：料號與供應商對照
- `ChemicalSubstance`：化學物質、CAS No.
- `Regulation`：法規主檔（RoHS/REACH/HF）
- `RegulationLimit`：法規限制值（物質、上限、單位）
- `DecompositionRule`：拆解規則（均質材質類別/邏輯）
- `McdCase`：物質宣告單（零件/產品/BOM）
- `McdItem`：宣告項目（均質材質、物質含量）
- `WorkflowTemplate`：審核流程模板
- `WorkflowInstance`：流程實例（站點、目前節點）
- `Document`：VDM 文件（類型、版本、效期、真偽結果）
- `AuditLog`：操作軌跡與稽核紀錄
- `RiskScore`：AI 風險評分與依據

## 3. 關鍵流程
- 流程 A：供應商回覆 MCD（建立均質材質、填寫物質、上傳附件、送審）
- 流程 B：內部審核（站點簽核、退件、催繳、核准）
- 流程 C：VDM 文件調查（按料號/供應商發起、收件、效期與真偽檢核）
- 流程 D：AI 報告解析（OCR/LLM 萃取 + 法規比對 + 異常標記）
- 流程 E：法規更新影響分析（法規異動草稿 -> 高風險料件/供應商清單）

## 4. 虛擬碼
```text
function reviewMcdCase(mcdCaseId):
  case = loadMcdCase(mcdCaseId)
  rules = loadApplicableRules(case.partNo, case.envCode)
  declarations = loadDeclarations(case)
  violations = []

  for item in declarations:
    for substanceValue in item.substances:
      limit = findLimit(rules, substanceValue.substanceId)
      if limit exists and substanceValue.ppm > limit.maxPpm:
        violations.add(buildViolation(item, substanceValue, limit))

  if case.hasDocument:
    docResult = runDocumentValidation(case.documentId)
    if docResult.expired or docResult.fakeSuspected:
      violations.add(docResult.toViolation())

  if violations is empty:
    approve(case)
  else:
    returnToSupplier(case, violations)
```

## 5. 系統脈絡圖（System Context）
```mermaid
flowchart LR
  Supplier[供應商] -->|登入/填報 MCD/上傳文件| GPM[GPM 系統]
  CE[零件工程師/審核者] -->|審核/退件/報表| GPM
  Admin[法規管理員] -->|維護規則/法規| GPM
  ERP[ERP 系統] <-->|料號/BOM 拋轉| GPM
  PLM[PLM 系統] <-->|主檔/狀態同步| GPM
  ECHA[ECHA/法規來源] -->|法規更新資料| GPM
  LLM[LLM/OCR 服務] <-->|文件解析/問答| GPM
```

## 6. 容器/部署概觀（Container / Deployment）
```mermaid
flowchart TB
  subgraph DMZ
    FE[React Web]
    APIGW[API Gateway / Reverse Proxy]
  end

  subgraph APP[Application Zone]
    BE[Spring Boot API]
    WK[Workflow Worker]
    MQ[Message Queue Broker]
    AI[AI Service Adapter]
    SCH[Scheduler]
  end

  subgraph DATA[Data Zone]
    DB[(PostgreSQL / Oracle)]
    REDIS[(Redis / Caffeine L1)]
    OBJ[(Object Storage)]
    VDB[(Vector Store)]
  end

  FE --> APIGW --> BE
  BE --> DB
  BE --> REDIS
  BE --> OBJ
  BE --> AI --> VDB
  BE --> MQ
  SCH --> BE
  WK --> MQ
  MQ --> BE
```

## 7. 模組關係圖（Backend / Frontend）
```mermaid
flowchart LR
  subgraph Frontend
    F1[Portal: Supplier]
    F2[Console: Internal]
    F3[Dashboard]
  end

  subgraph Backend
    B1[Auth & IAM]
    B2[Master Data]
    B3[Green Rule Engine]
    B4[MCD Management]
    B5[VDM Document]
    B6[Workflow Engine]
    B7[Reporting]
    B8[Integration ERP/PLM]
    B9[AI Copilot & OCR]
  end

  F1 --> B1
  F1 --> B4
  F1 --> B5
  F2 --> B2
  F2 --> B3
  F2 --> B6
  F3 --> B7
  B4 --> B6
  B4 --> B3
  B5 --> B9
  B8 --> B2
```

## 8. 序列圖（MCD 送審）
```mermaid
sequenceDiagram
  participant S as Supplier
  participant FE as Portal
  participant API as GPM API
  participant WF as Workflow
  participant CE as Engineer

  S->>FE: 填寫 MCD + 上傳附件
  FE->>API: POST /mcd/cases/{id}/submit
  API->>WF: 建立流程實例
  WF-->>API: 返回第一站審核者
  API-->>FE: 送審成功
  CE->>API: 審核核准/退件
  API->>WF: 推進節點
  WF-->>API: 結案或下一站
  API-->>FE: 更新狀態通知
```

## 9. ER 圖
```mermaid
erDiagram
  SUPPLIER ||--o{ SUPPLIER_USER : has
  SUPPLIER ||--o{ AVL_MAPPING : owns
  PART ||--o{ AVL_MAPPING : mapped
  REGULATION ||--o{ REGULATION_LIMIT : defines
  CHEMICAL_SUBSTANCE ||--o{ REGULATION_LIMIT : constrained
  PART ||--o{ MCD_CASE : target
  SUPPLIER ||--o{ MCD_CASE : replies
  MCD_CASE ||--o{ MCD_ITEM : includes
  MCD_CASE ||--o{ DOCUMENT : attaches
  WORKFLOW_TEMPLATE ||--o{ WORKFLOW_INSTANCE : instantiate
  MCD_CASE ||--|| WORKFLOW_INSTANCE : runs
  MCD_CASE ||--o{ RISK_SCORE : scored
```

## 10. 類別圖（後端關鍵類別）
```mermaid
classDiagram
  class McdCaseService {
    +submitCase(id)
    +approve(id, comment)
    +reject(id, reason)
  }
  class RuleEngineService {
    +validateCase(caseId)
    +resolveLimits(partNo, envCode)
  }
  class WorkflowService {
    +start(caseId, templateId)
    +next(caseId, action)
  }
  class DocumentService {
    +upload(meta, file)
    +validate(documentId)
  }
  class AiParseService {
    +parseReport(documentId)
    +riskScoring(caseId)
  }
  class IntegrationService {
    +syncPartFromErp(payload)
    +syncBomFromPlm(payload)
  }

  McdCaseService --> RuleEngineService
  McdCaseService --> WorkflowService
  McdCaseService --> DocumentService
  DocumentService --> AiParseService
  IntegrationService --> McdCaseService
```

## 11. 流程圖（AI 報告解析）
```mermaid
flowchart TD
  A[上傳 SGS/TUV PDF] --> B[OCR 萃取文字與表格]
  B --> C[LLM 解析物質/數值/單位/效期]
  C --> D[標準化欄位與單位換算]
  D --> E[對照法規上限值]
  E --> F{是否違規/過期}
  F -- 否 --> G[標記合格]
  F -- 是 --> H[標記異常並通知審核者]
```

## 12. 狀態圖（MCD 單據狀態）
```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted: 送審
  Submitted --> InReview: 流程啟動
  InReview --> Returned: 退件
  Returned --> Draft: 供應商修正
  InReview --> Approved: 核准
  InReview --> Rejected: 駁回結案
  Approved --> Archived: 歸檔
  Rejected --> Archived: 歸檔
```

## 13. 非功能需求
- 可用性：核心流程可用率 >= 99.5%
- 安全性：JWT + RBAC + 稽核軌跡（可考慮 CDC Debezium 監聽 DB 解決資料竄改），關鍵操作留痕
- 效能：引入 Caffeine (L1) + Redis (L2) 雙層快取，MCD 查詢 P95 < 2 秒（常見條件）
- 穩定性與限流：API Gateway 引入限流 (Rate Limiting) 與大檔/病毒過濾
- 擴充性：透過 RabbitMQ/Kafka 實作事件驅動架構 (EDA)，將信件發送、狀態同步、報表更新非同步化
- 國際化：支援多語系（依 Session 6）

## 14. 交付與分期
- Phase 1：Master Data、Green Rule、MCD 流程、供應商入口、歷史資料移轉
- Phase 2：VDM 完整化、Dashboard、ERP/PLM 深度整合、AI 報告解析與風險評分

## 15. 假設與待確認
- 目前以單體後端 + 模組化邊界規劃，後續可拆微服務
- Oracle 與 PostgreSQL 需定義共用 SQL 能力邊界（避免方言耦合）
- AI 服務（模型、向量庫、OCR）部署策略待基礎設施決策

## 16. 關鍵功能模組區分（依核心能力）
### 16.1 平台基礎層（Foundation）
- 模組：`Auth & IAM`、`AuditLog`、`Config/Dictionary`
- 核心能力：身分驗證、授權控管、操作可追溯
- 重要性：P0（所有業務模組前置）

### 16.2 主資料層（Master Data）
- 模組：`Supplier`、`Part`、`AVL`、`Import`
- 核心能力：供應商/料號/對照主檔維護、批次匯入
- 重要性：P0（MCD 與規則引擎前置）

### 16.3 合規規則層（Compliance Core）
- 模組：`ChemicalSubstance`、`Regulation`、`RegulationLimit`、`DecompositionRule`
- 核心能力：法規限制值管理、拆解規則判定
- 重要性：P0（MCD 自動判定核心）

### 16.4 流程執行層（Workflow Core）
- 模組：`MCD Management`、`Workflow Engine`、`Notification`
- 核心能力：開單、送審、退件、催繳、簽核
- 重要性：P0（核心價值流程）

### 16.5 文件與證據層（Evidence）
- 模組：`VDM Document`、`Document Validation`
- 核心能力：文件上傳、版本管理、效期管理、查詢
- 重要性：P1（流程完整性與審核效率）

### 16.6 整合交換層（Integration）
- 模組：`ERP Connector`、`PLM Connector`、`Sync Job`
- 核心能力：料號/BOM 同步、重送與追蹤
- 重要性：P1（降低人工匯入）

### 16.7 決策智能層（Intelligence）
- 模組：`AI OCR Parse`、`Copilot`、`Risk Scoring`、`Regulatory Radar`
- 核心能力：文件深度防偽（Metadata與圖層解析）、智能判讀、問答輔助、替代料智能推薦與模糊比對
- 重要性：P2（效率放大器）

### 16.8 分析呈現層（Insight）
- 模組：`Dashboard`、`Export Report`
- 核心能力：合規率、追蹤報表、Excel 匯出
- 重要性：P1（管理決策能見度）

## 17. 核心能力與重要性矩陣
| 核心能力 | 對應模組 | 業務價值 | 技術風險 | 優先級 |
|---|---|---|---|---|
| 安全與權限控管 | Auth & IAM | 高 | 中 | P0 |
| 主檔一致性 | Supplier/Part/AVL | 高 | 中 | P0 |
| 法規判定正確性 | Green Rule Engine | 極高 | 高 | P0 |
| MCD 流程通關效率 | MCD + Workflow | 極高 | 中 | P0 |
| 文件證據完整性 | VDM Document | 高 | 中 | P1 |
| 外部系統自動同步 | ERP/PLM Integration | 高 | 高 | P1 |
| 管理決策可視化 | Dashboard/Report | 中 | 低 | P1 |
| AI 審查與預測 | AI Parse/Risk/Copilot | 中高 | 高 | P2 |

## 18. 開發計畫（依核心能力與重要性）
### Wave 0：基礎建置（2 週）
- 目標：建立可開發與可部署底座
- 範圍：專案骨架、環境分層、DB migration、CI/CD、JWT 基礎
- 驗收：服務可啟動、登入 token 可核發、基礎健康檢查可用

### Wave 1：P0 核心閉環（6 週）
- 目標：打通「開單 -> 回覆 -> 審核 -> 結案」主流程
- 範圍：Auth/IAM、Master Data、Green Rule、MCD、Workflow
- 驗收：
  - 可建立並送審 MCD
  - 可依規則比對並退件/核准
  - 全流程具稽核軌跡

### Wave 2：P1 完整運營（5 週）
- 目標：補齊文件、報表與外部整合能力
- 範圍：VDM、Dashboard、ERP/PLM Connector
- 驗收：
  - 文件全生命週期可查
  - 核心報表可匯出
  - 至少 1 條 ERP/PLM 同步鏈路上線

### Wave 3：P2 智能增強（4 週）
- 目標：導入 AI 提升審核與客服效率
- 範圍：AI OCR Parse、Copilot、Risk Scoring、Regulatory Radar
- 驗收：
  - 可自動解析檢測報告並產生比對結果
  - 可輸出風險分數與解釋欄位
  - Copilot 可回答高頻 SOP 問題

### 發布策略
- 採「模組分批灰度上線」：先內部角色，再擴展供應商
- 每波次結束執行回歸測試與資料一致性校驗
- 每波次保留回滾方案（DB schema + API feature flag）
