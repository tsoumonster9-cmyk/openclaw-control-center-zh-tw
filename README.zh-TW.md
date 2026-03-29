> 想要看英文版？點這裡：[Open the English README](README.md)

# OpenClaw Control Center - 繁體中文版

<img src="docs/assets/overview-hero-zh.png" alt="OpenClaw Control Center 總覽橫幅截圖" width="1200" />

把 OpenClaw 從黑箱變成一個看得清、信得過、控得住的本地控制中心。

語言： [English](README.md) | [簡體中文](README.zh-CN.md) | **繁體中文**

---

## 🎯 這個項目是做什麼的

- 給 OpenClaw 提供一個本地控制中心，集中看系統是否穩定、誰在工作、哪些任務卡住了、今天花了多少。
- 面向非技術用戶，重點是「看得懂、看得準」，不是暴露原始後端 payload。
- 首次接入預設安全：
  - 預設唯讀
  - 預設本地 token 驗證
  - 預設關閉高風險寫操作

---

## ✨ 你能得到什麼

- **總覽**：系統狀態、待處理事項、關鍵風險和運營摘要
- **用量**：用量、花費、訂閱窗口和連接狀態
- **員工**：誰真的在工作，誰只是排隊待命
- **協作**：父子會話接力與智能體之間的跨會話通信
- **任務**：目前任務審批、執行鏈和運行證據
- **文檔** 與 **記憶**：按活躍 OpenClaw agent 範圍展示的源檔案工作台

---

## 🌟 這個版本特別功能

### 🎨 繁體中文界面
- 完整繁體中文翻譯，無需手動切換語言
- 預設為繁體中文顯示

### 🖥️ 深色/淺色主題切換
- 在語言切換按鈕下方提供深色/淺色模式開關
- 一鍵切換，保護眼睛
- 支援淺色模式（預設）和深色模式

### 📊 新增功能
- **協作**：獨立協作頁面，直接看父子會話接力和智能體之間已驗證的跨會話通信
- **設定**：新增接線狀態，直接告訴你哪些資料已經接好、哪些還差一步
- **設定**：新增安全風險摘要，把當前風險、影響和下一步建議翻譯成白話
- **設定**：新增更新狀態，直接看當前版本、最新版本、更新通道和安裝方式
- **用量**：新增上下文壓力，直接看哪些會話更接近上下文上限
- **記憶**：新增記憶狀態，直接看每個智能體的記憶是否可用、可搜尋

---

## 📸 截圖

<table>
  <tr>
    <td width="56%">
      <img src="docs/assets/token-share-zh.png" alt="OpenClaw Control Center 繁體中文 token 消耗歸因截圖" width="100%" />
    </td>
    <td width="44%">
      <img src="docs/assets/staff-zh.png" alt="OpenClaw Control Center 繁體中文員工頁截圖" width="100%" />
    </td>
  </tr>
  <tr>
    <td><strong>Token 消耗歸因</strong><br />直接看定時任務 token 是被哪些任務吃掉的，占比一眼可見。</td>
    <td><strong>員工頁</strong><br />直接看誰在工作、誰待命、最近產出和排班狀態。</td>
  </tr>
</table>

---

## 🚀 5 分鐘啟動

```bash
npm install
cp .env.example .env
npm run build
npm test
npm run dev:ui
```

然後打開：
- **繁體中文版**：`http://127.0.0.1:4310/?section=overview&lang=zh`
- **英文版**：`http://127.0.0.1:4310/?section=overview&lang=en`

> 💡 推薦用 `npm run dev:ui` 啟動介面；它比 `UI_MODE=true npm run dev` 更穩。

---

## 📁 分區功能說明

### 總覽
- 給非技術用戶看的主操作頁。
- 集中展示目前總控態勢、待處理事項、執行異常、停滯執行、預算風險、誰在忙、哪些地方需要優先關注。
- 最適合快速回答一句話：OpenClaw 現在整體正常嗎？

### 用量
- 展示今天、7 天、30 天的用量和花費趨勢。
- 包含訂閱窗口、配額消耗、用量結構、上下文壓力和資料連接狀態。
- 最適合判斷花費或額度是否開始有風險。

