# 基本Prompt请求大模型例子

这个目录包含了基本的大模型交互示例，演示如何使用OpenAI API进行简单的对话。

## 功能特性

- 简单对话：直接向大模型发送消息
- 结构化Prompt：使用模板化的prompt
- 多轮对话：支持上下文连续的对话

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

## 示例输出

程序会演示三种不同的交互方式：
1. 简单对话
2. 结构化prompt
3. 多轮对话

每个示例都会显示AI的回复内容。 