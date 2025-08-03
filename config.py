"""
Configuration file for AI Demo
AI Demo配置文件
"""

import os
from typing import Optional

# OpenAI API配置
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "api_key")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://sg.uiuiapi.com/v1")  # 默认使用指定的API端点

# 默认模型配置
DEFAULT_MODEL = "gpt-3.5-turbo"
DEFAULT_TEMPERATURE = 0.7
DEFAULT_MAX_TOKENS = 1000

# 向量数据库配置
VECTOR_DB_PERSIST_DIR = "./chroma_db"

# 日志配置
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

def get_openai_config() -> dict:
    """
    Get OpenAI configuration
    
    Returns:
        dict: OpenAI configuration dictionary
    """
    config = {
        "api_key": OPENAI_API_KEY,
        "model": DEFAULT_MODEL,
        "temperature": DEFAULT_TEMPERATURE,
        "max_tokens": DEFAULT_MAX_TOKENS
    }
    
    if OPENAI_BASE_URL:
        config["base_url"] = OPENAI_BASE_URL
    
    return config

def validate_config() -> bool:
    """
    Validate the configuration
    
    Returns:
        bool: True if configuration is valid
    """
    if not OPENAI_API_KEY:
        print("错误: 未设置 OPENAI_API_KEY 环境变量")
        print("请创建 .env 文件并添加您的API密钥:")
        print("OPENAI_API_KEY=your_api_key_here")
        if OPENAI_BASE_URL:
            print(f"OPENAI_BASE_URL={OPENAI_BASE_URL}")
        return False
    
    return True 