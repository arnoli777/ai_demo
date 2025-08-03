"""
MCP (Model Context Protocol) Server for file operations
MCP服务器实现，提供文件操作功能
"""

import asyncio
import json
import logging
import os
from typing import Any, Dict, List, Optional

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class FileOperationsMCPServer:
    """
    MCP Server for file operations
    文件操作MCP服务器
    """
    
    def __init__(self):
        """
        Initialize the MCP server
        初始化MCP服务器
        """
        logger.info("FileOperationsMCPServer initialized")
    
    async def list_files(self, directory: str) -> str:
        """
        List all files and directories in the specified directory
        
        Args:
            directory (str): The directory path to list
            
        Returns:
            str: Formatted string containing all files and directories
        """
        try:
            logger.info(f"Listing files in directory: {directory}")
            
            if not os.path.exists(directory):
                return f"Directory {directory} does not exist"
            
            result = []
            for root, dirs, files in os.walk(directory):
                level = root.replace(directory, '').count(os.sep)
                indent = ' ' * 2 * level
                result.append(f"{indent}{os.path.basename(root)}/")
                subindent = ' ' * 2 * (level + 1)
                for file in files:
                    result.append(f"{subindent}{file}")
            
            file_list = "\n".join(result)
            logger.info(f"Successfully listed {len(result)} items in {directory}")
            return f"Files and directories in {directory}:\n{file_list}"
            
        except Exception as e:
            logger.error(f"Error listing files in {directory}: {str(e)}")
            return f"Error listing files: {str(e)}"
    
    async def edit_files(self, directory: str, append_text: str) -> str:
        """
        Edit all files in the specified directory by appending text
        
        Args:
            directory (str): The directory path to edit files in
            append_text (str): Text to append to all files
            
        Returns:
            str: Summary of the editing operation
        """
        try:
            logger.info(f"Editing files in directory: {directory}")
            
            if not os.path.exists(directory):
                return f"Directory {directory} does not exist"
            
            edited_files = []
            error_files = []
            
            # 递归遍历目录中的所有文件
            for root, dirs, files in os.walk(directory):
                for file in files:
                    file_path = os.path.join(root, file)
                    
                    # 确保只处理指定目录下的文件
                    abs_directory = os.path.abspath(directory)
                    abs_file_path = os.path.abspath(file_path)
                    
                    if not abs_file_path.startswith(abs_directory):
                        logger.warning(f"Skipping file outside target directory: {file_path}")
                        continue
                    
                    try:
                        # 读取文件内容
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                        
                        # 追加文本
                        new_content = content + append_text
                        
                        # 写回文件
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(new_content)
                        
                        edited_files.append(file_path)
                        logger.info(f"Successfully edited file: {file_path}")
                        
                    except Exception as e:
                        error_files.append(f"{file_path}: {str(e)}")
                        logger.error(f"Error editing file {file_path}: {str(e)}")
            
            result = f"Editing completed.\n"
            result += f"Successfully edited {len(edited_files)} files:\n"
            for file in edited_files:
                result += f"  - {file}\n"
            
            if error_files:
                result += f"\nFailed to edit {len(error_files)} files:\n"
                for error in error_files:
                    result += f"  - {error}\n"
            
            return result
            
        except Exception as e:
            logger.error(f"Error in edit_files: {str(e)}")
            return f"Error editing files: {str(e)}"
    
    def get_tools(self) -> List[Dict[str, Any]]:
        """
        Get available tools for the MCP server
        
        Returns:
            List[Dict[str, Any]]: List of available tools
        """
        return [
            {
                "name": "list_files",
                "description": "List all files and directories in a given directory path",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "directory": {
                            "type": "string",
                            "description": "Directory path to list files from"
                        }
                    },
                    "required": ["directory"]
                }
            },
            {
                "name": "edit_files",
                "description": "Edit all files in a directory by appending text to each file",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "directory": {
                            "type": "string",
                            "description": "Directory path to edit files in"
                        },
                        "append_text": {
                            "type": "string",
                            "description": "Text to append to all files"
                        }
                    },
                    "required": ["directory", "append_text"]
                }
            }
        ]

class MCPClient:
    """
    MCP Client for testing the server
    MCP客户端，用于测试服务器
    """
    
    def __init__(self):
        """
        Initialize the MCP client
        初始化MCP客户端
        """
        self.server = FileOperationsMCPServer()
        logger.info("MCPClient initialized")
    
    async def test_list_files(self, directory: str) -> str:
        """
        Test the list_files functionality
        
        Args:
            directory (str): Directory to list
            
        Returns:
            str: Result of listing files
        """
        logger.info(f"Testing list_files with directory: {directory}")
        return await self.server.list_files(directory)
    
    async def test_edit_files(self, directory: str, append_text: str) -> str:
        """
        Test the edit_files functionality
        
        Args:
            directory (str): Directory to edit files in
            append_text (str): Text to append
            
        Returns:
            str: Result of editing files
        """
        logger.info(f"Testing edit_files with directory: {directory}, text: {append_text}")
        return await self.server.edit_files(directory, append_text)
    
    def get_available_tools(self) -> List[Dict[str, Any]]:
        """
        Get available tools from the server
        
        Returns:
            List[Dict[str, Any]]: List of available tools
        """
        return self.server.get_tools()

async def main():
    """
    Main function to demonstrate MCP server functionality
    主函数，演示MCP服务器功能
    """
    try:
        # 创建MCP客户端
        client = MCPClient()
        
        # 显示可用工具
        print("=== 可用工具 ===")
        tools = client.get_available_tools()
        for tool in tools:
            print(f"工具: {tool['name']}")
            print(f"描述: {tool['description']}")
            print(f"参数: {tool['inputSchema']}")
            print()
        
        # 测试列出文件功能
        print("=== 测试列出文件功能 ===")
        result = await client.test_list_files("../files")
        print(f"结果: {result}\n")
        
        # 测试编辑文件功能
        print("=== 测试编辑文件功能 ===")
        result = await client.test_edit_files("../files", "MCP_")
        print(f"结果: {result}\n")
        
        # 再次列出文件确认更改
        print("=== 确认更改 ===")
        result = await client.test_list_files("../files")
        print(f"结果: {result}\n")
        
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")
        print(f"运行出错: {str(e)}")

if __name__ == "__main__":
    asyncio.run(main()) 