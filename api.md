# GPM API 規劃（RESTful）

## 0. 文件資訊
- 版本：v0.1（規劃草案）
- 日期：2026-02-22
- Base URL：`/api/v1`
- 認證：`Authorization: Bearer <JWT>`
- 回應格式：`application/json`

## 1. 通用規範
- 成功回應：
```json
{
  "success": true,
  "data": {},
  "traceId": "..."
}
```
- 失敗回應：
```json
{
  "success": false,
  "errorCode": "MCD_CASE_INVALID_STATE",
  "message": "單據狀態不允許送審",
  "traceId": "..."
}
```

## 2. 認證與使用者
### POST `/auth/login`
- 說明：使用帳密登入取得 JWT
- Request：`{ "username": "", "password": "" }`
- Response：`{ "accessToken": "", "expiresIn": 3600 }`

### POST `/auth/refresh`
- 說明：刷新 token

### GET `/users/me`
- 說明：取得目前登入者資訊與角色

## 3. 供應商與主檔
### GET `/suppliers`
- 說明：查詢供應商列表（分頁、關鍵字）

### POST `/suppliers`
- 說明：建立供應商

### GET `/suppliers/{supplierId}`
- 說明：取得供應商詳情

### PATCH `/suppliers/{supplierId}`
- 說明：更新供應商資料/狀態

### GET `/parts`
- 說明：查詢料號主檔

### POST `/parts`
- 說明：建立料號

### POST `/avl-mappings/import`
- 說明：匯入料號-供應商對照（CSV/Excel）

## 4. 綠色規則與法規
### GET `/chemicals`
- 說明：查詢化學物質清單

### POST `/chemicals`
- 說明：新增化學物質

### GET `/regulations`
- 說明：查詢法規主檔（RoHS/REACH/HF）

### POST `/regulations`
- 說明：建立法規

### POST `/regulations/{regulationId}/limits`
- 說明：新增法規限制值

### GET `/decomposition-rules`
- 說明：查詢拆解規則

### POST `/decomposition-rules`
- 說明：建立拆解規則

## 5. MCD 流程
### GET `/mcd/cases`
- 說明：查詢 MCD 單據（狀態、供應商、料號、日期）

### POST `/mcd/cases`
- 說明：建立 MCD 單據（by part / by product）

### GET `/mcd/cases/{caseId}`
- 說明：取得單據詳情

### POST `/mcd/cases/{caseId}/items`
- 說明：新增/更新均質材質與物質資料

### POST `/mcd/cases/{caseId}/submit`
- 說明：送審

### POST `/mcd/cases/{caseId}/approve`
- 說明：核准（審核節點）

### POST `/mcd/cases/{caseId}/return`
- 說明：退件補正

### POST `/mcd/cases/{caseId}/reject`
- 說明：駁回結案

### GET `/mcd/cases/{caseId}/timeline`
- 說明：查詢流程歷程

## 6. 文件管理（VDM）
### POST `/documents`
- 說明：上傳文件（SGS/TUV 等）
- 備註：`multipart/form-data`

### GET `/documents`
- 說明：依料號/供應商/文件類型查詢

### GET `/documents/{documentId}`
- 說明：取得文件 metadata 與驗證結果

### POST `/documents/{documentId}/verify`
- 說明：觸發文件驗證（效期/真偽/完整性）

## 7. Workflow 管理
### GET `/workflow/templates`
- 說明：查詢流程模板

### POST `/workflow/templates`
- 說明：建立流程模板（站點、條件、組織）

### PATCH `/workflow/templates/{templateId}`
- 說明：修改流程模板

## 8. 報表與查詢
### GET `/reports/green-parts`
- 說明：綠色零件查詢

### GET `/reports/mcd-tracking`
- 說明：MCD 追蹤查詢

### GET `/reports/compliance-summary`
- 說明：合規統計摘要

### GET `/reports/export`
- 說明：匯出報表（Excel）

## 9. 外部整合（ERP / PLM）
### POST `/integrations/erp/parts/sync`
- 說明：ERP 料號同步（批次）

### POST `/integrations/plm/bom/sync`
- 說明：PLM BOM 同步（批次/即時）

### GET `/integrations/jobs/{jobId}`
- 說明：查詢同步工作狀態

## 10. AI 能力（Phase 2）
### POST `/ai/documents/{documentId}/parse`
- 說明：解析檢測報告（OCR + LLM）

### GET `/ai/documents/{documentId}/result`
- 說明：取得解析結果與法規比對

### POST `/ai/mcd/{caseId}/risk-score`
- 說明：產生風險分數

### POST `/ai/copilot/ask`
- 說明：供應商 Copilot 問答
- Request：`{ "question": "", "context": { "caseId": "" } }`

## 11. 狀態碼建議
- `200 OK`：查詢成功
- `201 Created`：建立成功
- `202 Accepted`：非同步任務已受理
- `400 Bad Request`：欄位驗證失敗
- `401 Unauthorized`：未登入或 token 無效
- `403 Forbidden`：無操作權限
- `404 Not Found`：資源不存在
- `409 Conflict`：狀態衝突（例如重複送審）
- `422 Unprocessable Entity`：業務規則不符合
- `500 Internal Server Error`：伺服器錯誤

## 12. 待補細節
- DTO 欄位定稿（含必填、格式、長度）
- 分頁/排序/過濾參數標準
- 非同步任務 callback/webhook 規格
- ERP/PLM 鑑權與重送機制

## 13. API 開發優先順序（依核心能力）
### P0（先做，形成核心閉環）
- `Auth & IAM`：`/auth/*`、`/users/me`
- `Master Data`：`/suppliers*`、`/parts*`、`/avl-mappings/import`
- `Compliance Core`：`/chemicals*`、`/regulations*`、`/decomposition-rules*`
- `Workflow Core`：`/mcd/cases*`、`/workflow/templates*`

### P1（補齊運營能力）
- `Evidence`：`/documents*`
- `Insight`：`/reports/*`
- `Integration`：`/integrations/*`

### P2（智能增強）
- `Intelligence`：`/ai/documents/*`、`/ai/mcd/*`、`/ai/copilot/ask`
