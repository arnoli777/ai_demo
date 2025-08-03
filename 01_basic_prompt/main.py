"""
Basic prompt example for large language model interaction
基本prompt请求大模型例子
"""

import os
import logging
from typing import Optional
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

class BasicPromptExample:
    """
    Basic prompt example class for demonstrating simple LLM interactions
    基本prompt示例类，用于演示简单的LLM交互
    """
    
    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None):
        """
        Initialize the BasicPromptExample
        
        Args:
            api_key (Optional[str]): OpenAI API key, if not provided will use environment variable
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
        logger.info("BasicPromptExample initialized successfully")
    
    def simple_chat(self, message: str, model: str = "gpt-3.5-turbo") -> str:
        """
        Perform a simple chat completion with the LLM
        
        Args:
            message (str): The input message to send to the model
            model (str): The model to use for completion
            
        Returns:
            str: The model's response
        """
        try:
            logger.info(f"Sending message to {model}: {message[:50]}...")
            
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "user", "content": message}
                ],
                max_tokens=1000,
                temperature=0.7
            )
            
            result = response.choices[0].message.content
            logger.info(f"Received response from {model}")
            return result
            
        except Exception as e:
            logger.error(f"Error in simple_chat: {str(e)}")
            raise
    
    def structured_prompt(self, topic: str, style: str = "informative") -> str:
        """
        Use a structured prompt template
        
        Args:
            topic (str): The topic to ask about
            style (str): The style of response (informative, creative, technical)
            
        Returns:
            str: The model's response
        """
        prompt_template = f"""
        Please provide a {style} response about {topic}.
        
        Requirements:
        - Be clear and concise
        - Include relevant examples if appropriate
        - Use a {style} tone
        
        Topic: {topic}
        """
        
        return self.simple_chat(prompt_template)
    
    def multi_turn_conversation(self, messages: list[str]) -> list[str]:
        """
        Perform a multi-turn conversation
        
        Args:
            messages (list[str]): List of messages in the conversation
            
        Returns:
            list[str]: List of responses from the model
        """
        responses = []
        conversation_history = []
        
        for i, message in enumerate(messages):
            logger.info(f"Processing message {i+1}/{len(messages)}")
            
            # 添加用户消息到对话历史
            conversation_history.append({"role": "user", "content": message})
            
            try:
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=conversation_history,
                    max_tokens=500,
                    temperature=0.7
                )
                
                assistant_message = response.choices[0].message.content
                responses.append(assistant_message)
                
                # 添加助手回复到对话历史
                conversation_history.append({"role": "assistant", "content": assistant_message})
                
            except Exception as e:
                logger.error(f"Error in multi-turn conversation: {str(e)}")
                responses.append(f"Error: {str(e)}")
        
        return responses

def main():
    """
    Main function to demonstrate basic prompt examples
    主函数，演示基本prompt示例
    """
    try:
        # 创建示例实例 - 使用指定的配置
        example = BasicPromptExample(
            api_key="api_key",
            base_url="https://sg.uiuiapi.com/v1"
        )
        
        # 示例1: 简单对话
        print("=== 示例1: 简单对话 ===")
        response = example.simple_chat("请介绍一下人工智能的发展历史")
        print(f"AI回复: {response}\n")
        
        # 示例2: 结构化prompt
        print("=== 示例2: 结构化prompt ===")
        response = example.structured_prompt("机器学习", "technical")
        print(f"AI回复: {response}\n")
        
        # 示例3: 多轮对话
        print("=== 示例3: 多轮对话 ===")
        conversation = [
            "你好，我想了解Python编程",
            "Python有哪些主要的数据结构？",
            "请详细解释列表和字典的区别"
        ]
        
        responses = example.multi_turn_conversation(conversation)
        for i, (msg, resp) in enumerate(zip(conversation, responses)):
            print(f"用户: {msg}")
            print(f"AI: {resp}\n")
            
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")
        print(f"运行出错: {str(e)}")

if __name__ == "__main__":
    main() 