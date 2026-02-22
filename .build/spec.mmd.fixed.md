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
- 快取：Redis（字典資料、查詢結果、流程快取）
- 文件儲存：Object Storage（S3 相容）+ metadata DB
- AI：Spring AI（LLM、RAG、報告解析）
- 部署：容器化（Docker/K8s 或 VM + 反向代理）
- Java 路徑（Windows 開發環境）：
  - Java 8：`D:/java/jdk8u432-b06`（若需相容舊工具）
  - Java 21：`D:/java/jdk-21`（主開發版本）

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
![diagram](.build/mermaid/spec.mmd-1.png)

## 6. 容器/部署概觀（Container / Deployment）
![diagram](.build/mermaid/spec.mmd-2.png)

## 7. 模組關係圖（Backend / Frontend）
![diagram](.build/mermaid/spec.mmd-3.png)

## 8. 序列圖（MCD 送審）
![diagram](.build/mermaid/spec.mmd-4.png)

## 9. ER 圖
![diagram](.build/mermaid/spec.mmd-5.png)

## 10. 類別圖（後端關鍵類別）
![diagram](.build/mermaid/spec.mmd-6.png)

## 11. 流程圖（AI 報告解析）
![diagram](.build/mermaid/spec.mmd-7.png)

## 12. 狀態圖（MCD 單據狀態）
![diagram](.build/mermaid/spec.mmd-8.png)

## 13. 非功能需求
- 可用性：核心流程可用率 >= 99.5%
- 安全性：JWT + RBAC + 稽核軌跡，關鍵操作留痕
- 效能：MCD 查詢 P95 < 2 秒（常見條件）
- 擴充性：法規、流程、文件類型可配置化
- 國際化：支援多語系（依 Session 6）

## 14. 交付與分期
- Phase 1：Master Data、Green Rule、MCD 流程、供應商入口、歷史資料移轉
- Phase 2：VDM 完整化、Dashboard、ERP/PLM 深度整合、AI 報告解析與風險評分

## 15. 假設與待確認
- 目前以單體後端 + 模組化邊界規劃，後續可拆微服務
- Oracle 與 PostgreSQL 需定義共用 SQL 能力邊界（避免方言耦合）
- AI 服務（模型、向量庫、OCR）部署策略待基礎設施決策

