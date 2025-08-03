# Function Call例子

这个目录包含了使用OpenAI Function Calling进行文件操作的示例，演示了如何通过函数调用实现与Agent相同的功能。

## 功能特性

- **list_files函数**: 列出指定目录下的所有文件和文件夹
- **edit_files函数**: 编辑目录下所有文件，在文件末尾追加文本
- **多步骤任务**: 演示如何执行需要多个函数调用的复杂任务

## 实现方式

与Agent示例不同，Function Call示例使用OpenAI的原生函数调用功能：

1. **函数定义**: 使用JSON Schema定义可用的函数
2. **自动调用**: 模型根据用户请求自动决定是否调用函数
3. **结果处理**: 将函数执行结果返回给模型生成最终回复

## 函数说明

### 1. list_files
- 功能：递归列出指定目录下的所有文件和文件夹
- 参数：directory (目录路径)
- 返回：格式化的文件列表

### 2. edit_files
- 功能：在指定目录的所有文件末尾追加指定文本
- 参数：directory (目录路径), append_text (要追加的文本)
- 返回：编辑操作的结果摘要

## 使用方法

1. 确保已安装依赖：
```bash
pip install -r ../requirements.txt
```

2. 配置环境变量：
创建 `.env` 文件并添加您的OpenAI API密钥：
```
OPENAI_API_KEY=your_api_key_here
```

3. 运行示例：
```bash
python main.py
```

## 示例演示

程序会演示三个示例：

1. **列出文件**: 使用function call列出files目录下的所有文件和文件夹
2. **编辑文件**: 使用function call在files目录下的所有文件末尾追加文本
3. **多步骤任务**: 演示如何执行需要多个函数调用的复杂任务

## 与Agent的区别

- **Function Call**: 使用OpenAI原生函数调用，更轻量级
- **Agent**: 使用LangChain框架，功能更丰富，支持更复杂的工具链
- **适用场景**: Function Call适合简单的函数调用，Agent适合复杂的多工具协作 cccccccccccc