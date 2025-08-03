"""
Function call example for file operations
Function call例子，实现文件操作功能
"""

import os
import logging
import json
from typing import List, Dict, Any, Optional
from dotenv import load_dotenv
from openai import OpenAI

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 加载环境变量
load_dotenv()

class FunctionCallExample:
    """
    Function call example class for file operations
    Function call示例类，用于文件操作
    """
    
    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None):
        """
        Initialize the FunctionCallExample
        
        Args:
            api_key (Optional[str]): OpenAI API key
            base_url (Optional[str]): Custom base URL for the API
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key is required")
        
        # 创建客户端，支持自定义base_url
        client_kwargs = {"api_key": self.api_key}
        if base_url:
            client_kwargs["base_url"] = base_url
        
        self.client = OpenAI(**client_kwargs)
        
        # 定义可用的函数
        self.functions = [
            {
                "name": "list_files",
                "description": "List all files and directories in a given directory path",
                "parameters": {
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
                "parameters": {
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
        
        logger.info("FunctionCallExample initialized successfully")
    
    def list_files(self, directory: str) -> str:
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
    
    def edit_files(self, directory: str, append_text: str) -> str:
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
                    
                    # 额外的安全检查：确保只处理files目录下的文件
                    if not abs_file_path.startswith(abs_directory):
                        logger.warning(f"Skipping file outside target directory: {file_path}")
                        continue
                    
                    # 防止修改项目代码文件
                    if any(skip_dir in abs_file_path for skip_dir in ['/01_', '/02_', '/03_', '/04_', '/05_', '/requirements.txt', '/README.md', '/config.py']):
                        logger.warning(f"Skipping project code file: {file_path}")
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
    
    def execute_function_call(self, function_name: str, arguments: Dict[str, Any]) -> str:
        """
        Execute a function call based on the function name and arguments
        
        Args:
            function_name (str): Name of the function to execute
            arguments (Dict[str, Any]): Arguments for the function
            
        Returns:
            str: Result of the function execution
        """
        try:
            logger.info(f"Executing function: {function_name} with arguments: {arguments}")
            
            if function_name == "list_files":
                return self.list_files(arguments["directory"])
            elif function_name == "edit_files":
                return self.edit_files(arguments["directory"], arguments["append_text"])
            else:
                return f"Unknown function: {function_name}"
                
        except Exception as e:
            logger.error(f"Error executing function {function_name}: {str(e)}")
            return f"Error executing function: {str(e)}"
    
    def process_user_request(self, user_message: str) -> str:
        """
        Process a user request using function calling
        
        Args:
            user_message (str): The user's request message
            
        Returns:
            str: The response to the user
        """
        try:
            logger.info(f"Processing user request: {user_message}")
            
            # 第一次调用：让模型决定是否需要调用函数
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {
                        "role": "system",
                        "content": """You are a helpful file management assistant. You have access to functions that can:
1. List all files and directories in a given path
2. Edit all files in a directory by appending text

When a user asks you to perform file operations, use the appropriate function. Always be careful and precise with file operations."""
                    },
                    {
                        "role": "user",
                        "content": user_message
                    }
                ],
                functions=self.functions,
                function_call="auto"
            )
            
            message = response.choices[0].message
            
            # 如果模型决定调用函数
            if message.function_call:
                function_name = message.function_call.name
                function_args = json.loads(message.function_call.arguments)
                
                # 执行函数调用
                function_result = self.execute_function_call(function_name, function_args)
                
                # 第二次调用：将函数结果发送给模型，让它生成最终回复
                final_response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful file management assistant. Provide clear and helpful responses based on the function results."
                        },
                        {
                            "role": "user",
                            "content": user_message
                        },
                        {
                            "role": "function",
                            "name": function_name,
                            "content": function_result
                        }
                    ]
                )
                
                return final_response.choices[0].message.content
            else:
                # 如果不需要调用函数，直接返回模型的回复
                return message.content
                
        except Exception as e:
            logger.error(f"Error processing user request: {str(e)}")
            return f"Error processing request: {str(e)}"
    
    def run_multi_step_task(self, task_description: str) -> str:
        """
        Run a multi-step task that may require multiple function calls
        
        Args:
            task_description (str): Description of the multi-step task
            
        Returns:
            str: Result of the multi-step task
        """
        try:
            logger.info(f"Running multi-step task: {task_description}")
            
            # 将任务分解为步骤
            steps = [
                "首先，请列出../files目录下的所有文件和文件夹",
                "然后，在../files目录下的所有文件末尾追加'ccc'字符",
                "最后，再次列出../files目录下的文件以确认更改"
            ]
            
            results = []
            for i, step in enumerate(steps, 1):
                logger.info(f"Executing step {i}: {step}")
                result = self.process_user_request(step)
                results.append(f"步骤 {i}: {step}\n结果: {result}\n")
            
            return "\n".join(results)
            
        except Exception as e:
            logger.error(f"Error in multi-step task: {str(e)}")
            return f"Error in multi-step task: {str(e)}"

def main():
    """
    Main function to demonstrate function call examples
    主函数，演示function call示例
    """
    try:
        # 创建Function Call示例实例 - 使用指定的配置
        example = FunctionCallExample(
            api_key="api_key",
            base_url="https://sg.uiuiapi.com/v1"
        )
        
        # 示例1: 列出files目录下的所有文件和文件夹
        print("=== 示例1: 列出files目录下的所有文件和文件夹 ===")
        result = example.process_user_request("请列出../files目录下的所有文件和文件夹")
        print(f"结果: {result}\n")
        
        # 示例2: 编辑files目录下的所有文件
        print("=== 示例2: 编辑files目录下的所有文件 ===")
        result = example.process_user_request("请在../files目录下的所有文件末尾追加'ddd'字符")
        print(f"结果: {result}\n")
        
        # 示例3: 多步骤任务
        print("=== 示例3: 多步骤任务 ===")
        result = example.run_multi_step_task("""
        请执行以下操作：
        1. 首先列出../files目录下的所有文件和文件夹
        2. 然后在所有文件末尾追加'eee'字符
        3. 最后再次列出文件以确认更改
        """)
        print(f"结果: {result}\n")
        
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")
        print(f"运行出错: {str(e)}")

if __name__ == "__main__":
    main()