### 員工
- 展示誰現在真的在工作，誰只是有排隊中的任務。
- 明確區分「正在執行」和「下一項」，避免把 backlog 誤認為正在跑。
- 最適合判斷誰忙、誰閒、誰卡住、誰在等待。

### 協作
- 獨立展示智能體之間怎麼交接、誰先接單、誰派給了誰、回覆從哪條會話回來。
- 既能看父會話與子會話的接力，也能看跨會話通信。
- 最適合理解「這件事到底是誰轉給了誰、現在卡在誰這裡」。

### 記憶
- 一個直接基於源檔案的記憶工作台，用來查看和編輯每日記憶與長期記憶。
- 範圍跟隨 openclaw.json 裡的活躍 agent。
- 最適合查看或維護目前 OpenClaw 團隊真實在用的記憶內容。

### 文檔
- 一個直接基於源檔案的文檔工作台，用來查看和編輯共用文檔與 agent 核心文檔。
- 打開的是實際源檔案，儲存後也直接寫回同一個源檔案。
- 最適合維護系統背後真正生效的工作文檔。

### 任務
- 把任務板、排程審批、執行鏈和運行證據放在同一個分區裡。
- 能幫助區分哪些只是看板映射，哪些已經有真實執行證據，哪些任務卡住了需要跟進或待審。
- 最適合理解「現在到底在做什麼、只是計劃了什麼、哪些需要你介入」。

### 設定
- 展示安全模式、連接器狀態和資料鏈路預期。
- 會明確告訴你哪些資料已經接上，哪些還只是部分可見，哪些高風險動作是故意關閉的。
- 現在還包含接線狀態、安全風險摘要和更新狀態三張關鍵卡片。
- 最適合排查環境配置、解釋為什麼某些信號缺失。

---

## ⚙️ 安裝與上手

### 1. 開始前準備
你最好已經有：
- 一個可用的 OpenClaw 安裝
- 一個可連接的 OpenClaw Gateway
- 目前機器上的 `node` 和 `npm`
- 對 OpenClaw 主目錄的讀取權限

### 2. 安裝項目

```bash
git clone https://github.com/tsoumonster9-cmyk/openclaw-control-center-zh-tw.git
cd openclaw-control-center-zh-tw
npm install
cp .env.example .env
```

### 3. 啟動控制中心

```bash
npm run build
npm test
npm run dev:ui
```

### 4. 開啟繁體中文介面

在瀏覽器中打開：
```
http://127.0.0.1:4310/?section=overview&lang=zh
```

---

## 🎨 深色/淺色主題切換

在控制中心右上角的語言切換按鈕下方，可以找到深色/淺色主題開關：

- **淺色模式**（預設）：適合光線充足的環境
- **深色模式**：適合夜間使用或減少眼睛疲勞

點擊即可一鍵切換！

---

## 🔒 核心約束

- 只修改 `control-center/` 目錄內的檔案
- 預設 `READONLY_MODE=true`
- 預設 `LOCAL_TOKEN_AUTH_REQUIRED=true`
- 預設 `IMPORT_MUTATION_ENABLED=false`
- 預設 `APPROVAL_ACTIONS_DRY_RUN=true`
- 不會改寫 `~/.openclaw/openclaw.json`

---

## 📝 與原版差異

本繁體中文版與原版的主要差異：

| 功能 | 原版 | 繁體中文版 |
|------|------|-----------|
| 預設語言 | 簡體中文 | 繁體中文 |
| 深色/淺色主題切換 | ❌ 無 | ✅ 有 |
| 所有介面文字 | 簡體中文 | 繁體中文 |
| README 說明 | 簡體中文 | 繁體中文 |

---

## 📞 聯繫

- 原版專案：[TianyiDataScience/openclaw-control-center](https://github.com/TianyiDataScience/openclaw-control-center)
- 本繁體中文版：[tsoumonster9-cmyk/openclaw-control-center-zh-tw](https://github.com/tsoumonster9-cmyk/openclaw-control-center-zh-tw)

---

## 📄 開源與發布衛生

- 倉庫已經包含 `.gitignore`、`LICENSE` 和可發布的 package 元數據。
- 公開文檔統一使用通用 `~/.openclaw/...` 路徑，不包含機器私有 home 目錄。
- 每次公開推送前，建議先運行 `npm run release:audit`。
