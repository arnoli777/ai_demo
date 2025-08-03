#!/usr/bin/env python3
"""
Test Function Call file operations
测试Function Call文件操作
"""

import os
import sys
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_function_call_edit():
    """
    Test the edit_files function directly
    直接测试edit_files函数
    """
    print("=== 测试Function Call文件编辑功能 ===")
    
    # 模拟FunctionCallExample的edit_files方法
    def edit_files(directory: str, append_text: str) -> str:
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
    
    # 测试编辑files目录
    files_dir = "../files"
    result = edit_files(files_dir, "_FUNCTION_CALL_TEST")
    
    print("编辑结果:")
    print(result)
    
    # 检查文件是否被修改
    print("\n=== 检查文件内容 ===")
    for root, dirs, files in os.walk(files_dir):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                print(f"{file_path}: {content.strip()}")
            except Exception as e:
                print(f"读取文件失败 {file_path}: {str(e)}")

def main():
    """
    Main test function
    主测试函数
    """
    print("开始测试Function Call文件编辑...")
    test_function_call_edit()
    print("\n测试完成！")

if __name__ == "__main__":
    main() 