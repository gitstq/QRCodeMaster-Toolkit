<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/badge/Version-1.0.0-orange?style=for-the-badge" alt="Version">
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README_zh-CN.md">简体中文</a> | <a href="README_zh-TW.md">繁體中文</a>
</p>

<h1 align="center">🔲 QRCodeMaster-Toolkit</h1>

<p align="center">
  <strong>專業QR碼生成、解析與美化工具包</strong>
</p>

<p align="center">
  一站式解決方案，滿足您所有QR碼需求。<br>
  輕鬆生成、解析和美化QR碼！
</p>

---

## 🎉 專案介紹

**QRCodeMaster-Toolkit** 是一個專業級的QR碼工具包，提供QR碼生成、解析和美化的完整解決方案。無論您需要建立簡單的URL二維碼、WiFi設定碼、名片，還是精美的漸層樣式QR碼，這個工具包都能滿足您的需求！

### 💡 為什麼選擇 QRCodeMaster-Toolkit？

- **🚀 簡單易用** - 簡潔的API設計，幾分鐘即可上手
- **🎨 精美輸出** - 內建美化功能，生成令人驚豔的QR碼
- **📦 多種格式** - 支援URL、WiFi、vCard、郵件、簡訊、地理位置等
- **🔧 彈性配置** - 可自訂顏色、尺寸、糾錯等級
- **🌐 REST API就緒** - 基於FastAPI的API服務
- **💻 CLI支援** - 強大的命令列介面

---

## ✨ 核心特性

### 🔹 QR碼生成
- **基礎QR碼** - URL、文字、任意資料
- **WiFi QR碼** - 一鍵WiFi設定
- **vCard QR碼** - 聯絡人資訊分享
- **郵件QR碼** - 預填郵件範本
- **簡訊QR碼** - 快速發送訊息
- **地理QR碼** - 位置分享
- **事件QR碼** - 行事曆事件分享

### 🔹 QR碼美化
- **🎨 漸層色彩** - 套用精美的漸層效果
- **🖼️ Logo嵌入** - 加入您的品牌Logo
- **⭕ 自訂形狀** - 圓角、圓形模組
- **🖼️ 邊框樣式** - 裝飾性邊框
- **📝 文字標籤** - 加入描述資訊

### 🔹 QR碼解析
- **📷 圖片解析** - 從圖片檔案解析
- **🔢 批次處理** - 批次處理多個QR碼
- **📊 元資料支援** - 取得詳細的解析資訊

### 🔹 開發者功能
- **🔌 REST API** - 基於FastAPI的Web服務
- **💻 CLI工具** - 命令列介面
- **📚 Python函式庫** - 在您的專案中匯入使用

---

## 🚀 快速開始

### 📋 環境需求
- Python 3.8 或更高版本
- pip 套件管理器

### 📦 安裝

```bash
# 複製儲存庫
git clone https://github.com/gitstq/QRCodeMaster-Toolkit.git
cd QRCodeMaster-Toolkit

# 安裝相依套件
pip install -r requirements.txt

# 或以開發模式安裝
pip install -e .
```

### 🎯 基本用法

#### Python API

```python
from qrforge import QRGenerator, QRBeautifier

# 建立基礎QR碼
generator = QRGenerator()
qr_image = generator.generate("https://github.com/gitstq/QRCodeMaster-Toolkit")
qr_image.save("qrcode.png")

# 生成WiFi QR碼
wifi_qr = generator.generate_wifi(
    ssid="MyWiFi",
    password="secret123",
    security="WPA"
)
wifi_qr.save("wifi_qr.png")

# 生成vCard QR碼
vcard_qr = generator.generate_vcard(
    name="王小明",
    phone="+886912345678",
    email="wang@example.com"
)
vcard_qr.save("contact.png")

# 套用漸層美化
beautifier = QRBeautifier()
styled_qr = beautifier.apply_gradient(qr_image, "#FF6B6B", "#4ECDC4")
styled_qr.save("gradient_qr.png")
```

#### 命令列介面

```bash
# 生成基礎QR碼
qrforge generate "https://example.com" -o qrcode.png

# 生成WiFi QR碼
qrforge wifi --ssid "MyWiFi" --password "secret123" -o wifi.png

# 生成vCard QR碼
qrforge vcard --name "王小明" --phone "+886912345678" -o contact.png

# 解析QR碼
qrforge decode qrcode.png

# 生成漸層QR碼
qrforge generate "https://example.com" --gradient "#FF0000" "#0000FF" -o gradient.png
```

