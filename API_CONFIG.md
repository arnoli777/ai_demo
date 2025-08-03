# API配置说明

## 当前配置

本项目已配置使用以下API设置：

- **API Key**: `api_key`
- **Base URL**: `https://sg.uiuiapi.com/v1`

## 配置方式

### 1. 环境变量（推荐）

创建 `.env` 文件：

```bash
# OpenAI API配置
OPENAI_API_KEY=api_key
OPENAI_BASE_URL=https://sg.uiuiapi.com/v1
```

### 2. 代码中直接设置

所有示例文件已经更新为使用指定的配置：

```python
# 示例：01_basic_prompt/main.py
example = BasicPromptExample(
    api_key="api_key",
    base_url="https://sg.uiuiapi.com/v1"
)
```

### 3. 配置文件

`config.py` 文件已设置默认值：

```python
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "api_key")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://sg.uiuiapi.com/v1")
```

## 运行示例

现在您可以直接运行任何示例，无需额外配置：

```bash
# 运行所有示例
python run_all_examples.py

# 运行单个示例
cd 01_basic_prompt && python main.py
cd 02_agent_example && python main.py
cd 03_function_call && python main.py
cd 05_rag_example && python main.py
```

## 注意事项

- API密钥已硬编码在代码中，仅用于演示目的
- 在生产环境中，请使用环境变量或安全的配置管理
- 确保网络能够访问指定的API端点 