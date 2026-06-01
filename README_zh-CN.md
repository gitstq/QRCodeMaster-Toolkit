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
  <strong>专业QR码生成、解析与美化工具包</strong>
</p>

<p align="center">
  一站式解决方案，满足您所有QR码需求。<br>
  轻松生成、解析和美化QR码！
</p>

---

## 🎉 项目介绍

**QRCodeMaster-Toolkit** 是一个专业级的QR码工具包，提供QR码生成、解析和美化的完整解决方案。无论您需要创建简单的URL二维码、WiFi配置码、名片，还是精美的渐变样式QR码，这个工具包都能满足您的需求！

### 💡 为什么选择 QRCodeMaster-Toolkit？

- **🚀 简单易用** - 简洁的API设计，几分钟即可上手
- **🎨 精美输出** - 内置美化功能，生成令人惊艳的QR码
- **📦 多种格式** - 支持URL、WiFi、vCard、邮件、短信、地理位置等
- **🔧 灵活配置** - 可自定义颜色、尺寸、纠错等级
- **🌐 REST API就绪** - 基于FastAPI的API服务
- **💻 CLI支持** - 强大的命令行界面

---

## ✨ 核心特性

### 🔹 QR码生成
- **基础QR码** - URL、文本、任意数据
- **WiFi QR码** - 一键WiFi配置
- **vCard QR码** - 联系人信息分享
- **邮件QR码** - 预填充邮件模板
- **短信QR码** - 快速发送消息
- **地理QR码** - 位置分享
- **事件QR码** - 日历事件分享

### 🔹 QR码美化
- **🎨 渐变色彩** - 应用精美的渐变效果
- **🖼️ Logo嵌入** - 添加您的品牌Logo
- **⭕ 自定义形状** - 圆角、圆形模块
- **🖼️ 边框样式** - 装饰性边框
- **📝 文字标签** - 添加描述信息

### 🔹 QR码解析
- **📷 图片解析** - 从图片文件解析
- **🔢 批量处理** - 批量处理多个QR码
- **📊 元数据支持** - 获取详细的解析信息

### 🔹 开发者功能
- **🔌 REST API** - 基于FastAPI的Web服务
- **💻 CLI工具** - 命令行界面
- **📚 Python库** - 在您的项目中导入使用

---

## 🚀 快速开始

### 📋 环境要求
- Python 3.8 或更高版本
- pip 包管理器

### 📦 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/QRCodeMaster-Toolkit.git
cd QRCodeMaster-Toolkit

# 安装依赖
pip install -r requirements.txt

# 或以开发模式安装
pip install -e .
```

### 🎯 基本用法

#### Python API

```python
from qrforge import QRGenerator, QRBeautifier

# 创建基础QR码
generator = QRGenerator()
qr_image = generator.generate("https://github.com/gitstq/QRCodeMaster-Toolkit")
qr_image.save("qrcode.png")

# 生成WiFi QR码
wifi_qr = generator.generate_wifi(
    ssid="MyWiFi",
    password="secret123",
    security="WPA"
)
wifi_qr.save("wifi_qr.png")

# 生成vCard QR码
vcard_qr = generator.generate_vcard(
    name="张三",
    phone="+8613800138000",
    email="zhangsan@example.com"
)
vcard_qr.save("contact.png")

# 应用渐变美化
beautifier = QRBeautifier()
styled_qr = beautifier.apply_gradient(qr_image, "#FF6B6B", "#4ECDC4")
styled_qr.save("gradient_qr.png")
```

#### 命令行界面

```bash
# 生成基础QR码
qrforge generate "https://example.com" -o qrcode.png

# 生成WiFi QR码
qrforge wifi --ssid "MyWiFi" --password "secret123" -o wifi.png

# 生成vCard QR码
qrforge vcard --name "张三" --phone "+8613800138000" -o contact.png

# 解析QR码
qrforge decode qrcode.png

