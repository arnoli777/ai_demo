"""
Safe file operations utility
安全的文件操作工具
"""

import os
import logging
from typing import List, Tuple

logger = logging.getLogger(__name__)

def is_safe_directory(directory: str, allowed_base: str = None) -> bool:
    """
    Check if the directory is safe to operate on
    
    Args:
        directory (str): Directory path to check
        allowed_base (str): Allowed base directory path
        
    Returns:
        bool: True if directory is safe
    """
    try:
        # 获取绝对路径
        abs_directory = os.path.abspath(directory)
        
        # 如果没有指定允许的基础目录，默认只允许files目录
        if allowed_base is None:
            allowed_base = os.path.abspath("files")
        
        # 检查目录是否在允许的范围内
        if not abs_directory.startswith(allowed_base):
            logger.warning(f"Directory {directory} is not in allowed base {allowed_base}")
            return False
        
        return True
        
    except Exception as e:
        logger.error(f"Error checking directory safety: {str(e)}")
        return False

def safe_list_files(directory: str) -> Tuple[List[str], List[str]]:
    """
    Safely list files in a directory
    
    Args:
        directory (str): Directory to list files from
        
    Returns:
        Tuple[List[str], List[str]]: (files, directories)
    """
    files = []
    directories = []
    
    try:
        if not is_safe_directory(directory):
            return files, directories
        
        if not os.path.exists(directory):
            logger.warning(f"Directory {directory} does not exist")
            return files, directories
        
        for root, dirs, filenames in os.walk(directory):
            # 只处理安全的目录
            if not is_safe_directory(root, os.path.abspath(directory)):
                continue
                
            for dirname in dirs:
                dir_path = os.path.join(root, dirname)
                if is_safe_directory(dir_path, os.path.abspath(directory)):
                    directories.append(dir_path)
            
            for filename in filenames:
                file_path = os.path.join(root, filename)
                if is_safe_directory(file_path, os.path.abspath(directory)):
                    files.append(file_path)
        
        return files, directories
        
    except Exception as e:
        logger.error(f"Error listing files: {str(e)}")
        return files, directories

def safe_edit_files(directory: str, append_text: str) -> Tuple[List[str], List[str]]:
    """
    Safely edit files in a directory
    
    Args:
        directory (str): Directory to edit files in
        append_text (str): Text to append to files
        
    Returns:
        Tuple[List[str], List[str]]: (success_files, error_files)
    """
    success_files = []
    error_files = []
    
    try:
        if not is_safe_directory(directory):
            logger.error(f"Directory {directory} is not safe to edit")
            return success_files, error_files
        
        files, _ = safe_list_files(directory)
        
        for file_path in files:
            try:
                # 再次检查文件安全性
                if not is_safe_directory(file_path, os.path.abspath(directory)):
                    continue
                
                # 读取文件内容
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # 追加文本
                new_content = content + append_text
                
                # 写回文件
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                
                success_files.append(file_path)
                logger.info(f"Successfully edited file: {file_path}")
                
            except Exception as e:
                error_files.append(f"{file_path}: {str(e)}")
                logger.error(f"Error editing file {file_path}: {str(e)}")
        
        return success_files, error_files
        
    except Exception as e:
        logger.error(f"Error in safe_edit_files: {str(e)}")
        return success_files, error_files 