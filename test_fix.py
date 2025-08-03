#!/usr/bin/env python3
"""
Test script to verify the fix
测试脚本来验证修复是否有效
"""

import os
import sys
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def test_basic_prompt():
    """
    Test the basic prompt example
    测试基本prompt示例
    """
    print("Testing basic prompt example...")
    
    try:
        # 导入并测试基本prompt示例
        sys.path.append('01_basic_prompt')
        from main import BasicPromptExample
        
        # 测试使用默认配置
        example = BasicPromptExample()
        print("✓ BasicPromptExample with default config created successfully")
        
        # 测试使用自定义base_url
        example_custom = BasicPromptExample(base_url="https://api.openai.com/v1")
        print("✓ BasicPromptExample with custom base_url created successfully")
        
        return True
        
    except Exception as e:
        print(f"✗ Error in basic prompt test: {str(e)}")
        return False

def test_agent_example():
    """
    Test the agent example
    测试agent示例
    """
    print("Testing agent example...")
    
    try:
        # 导入并测试agent示例
        sys.path.append('02_agent_example')
        from main import FileAgent
        
        # 测试使用默认配置
        agent = FileAgent()
        print("✓ FileAgent with default config created successfully")
        
        # 测试使用自定义base_url
        agent_custom = FileAgent(base_url="https://api.openai.com/v1")
        print("✓ FileAgent with custom base_url created successfully")
        
        return True
        
    except Exception as e:
        print(f"✗ Error in agent test: {str(e)}")
        return False

def test_function_call():
    """
    Test the function call example
    测试function call示例
    """
    print("Testing function call example...")
    
    try:
        # 导入并测试function call示例
        sys.path.append('03_function_call')
        from main import FunctionCallExample
        
        # 测试使用默认配置
        example = FunctionCallExample()
        print("✓ FunctionCallExample with default config created successfully")
        
        # 测试使用自定义base_url
        example_custom = FunctionCallExample(base_url="https://api.openai.com/v1")
        print("✓ FunctionCallExample with custom base_url created successfully")
        
        return True
        
    except Exception as e:
        print(f"✗ Error in function call test: {str(e)}")
        return False

def test_rag_example():
    """
    Test the RAG example
    测试RAG示例
    """
    print("Testing RAG example...")
    
    try:
        # 导入并测试RAG示例
        sys.path.append('05_rag_example')
        from main import RAGExample
        
        # 测试使用默认配置
        rag = RAGExample()
        print("✓ RAGExample with default config created successfully")
        
        # 测试使用自定义base_url
        rag_custom = RAGExample(base_url="https://api.openai.com/v1")
        print("✓ RAGExample with custom base_url created successfully")
        
        return True
        
    except Exception as e:
        print(f"✗ Error in RAG test: {str(e)}")
        return False

def main():
    """
    Main test function
    主测试函数
    """
    print("开始测试修复后的代码...")
    print("=" * 50)
    
    # 检查环境变量
    if not os.getenv("OPENAI_API_KEY"):
        print("警告: 未设置 OPENAI_API_KEY 环境变量")
        print("某些测试可能会失败")
        print()
    
    # 运行测试
    tests = [
        test_basic_prompt,
        test_agent_example,
        test_function_call,
        test_rag_example
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("✓ 所有测试通过！修复成功。")
    else:
        print("✗ 部分测试失败，请检查错误信息。")

if __name__ == "__main__":
    main() 