# 生成渐变QR码
qrforge generate "https://example.com" --gradient "#FF0000" "#0000FF" -o gradient.png
```

#### REST API

```bash
# 启动API服务
uvicorn qrforge.api.routes:app --host 0.0.0.0 --port 8000

# 通过API生成QR码
curl -X POST "http://localhost:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{"data": "https://example.com", "size": 10}' \
  --output qrcode.png
```

---

## 📖 详细使用指南

### 🔧 生成器选项

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `version` | int | None | QR版本(1-40)，None为自动 |
| `error_correction` | str | 'M' | 纠错等级: L/M/Q/H |
| `box_size` | int | 10 | 每个模块的像素大小 |
| `border` | int | 4 | 边框宽度（模块数） |
| `fill_color` | str | 'black' | QR码颜色 |
| `back_color` | str | 'white' | 背景颜色 |

### 🎨 美化选项

```python
from qrforge import QRGenerator, QRBeautifier

generator = QRGenerator()
beautifier = QRBeautifier()

# 生成基础QR码
qr = generator.generate("https://example.com")

# 应用渐变（水平、垂直、对角线）
qr = beautifier.apply_gradient(qr, "#FF0000", "#0000FF", direction='horizontal')

# 嵌入Logo
qr = beautifier.embed_logo(qr, "logo.png", size_ratio=0.2)

# 应用圆角模块
qr = beautifier.apply_rounded_modules(qr)

# 应用圆形模块
qr = beautifier.apply_circle_modules(qr)

# 添加边框
qr = beautifier.add_frame(qr, frame_width=20, frame_color="white")

# 添加文字标签
qr = beautifier.add_text(qr, "扫码访问", position='bottom')
```

### 📡 API端点

| 端点 | 方法 | 说明 |
|------|------|------|
| `/` | GET | API信息 |
| `/generate` | POST | 生成QR码 |
| `/wifi` | POST | 生成WiFi QR码 |
| `/vcard` | POST | 生成vCard QR码 |
| `/email` | POST | 生成邮件QR码 |
| `/decode` | POST | 从图片解析QR码 |
| `/batch` | POST | 批量生成 |
| `/health` | GET | 健康检查 |

---

## 💡 设计理念

### 🏗️ 架构设计
- **模块化设计** - 生成、解析、美化独立模块
- **可扩展性** - 易于添加新的QR码类型和样式
- **生产就绪** - 完善的错误处理和验证机制

### 🔮 未来规划
- [ ] SVG输出格式支持
- [ ] PDF导出功能
- [ ] 更多QR码样式（动画、3D）
- [ ] Web UI控制面板
- [ ] 移动应用集成

---

## 📦 部署指南

### Docker部署

```bash
# 构建镜像
docker build -t qrcodemaster-toolkit .

# 运行容器
docker run -p 8000:8000 qrcodemaster-toolkit
```

### 生产环境部署

```bash
# 安装生产依赖
pip install -e ".[prod]"

# 使用Gunicorn运行
gunicorn qrforge.api.routes:app -w 4 -k uvicorn.workers.UvicornWorker
```

---

## 🤝 贡献指南

欢迎参与贡献！请遵循以下规范：

1. **Fork** 本仓库
2. **创建** 特性分支 (`git checkout -b feature/amazing-feature`)
3. **提交** 更改 (`git commit -m 'feat: 添加新功能'`)
4. **推送** 分支 (`git push origin feature/amazing-feature`)
5. **提交** Pull Request

### 提交规范
我们遵循 [约定式提交](https://www.conventionalcommits.org/zh-hans/) 规范：
- `feat:` 新功能
- `fix:` 问题修复
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关

---

## 📄 开源协议

本项目基于 **MIT协议** 开源 - 详见 [LICENSE](LICENSE) 文件。

---

<p align="center">
  由 <a href="https://github.com/gitstq">SOLO Agent</a> 用 ❤️ 打造
</p>

<p align="center">
  ⭐ 如果这个项目对您有帮助，请给一个Star！ ⭐
</p>
