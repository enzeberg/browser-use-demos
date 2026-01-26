# Tableau browser-use Demo

这是一个使用 `browser-use` 自动化工具从 Tableau Dashboard 提取数据的演示项目。

![Agent History](agent_history.gif)

## 项目结构

```
browser-use-demo/
├── src/                          # 核心代码模块
│   ├── config.py                 # 配置管理（环境变量、LLM、BrowserSession）
│   ├── agent_factory.py          # Agent 创建工厂
│   ├── runner.py                 # 核心运行逻辑
│   └── models.py                 # 数据模型定义
├── demos/                        # 示例脚本
│   ├── tamu_salary.py            # TAMU 薪资数据提取
│   └── princeton_employment.py   # Princeton 就业数据提取
```

## 功能

### TAMU 薪资数据提取
- 自动访问 TAMU Tableau 公共面板
- 自动操作 "Graduation Date" 筛选器，选择 "May 2025"
- 自动提取表格数据并保存为 `tamu_May2025.json`

### Princeton 就业数据提取
- 自动访问 Princeton Tableau 公共面板
- 自动选择 "Class Year = 2024" 和 "Concentration = Chemistry"
- 自动提取就业数据并保存为 `princeton_2024_chemistry.json`

## 安装与运行

### 1. 安装依赖
本项目使用 `uv` 进行项目管理。如果你还没有安装 `uv`，请先安装：
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

安装项目依赖和 Playwright 浏览器：
```bash
uv sync
uv run playwright install chromium
```

### 2. 配置环境
复制 `.env.example` 并重命名为 `.env`，然后填入你的 API Key（支持以下任一方式）：
- **Browser-Use API** (推荐): 在 [browser-use cloud](https://cloud.browser-use.com/new-api-key) 获取。
- **OpenAI API**: 填入 `OPENAI_API_KEY`。

```bash
cp .env.example .env
```

### 3. 运行演示

#### 运行演示
```bash
# TAMU 薪资数据提取
uv run python demos/tamu_salary.py

# Princeton 就业数据提取
uv run python demos/princeton_employment.py
```

如果你希望手动激活虚拟环境并使用普通的 `python` 命令：
```bash
# 激活环境
source .venv/bin/activate
# 运行
python demos/tamu_salary.py
python demos/princeton_employment.py
```

## 代码架构

项目采用模块化设计，核心功能已抽象到 `src/` 目录：

- **config.py**: 统一管理环境变量、LLM 初始化和浏览器配置
- **agent_factory.py**: 封装 Agent 创建逻辑
- **runner.py**: 统一处理 Agent 运行、结果解析和保存
- **models.py**: 集中管理所有数据模型定义

新增 demo 时，只需在 `demos/` 目录创建新文件，定义任务描述并调用核心模块即可。
