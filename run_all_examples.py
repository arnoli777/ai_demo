#!/usr/bin/env python3
"""
Run all examples script
运行所有示例的脚本
"""

import os
import sys
import subprocess
import logging
from pathlib import Path

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 设置默认的API配置
os.environ["OPENAI_API_KEY"] = "api_key"
os.environ["OPENAI_BASE_URL"] = "https://sg.uiuiapi.com/v1"

def check_environment():
    """
    Check if the environment is properly set up
    检查环境是否正确设置
    """
    logger.info("Checking environment setup...")
    
    # 检查Python版本
    if sys.version_info < (3, 8):
        logger.error("Python 3.8 or higher is required")
        return False
    
    # 检查环境变量
    if not os.getenv("OPENAI_API_KEY"):
        logger.warning("OPENAI_API_KEY environment variable is not set")
        logger.info("Please create a .env file with your OpenAI API key")
        return False
    
    # 检查依赖
    try:
        import openai
        import langchain
        import chromadb
        logger.info("All required dependencies are installed")
    except ImportError as e:
        logger.error(f"Missing dependency: {e}")
        logger.info("Please run: pip install -r requirements.txt")
        return False
    
    return True

def run_example(example_dir: str, description: str):
    """
    Run a specific example
    运行特定示例
    
    Args:
        example_dir (str): Directory containing the example
        description (str): Description of the example
    """
    logger.info(f"Running {description}...")
    
    try:
        # 切换到示例目录
        os.chdir(example_dir)
        
        # 运行示例
        result = subprocess.run(
            [sys.executable, "main.py"],
            capture_output=True,
            text=True,
            timeout=300  # 5分钟超时
        )
        
        if result.returncode == 0:
            logger.info(f"{description} completed successfully")
            print(f"\n=== {description} 输出 ===")
            print(result.stdout)
        else:
            logger.error(f"{description} failed with error: {result.stderr}")
            
    except subprocess.TimeoutExpired:
        logger.error(f"{description} timed out")
    except Exception as e:
        logger.error(f"Error running {description}: {str(e)}")
    finally:
        # 返回根目录
        os.chdir("..")

def main():
    """
    Main function to run all examples
    主函数，运行所有示例
    """
    logger.info("Starting AI Demo Examples")
    logger.info(f"Using API Key: {os.getenv('OPENAI_API_KEY')[:10]}...")
    logger.info(f"Using Base URL: {os.getenv('OPENAI_BASE_URL')}")
    
    # 检查环境
    if not check_environment():
        logger.error("Environment check failed. Please fix the issues above.")
        return
    
    # 定义示例列表
    examples = [
        ("01_basic_prompt", "基本Prompt请求大模型例子"),
        ("02_agent_example", "Agent例子"),
        ("03_function_call", "Function Call例子"),
        ("04_mcp_server", "MCP Server实现"),
        ("05_rag_example", "RAG例子")
    ]
    
    # 运行每个示例
    for example_dir, description in examples:
        if os.path.exists(example_dir):
            print(f"\n{'='*50}")
            print(f"运行: {description}")
            print(f"{'='*50}")
            run_example(example_dir, description)
        else:
            logger.warning(f"Example directory {example_dir} not found")
    
    logger.info("All examples completed")

if __name__ == "__main__":
    main() 