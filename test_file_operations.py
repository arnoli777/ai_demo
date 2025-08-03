#!/usr/bin/env python3
"""
Test file operations
测试文件操作
"""

import os
import sys

def test_list_files():
    """
    Test listing files in the files directory
    测试列出files目录下的文件
    """
    print("=== 测试列出文件 ===")
    
    files_dir = "../files"
    if not os.path.exists(files_dir):
        print(f"目录 {files_dir} 不存在")
        return
    
    print(f"目录 {files_dir} 下的文件:")
    for root, dirs, files in os.walk(files_dir):
        level = root.replace(files_dir, '').count(os.sep)
        indent = ' ' * 2 * level
        print(f"{indent}{os.path.basename(root)}/")
        subindent = ' ' * 2 * (level + 1)
        for file in files:
            print(f"{subindent}{file}")

def test_edit_files():
    """
    Test editing files in the files directory
    测试编辑files目录下的文件
    """
    print("\n=== 测试编辑文件 ===")
    
    files_dir = "../files"
    if not os.path.exists(files_dir):
        print(f"目录 {files_dir} 不存在")
        return
    
    edited_files = []
    
    for root, dirs, files in os.walk(files_dir):
        for file in files:
            file_path = os.path.join(root, file)
            
            # 确保只处理指定目录下的文件
            abs_directory = os.path.abspath(files_dir)
            abs_file_path = os.path.abspath(file_path)
            
            if not abs_file_path.startswith(abs_directory):
                print(f"跳过目录外的文件: {file_path}")
                continue
            
            try:
                # 读取文件内容
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # 追加测试文本
                new_content = content + "_TEST"
                
                # 写回文件
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                
                edited_files.append(file_path)
                print(f"成功编辑文件: {file_path}")
                
            except Exception as e:
                print(f"编辑文件失败 {file_path}: {str(e)}")
    
    print(f"\n总共编辑了 {len(edited_files)} 个文件")

def main():
    """
    Main test function
    主测试函数
    """
    print("开始测试文件操作...")
    
    # 测试列出文件
    test_list_files()
    
    # 测试编辑文件
    test_edit_files()
    
    print("\n测试完成！")

if __name__ == "__main__":
    main() 