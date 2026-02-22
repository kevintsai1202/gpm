const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, HeadingLevel, LevelFormat, AlignmentType } = require('docx');

const doc = new Document({
  styles: {
    default: { document: { run: { font: "Arial", size: 24 } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal",
        run: { size: 36, bold: true, color: "000000", font: "Arial" },
        paragraph: { spacing: { before: 240, after: 120 }, alignment: AlignmentType.CENTER } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 28, bold: true, color: "000000", font: "Arial" },
        paragraph: { spacing: { before: 240, after: 120 }, outlineLevel: 0 } }
    ]
  },
  sections: [{
    properties: {
      page: { margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } }
    },
    children: [
      new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun("GPM 系統 Phase 1 開發前 - 客戶資料待確認清單")] }),
      
      new Paragraph({ spacing: { after: 200 }, children: [new TextRun("為了確保 GPM (Green Product Management) 系統開發能順利推進並符合實際運營與業務需求，我們在進入開發前，需要向您索取與確認以下業務資料與邏輯：")] }),
      
      new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun("1. 綠色法規計算與判定邏輯")] }),
      new Paragraph({ spacing: { after: 120 }, children: [new TextRun("這是系統自動比對並決定 MCD 宣告單是否違規的核心業務規則：")] }),
      
      new Paragraph({ spacing: { after: 120 }, indent: { left: 400 }, children: [new TextRun("☐ 是否有已經整理好的法規判定邏輯矩陣（Excel 檔或歷史文件）可供我們匯入系統？")] }),
      new Paragraph({ spacing: { after: 120 }, indent: { left: 400 }, children: [
        new TextRun("☐ 針對 RoHS 的"),
        new TextRun({ text: "例外排除條款 (Exemptions)", bold: true }),
        new TextRun("，在系統判定「數值超標但因豁免而合格」時，需供應商附上什麼代碼或紙本證明？")
      ] }),
      new Paragraph({ spacing: { after: 120 }, indent: { left: 400 }, children: [new TextRun("☐ 若同一料號同時對應 RoHS 與 REACH 等多項法規，系統判定的順序與風險權重是否有明確規範？")] }),
      new Paragraph({ spacing: { after: 200 }, indent: { left: 400 }, children: [new TextRun("☐ 計算單位的標準為何（如統一使用 PPM 還是允許百分比）？小數點精確度需要到第幾位？")] }),
      
      new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun("2. 業務欄位與資料屬性定義")] }),
      new Paragraph({ spacing: { after: 120 }, indent: { left: 400 }, children: [new TextRun("☐ 針對料號、供應商統編等關鍵資料，是否有既定的業務格式或長度限制？")] }),
      new Paragraph({ spacing: { after: 120 }, indent: { left: 400 }, children: [new TextRun("☐ 拆解規則 (DecompositionRule) 是否有預設的「均質材質分類標準表」可供直接匯入？")] }),
      new Paragraph({ spacing: { after: 200 }, indent: { left: 400 }, children: [new TextRun("☐ 供應商主檔是否需要支援多階層級構（如總部與分公司的繼承關係），這會影響後續的單據能見度與查詢權限？")] }),
      
      new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun("3. 外部系統 (ERP / PLM) 資料整合範圍")] }),
      new Paragraph({ spacing: { after: 120 }, children: [new TextRun("這涉及我們需要從貴司內部系統取得哪些實質資料內容：")] }),
      new Paragraph({ spacing: { after: 120 }, indent: { left: 400 }, children: [new TextRun("☐ 預計從 ERP / PLM 同步到 GPM 的具體資料欄位清單（如：料號、BOM 表結構、供應商代碼）是否有現成對照表（Mapping Table）？")] }),
      new Paragraph({ spacing: { after: 200 }, indent: { left: 400 }, children: [new TextRun("☐ 邊界業務情境確認：若 ERP 端料號版本發生變更，但該料號正在 GPM 內進行 MCD 審核時，業務上的處置方式是作廢中斷流程，還是標記版本差異並繼續？")] }),

      new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun("4. 使用者介面與體驗 (UI / UX)")] }),
      new Paragraph({ spacing: { after: 120 }, indent: { left: 400 }, children: [new TextRun("☐ 針對「供應商填寫 MCD」畫面，是否有預期的動線圖（Wireframe）或必須遵從的企業品牌視覺規範？")] }),
      new Paragraph({ spacing: { after: 400 }, indent: { left: 400 }, children: [new TextRun("☐ 儀表板 (Dashboard) 階段，管理中心最看重哪三個綠色績效指標（例如：供應商回覆率、高危險料件佔比、法規更新預警數）？")] }),

      new Paragraph({
        spacing: { before: 200, after: 200 },
        children: [
            new TextRun({ text: "💡 下一步建議：", bold: true }),
            new TextRun("請協助提供上述第 1、2、3 項的現成文件（如 Excel 匯出檔、業務邏輯說明文件），我們將以此完成系統的商務邏輯與資料庫設計，並隨即啟動系統開發！")
        ]
      })
    ]
  }]
});

Packer.toBuffer(doc).then(buffer => {
  fs.writeFileSync('e:\\github\\gpm\\Phase1_Confirmation_List.docx', buffer);
  console.log('Document created successfully');
});
