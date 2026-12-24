# Speak through

Speak through 是一款在浏览器中使用的英语跟读与整句口语练习工具。它把句子训练、课程学习、材料导入、跟读回听、收藏和错句复习放在同一个本地练习册里。

本项目开源，供任何人下载后在自己的电脑上部署和使用。它默认纯本地运行，不提供线上托管，也不提供长期维护。

## 界面预览

![首页](docs/screenshots/home.png)

![课程广场](docs/screenshots/courses.png)

![练习模式](docs/screenshots/practice-modes.png)

![整句练习](docs/screenshots/practice.png)

![我的材料](docs/screenshots/import.png)

## 功能亮点

- **多种整句训练**：每个章节可选择整句练习、拆句练习、听写模式、中译英模式、单词拼图和键盘练习。
- **跟读与回听**：可听示范朗读、录音并回听对照。录音只留在当前页面，可自行下载。
- **课程与教辅**：内置日常、旅行、校园、职场等课程，以及教辅练习入口，可按难度和场景筛选。
- **导入自己的材料**：支持粘贴英文或中英对照文本，也可导入常见文档。材料只保存在当前浏览器。
- **收藏与复习**：可收藏课程或句子，并把需要重练的内容放进复习本。
- **本地学习记录**：进度、收藏、复习安排和设置默认保存在本机浏览器，不依赖线上账号。
- **查找与外观**：支持快速查找课程和章节，并可切换浅色 / 深色模式。

英文朗读使用操作系统或浏览器自带的语音。如果提示未能使用英语朗读，请在系统设置中安装英语语音包后再试。

## 环境要求

- Python 3.9 或更高版本
- 现代浏览器，建议使用较新的 Chrome 或 Edge
- 不需要 Node.js，也不需要另外安装前端依赖

请通过本地 HTTP 地址打开页面，不要直接双击 `site/index.html`。麦克风和部分浏览器能力需要 `http://127.0.0.1` 或 `http://localhost`。

## 快速开始

先克隆仓库并进入项目目录：

```bash
git clone https://github.com/WA-TER-BOT/speak-through-public.git
cd speak-through-public
```

### macOS / Linux

```bash
python3 scripts/start.py
```

如果系统里的命令是 `python` 而不是 `python3`：

```bash
python scripts/start.py
```

也可以使用：

```bash
bash scripts/start.sh
```

### Windows

在 PowerShell 或命令提示符中进入项目目录后执行：

```bat
python scripts/start.py
```

如果 `python` 不可用，可改用：

```bat
py scripts\start.py
```

也可以直接运行：

```bat
scripts\start.bat
```

### 打开页面

启动成功后，在浏览器访问：

```text
http://127.0.0.1:8080/
```

按 `Ctrl+C` 可停止服务。

### 自定义端口

```bash
python3 scripts/start.py --port 9000
```

Windows 同样可以写成：

```bat
python scripts\start.py --port 9000
```

然后访问 `http://127.0.0.1:9000/`。

## 可选配置

默认配置已经可以本地练习，账号和云同步关闭。

如需修改监听地址、端口，或自行接入账号同步：

1. 复制示例配置。

macOS / Linux：

```bash
cp .env.example .env
```

Windows：

```bat
copy .env.example .env
```

2. 按需编辑 `.env`。
3. 重新运行启动命令。

`.env` 只保留在本地，不要提交到 Git。

`.env.example` 中的主要配置项：

| 变量 | 默认值 | 说明 |
| --- | --- | --- |
| `SPEAK_HOST` | `127.0.0.1` | 本地服务监听地址 |
| `SPEAK_PORT` | `8080` | 本地服务端口 |
| `SPEAK_ACCOUNT_ENABLED` | `false` | 是否启用账号与云同步 |
| `SPEAK_APPWRITE_ENDPOINT` | 空 | 可选，Appwrite Cloud 接口地址 |
| `SPEAK_APPWRITE_PROJECT_ID` | 空 | 可选，你自己的项目 ID |
| `SPEAK_APPWRITE_FUNCTION_ID` | 空 | 可选，你自己的函数 ID |

未启用账号服务时，不影响本机练习、导入材料和导出备份。

如果自行启用账号同步，需要准备你自己的 Appwrite Cloud 项目，并把本地访问地址登记为 Web 平台，例如 `localhost`。接口地址需为 `https://<region>.cloud.appwrite.io/v1` 这种形式。

## 目录结构

```text
.
├── docs/screenshots/     界面预览图
├── scripts/
│   ├── start.py          读取配置并启动本地服务
│   ├── start.sh          macOS / Linux 启动脚本
│   ├── start.bat         Windows 启动脚本
│   └── apply_config.py   根据 .env 生成本地账号配置
├── site/                 可直接运行的静态站点
│   ├── course-data/      内置课程数据
│   └── vendor/           第三方前端组件
├── .env.example          配置示例
├── LICENSE               MIT 协议
└── README.md
```

本仓库提供的是可运行的静态站点文件。克隆或下载后即可按上面的步骤本地启动。

## 常见说明

- 学习记录保存在当前浏览器中。清理站点数据、更换浏览器或更换设备前，请先在设置中导出备份。
- 导入的私人材料不会上传到本项目的服务器。请只导入你有权用于练习的内容。
- 查询音标时，所选英文单词会发送到在线词典服务 `api.dictionaryapi.dev`。
- 英文朗读是否联网，取决于浏览器和系统使用的语音服务。

## 素材来源与致谢

内置材料包括项目编写练习，以及带有明确来源的开放文本。开放句库来自 Tatoeba 英中句对（ManyThings 汇编，CC BY 2.0 France），部分课文依据 VOA Learning English 复用政策摘选，其他开放专业材料遵循其原始 CC BY 4.0 等许可。详细署名见站点内的“材料来源与私人导入”页面，以及各课程中的来源说明。

第三方组件许可见 `site/vendor/`：

- Appwrite Web SDK（BSD-3-Clause）
- Papa Parse（MIT）
- fflate（MIT）
- PDF.js（Apache 2.0）
- Tesseract.js 与英文识别模型（Apache 2.0）

## 开源协议

本项目使用 [MIT License](LICENSE)。
