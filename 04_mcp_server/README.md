# MCP Server实现

这个目录包含了Model Context Protocol (MCP) 服务器的实现，提供了文件操作功能。

## 功能特性

- **MCP Server**: 实现了符合MCP协议的文件操作服务器
- **list_files工具**: 列出指定目录下的所有文件和文件夹
- **edit_files工具**: 编辑目录下所有文件，在文件末尾追加文本
- **MCP Client**: 用于测试服务器功能的客户端

## MCP协议简介

Model Context Protocol (MCP) 是一个用于AI模型与外部工具和服务交互的标准化协议。它允许：

- 模型发现可用的工具
- 模型调用工具并获取结果
- 标准化的工具接口定义

## 实现说明

### FileOperationsMCPServer
- 实现了MCP服务器接口
- 提供文件操作工具
- 支持异步操作

### MCPClient
- 用于测试MCP服务器功能
- 演示如何与MCP服务器交互
- 提供工具调用示例

## 使用方法

1. 确保已安装依赖：
```bash
pip install -r ../requirements.txt
```

2. 运行MCP服务器测试：
```bash
python server.py
```

## 工具说明

### 1. list_files
- 功能：递归列出指定目录下的所有文件和文件夹
- 参数：directory (目录路径)
- 返回：格式化的文件列表

### 2. edit_files
- 功能：在指定目录的所有文件末尾追加指定文本
- 参数：directory (目录路径), append_text (要追加的文本)
- 返回：编辑操作的结果摘要

## 示例演示

程序会演示：

1. **显示可用工具**: 列出MCP服务器提供的所有工具
2. **测试列出文件**: 使用MCP工具列出files目录下的文件
3. **测试编辑文件**: 使用MCP工具编辑files目录下的文件
4. **确认更改**: 再次列出文件以确认更改

## 与Agent和Function Call的区别

- **MCP Server**: 提供标准化的工具接口，可以被任何支持MCP的客户端使用
- **Agent**: 使用LangChain框架，功能更丰富
- **Function Call**: 使用OpenAI原生函数调用，更轻量级

## 扩展性

MCP服务器可以轻松扩展以支持更多工具：
- 添加新的工具定义
- 实现工具的具体功能
- 更新工具列表 