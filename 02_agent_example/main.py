"""
Agent example with file operation tools
Agent例子，包含文件操作工具
"""

import os
import logging
from typing import List, Dict, Any
from dotenv import load_dotenv
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_openai import ChatOpenAI
from langchain.tools import BaseTool
from langchain.schema import BaseMessage, HumanMessage
from langchain.prompts import PromptTemplate
from pydantic import BaseModel, Field
import glob

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 加载环境变量
load_dotenv()

class ListFilesInput(BaseModel):
    """Input schema for list files tool"""
    directory: str = Field(description="Directory path to list files from")

class EditFilesInput(BaseModel):
    """Input schema for edit files tool"""
    directory: str = Field(description="Directory path to edit files in")
    append_text: str = Field(description="Text to append to all files")

class ListFilesTool(BaseTool):
    """
    Tool for listing all files and directories in a given path
    列出指定路径下所有文件和目录的工具
    """
    name: str = "list_files"
    description: str = "List all files and directories in a given directory path"
    args_schema: type[BaseModel] = ListFilesInput
    
    def _run(self, directory: str) -> str:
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

class EditFilesTool(BaseTool):
    """
    Tool for editing all files in a directory by appending text
    编辑目录下所有文件的工具，在文件末尾追加文本
    """
    name: str = "edit_files"
    description: str = "Edit all files in a directory by appending text to each file"
    args_schema: type[BaseModel] = EditFilesInput
    
    def _run(self, directory: str, append_text: str) -> str:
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

class FileAgent:
    """
    Agent class for file operations with multiple tools
    文件操作Agent类，包含多个工具
    """
    
    def __init__(self, api_key: str = None, base_url: str = None):
        """
        Initialize the FileAgent
        
        Args:
            api_key (str): OpenAI API key
            base_url (str): Custom base URL for the API
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key is required")
        
        # 初始化LLM
        llm_kwargs = {
            "model": "gpt-3.5-turbo",
            "temperature": 0,
            "api_key": self.api_key
        }
        if base_url:
            llm_kwargs["base_url"] = base_url
        
        self.llm = ChatOpenAI(**llm_kwargs)
        
        # 创建工具列表
        self.tools = [
            ListFilesTool(),
            EditFilesTool()
        ]
        
        # 创建Agent
        self.agent = create_openai_tools_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=self._create_prompt()
        )
        
        # 创建Agent执行器
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True
        )
        
        logger.info("FileAgent initialized successfully")
    
    def _create_prompt(self) -> PromptTemplate:
        """
        Create the system prompt for the agent
        
        Returns:
            PromptTemplate: System prompt template
        """
        template = """You are a helpful file management assistant. You have access to tools that can:
1. List all files and directories in a given path
2. Edit all files in a directory by appending text

When working with files, always be careful and precise. If you need to:
- List files: Use the list_files tool
- Edit files: Use the edit_files tool

Always provide clear feedback about what you're doing and the results of your actions.

User input: {input}
{agent_scratchpad}"""
        
        return PromptTemplate.from_template(template)

    def run_task(self, task: str) -> str:
        """
        Run a task using the agent
        
        Args:
            task (str): The task description
            
        Returns:
            str: The result of the task
        """
        try:
            logger.info(f"Running task: {task}")
            result = self.agent_executor.invoke({"input": task})
            logger.info("Task completed successfully")
            return result["output"]
            
        except Exception as e:
            logger.error(f"Error running task: {str(e)}")
            return f"Error running task: {str(e)}"

def main():
    """
    Main function to demonstrate agent examples
    主函数，演示agent示例
    """
    try:
        # 创建Agent实例 - 使用指定的配置
        agent = FileAgent(
            api_key="api_key",
            base_url="https://sg.uiuiapi.com/v1"
        )
        
        # 示例1: 列出files目录下的所有文件和文件夹
        print("=== 示例1: 列出files目录下的所有文件和文件夹 ===")
        result = agent.run_task("请列出../files目录下的所有文件和文件夹")
        print(f"结果: {result}\n")
        
        # 示例2: 编辑files目录下的所有文件
        print("=== 示例2: 编辑files目录下的所有文件 ===")
        result = agent.run_task("请在../files目录下的所有文件末尾追加'aaa'字符")
        print(f"结果: {result}\n")
        
        # 示例3: 多工具联动 - 先列出文件，再编辑文件
        print("=== 示例3: 多工具联动 ===")
        result = agent.run_task("""
        请执行以下操作：
        1. 首先列出../files目录下的所有文件和文件夹
        2. 然后在所有文件末尾追加'bbb'字符
        3. 最后再次列出文件以确认更改
        """)
        print(f"结果: {result}\n")
        
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")
        print(f"运行出错: {str(e)}")

if __name__ == "__main__":
    main() 