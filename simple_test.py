#!/usr/bin/env python3
"""
Simple test to verify the fix
简化测试来验证修复
"""

import os
import sys

def test_import():
    """
    Test if we can import the modules without errors
    测试是否可以无错误地导入模块
    """
    print("Testing imports...")
    
    try:
        # 测试基本prompt示例
        sys.path.insert(0, '01_basic_prompt')
        from main import BasicPromptExample
        print("✓ BasicPromptExample imported successfully")
        sys.path.pop(0)
        
        # 测试agent示例
        sys.path.insert(0, '02_agent_example')
        from main import FileAgent
        print("✓ FileAgent imported successfully")
        sys.path.pop(0)
        
        # 测试function call示例
        sys.path.insert(0, '03_function_call')
        from main import FunctionCallExample
        print("✓ FunctionCallExample imported successfully")
        sys.path.pop(0)
        
        # 测试RAG示例
        sys.path.insert(0, '05_rag_example')
        from main import RAGExample
        print("✓ RAGExample imported successfully")
        sys.path.pop(0)
        
        return True
        
    except Exception as e:
        print(f"✗ Import error: {str(e)}")
        return False

def test_instantiation():
    """
    Test if we can create instances without errors
    测试是否可以无错误地创建实例
    """
    print("Testing instantiation...")
    
    try:
        # 测试基本prompt示例实例化
        sys.path.insert(0, '01_basic_prompt')
        from main import BasicPromptExample
        sys.path.pop(0)
        
        # 模拟API密钥
        os.environ["OPENAI_API_KEY"] = "api_key"
        
        example = BasicPromptExample()
        print("✓ BasicPromptExample instantiated successfully")
        
        # 测试自定义base_url
        example_custom = BasicPromptExample(base_url="https://sg.uiuiapi.com/v1")
        print("✓ BasicPromptExample with custom base_url instantiated successfully")
        
        return True
        
    except Exception as e:
        print(f"✗ Instantiation error: {str(e)}")
        return False

def main():
    """
    Main test function
    主测试函数
    """
    print("开始简化测试...")
    print("=" * 30)
    
    # 测试导入
    if test_import():
        print("✓ 所有模块导入成功")
    else:
        print("✗ 模块导入失败")
        return
    
    print()
    
    # 测试实例化
    if test_instantiation():
        print("✓ 实例化测试成功")
    else:
        print("✗ 实例化测试失败")
        return
    
    print()
    print("=" * 30)
    print("✓ 修复验证成功！")
    print("现在您可以运行各个示例了。")

if __name__ == "__main__":
    main() 