#### REST API

```bash
# 啟動API服務
uvicorn qrforge.api.routes:app --host 0.0.0.0 --port 8000

# 透過API生成QR碼
curl -X POST "http://localhost:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{"data": "https://example.com", "size": 10}' \
  --output qrcode.png
```

---

## 📖 詳細使用指南

### 🔧 生成器選項

| 參數 | 類型 | 預設值 | 說明 |
|------|------|--------|------|
| `version` | int | None | QR版本(1-40)，None為自動 |
| `error_correction` | str | 'M' | 糾錯等級: L/M/Q/H |
| `box_size` | int | 10 | 每個模組的像素大小 |
| `border` | int | 4 | 邊框寬度（模組數） |
| `fill_color` | str | 'black' | QR碼顏色 |
| `back_color` | str | 'white' | 背景顏色 |

### 🎨 美化選項

```python
from qrforge import QRGenerator, QRBeautifier

generator = QRGenerator()
beautifier = QRBeautifier()

# 生成基礎QR碼
qr = generator.generate("https://example.com")

# 套用漸層（水平、垂直、對角線）
qr = beautifier.apply_gradient(qr, "#FF0000", "#0000FF", direction='horizontal')

# 嵌入Logo
qr = beautifier.embed_logo(qr, "logo.png", size_ratio=0.2)

# 套用圓角模組
qr = beautifier.apply_rounded_modules(qr)

# 套用圓形模組
qr = beautifier.apply_circle_modules(qr)

# 加入邊框
qr = beautifier.add_frame(qr, frame_width=20, frame_color="white")

# 加入文字標籤
qr = beautifier.add_text(qr, "掃碼訪問", position='bottom')
```

### 📡 API端點

| 端點 | 方法 | 說明 |
|------|------|------|
| `/` | GET | API資訊 |
| `/generate` | POST | 生成QR碼 |
| `/wifi` | POST | 生成WiFi QR碼 |
| `/vcard` | POST | 生成vCard QR碼 |
| `/email` | POST | 生成郵件QR碼 |
| `/decode` | POST | 從圖片解析QR碼 |
| `/batch` | POST | 批次生成 |
| `/health` | GET | 健康檢查 |

---

## 💡 設計理念

### 🏗️ 架構設計
- **模組化設計** - 生成、解析、美化獨立模組
- **可擴充性** - 易於新增新的QR碼類型和樣式
- **生產就緒** - 完善的錯誤處理和驗證機制

### 🔮 未來規劃
- [ ] SVG輸出格式支援
- [ ] PDF匯出功能
- [ ] 更多QR碼樣式（動畫、3D）
- [ ] Web UI控制台
- [ ] 行動應用整合

---

## 📦 部署指南

### Docker部署

```bash
# 建構映像檔
docker build -t qrcodemaster-toolkit .

# 執行容器
docker run -p 8000:8000 qrcodemaster-toolkit
```

### 生產環境部署

```bash
# 安裝生產相依套件
pip install -e ".[prod]"

# 使用Gunicorn執行
gunicorn qrforge.api.routes:app -w 4 -k uvicorn.workers.UvicornWorker
```

---

## 🤝 貢獻指南

歡迎參與貢獻！請遵循以下規範：

1. **Fork** 本儲存庫
2. **建立** 功能分支 (`git checkout -b feature/amazing-feature`)
3. **提交** 變更 (`git commit -m 'feat: 新增功能'`)
4. **推送** 分支 (`git push origin feature/amazing-feature`)
5. **提交** Pull Request

### 提交規範
我們遵循 [約定式提交](https://www.conventionalcommits.org/zh-hant/) 規範：
- `feat:` 新功能
- `fix:` 問題修復
- `docs:` 文件更新
- `refactor:` 程式碼重構
- `test:` 測試相關

---

## 📄 開源授權

本專案基於 **MIT授權條款** 開源 - 詳見 [LICENSE](LICENSE) 檔案。

---

<p align="center">
  由 <a href="https://github.com/gitstq">SOLO Agent</a> 用 ❤️ 打造
</p>

<p align="center">
  ⭐ 如果這個專案對您有幫助，請給一個Star！ ⭐
</p>
