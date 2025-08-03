"""
RAG (Retrieval-Augmented Generation) example
RAG例子，实现检索增强生成功能
"""

import os
import logging
from typing import List, Dict, Any, Optional
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
import json

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 加载环境变量
load_dotenv()

class RAGExample:
    """
    RAG example class for retrieval-augmented generation
    RAG示例类，用于检索增强生成
    """
    
    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None):
        """
        Initialize the RAG example
        
        Args:
            api_key (Optional[str]): OpenAI API key
            base_url (Optional[str]): Custom base URL for the API
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key is required")
        
        # 初始化LLM和嵌入模型
        llm_kwargs = {
            "model": "gpt-3.5-turbo",
            "temperature": 0.7,
            "api_key": self.api_key
        }
        if base_url:
            llm_kwargs["base_url"] = base_url
        
        self.llm = ChatOpenAI(**llm_kwargs)
        
        embeddings_kwargs = {"api_key": self.api_key}
        if base_url:
            embeddings_kwargs["base_url"] = base_url
        
        self.embeddings = OpenAIEmbeddings(**embeddings_kwargs)
        
        # 初始化向量数据库
        self.vectorstore = None
        self.qa_chain = None
        
        logger.info("RAGExample initialized successfully")
    
    def create_sample_documents(self) -> List[Document]:
        """
        Create sample documents for demonstration
        创建示例文档用于演示
        
        Returns:
            List[Document]: List of sample documents
        """
        sample_texts = [
            """
            人工智能（Artificial Intelligence，AI）是计算机科学的一个分支，它企图了解智能的实质，
            并生产出一种新的能以人类智能相似的方式做出反应的智能机器。该领域的研究包括机器人、
            语言识别、图像识别、自然语言处理和专家系统等。
            
            人工智能从诞生以来，理论和技术日益成熟，应用领域也不断扩大，可以设想，未来人工智能
            带来的科技产品，将会是人类智慧的"容器"。人工智能可以对人的意识、思维的信息过程的模拟。
            """,
            
            """
            机器学习是人工智能的一个重要分支，它使计算机能够在没有明确编程的情况下学习和改进。
            机器学习算法通过分析数据来识别模式，并使用这些模式来做出预测或决策。
            
            机器学习的主要类型包括：
            1. 监督学习：使用标记的训练数据
            2. 无监督学习：使用未标记的数据
            3. 强化学习：通过与环境交互来学习
            """,
            
            """
            深度学习是机器学习的一个子集，它使用多层神经网络来模拟人脑的工作方式。
            深度学习在图像识别、自然语言处理、语音识别等领域取得了突破性进展。
            
            常见的深度学习框架包括：
            - TensorFlow
            - PyTorch
            - Keras
            - Caffe
            """,
            
            """
            自然语言处理（NLP）是人工智能的一个分支，专注于使计算机能够理解、解释和生成人类语言。
            NLP的应用包括机器翻译、情感分析、文本摘要、问答系统等。
            
            NLP的主要技术包括：
            - 词嵌入
            - 循环神经网络
            - 注意力机制
            - Transformer模型
            """,
            
            """
            Python是一种高级编程语言，以其简洁的语法和强大的功能而闻名。
            Python在数据科学、机器学习、Web开发等领域被广泛使用。
            
            Python的主要特点：
            - 简单易学
            - 跨平台
            - 丰富的库生态系统
            - 强大的社区支持
            """
        ]
        
        documents = []
        for i, text in enumerate(sample_texts):
            doc = Document(
                page_content=text.strip(),
                metadata={"source": f"document_{i+1}", "topic": "AI and Programming"}
            )
            documents.append(doc)
        
        logger.info(f"Created {len(documents)} sample documents")
        return documents
    
    def setup_vectorstore(self, documents: List[Document]) -> None:
        """
        Set up the vector store with documents
        
        Args:
            documents (List[Document]): Documents to add to the vector store
        """
        try:
            logger.info("Setting up vector store...")
            
            # 文本分割器
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200,
                length_function=len,
            )
            
            # 分割文档
            splits = text_splitter.split_documents(documents)
            logger.info(f"Split documents into {len(splits)} chunks")
            
            # 创建向量数据库
            self.vectorstore = Chroma.from_documents(
                documents=splits,
                embedding=self.embeddings,
                persist_directory="./chroma_db"
            )
            
            # 创建检索QA链
            self.qa_chain = RetrievalQA.from_chain_type(
                llm=self.llm,
                chain_type="stuff",
                retriever=self.vectorstore.as_retriever(search_kwargs={"k": 3}),
                return_source_documents=True
            )
            
            logger.info("Vector store setup completed")
            
        except Exception as e:
            logger.error(f"Error setting up vector store: {str(e)}")
            raise
    
    def query_with_rag(self, question: str) -> Dict[str, Any]:
        """
        Query the RAG system with a question
        
        Args:
            question (str): The question to ask
            
        Returns:
            Dict[str, Any]: Response with answer and source documents
        """
        try:
            logger.info(f"Querying RAG system: {question}")
            
            if not self.qa_chain:
                raise ValueError("RAG system not initialized. Please call setup_vectorstore first.")
            
            # 执行查询
            result = self.qa_chain({"query": question})
            
            # 提取源文档信息
            source_docs = []
            for doc in result["source_documents"]:
                source_docs.append({
                    "content": doc.page_content[:200] + "...",
                    "metadata": doc.metadata
                })
            
            response = {
                "answer": result["result"],
                "source_documents": source_docs,
                "question": question
            }
            
            logger.info("RAG query completed successfully")
            return response
            
        except Exception as e:
            logger.error(f"Error in RAG query: {str(e)}")
            return {"error": str(e)}
    
    def similarity_search(self, query: str, k: int = 3) -> List[Document]:
        """
        Perform similarity search in the vector store
        
        Args:
            query (str): The search query
            k (int): Number of results to return
            
        Returns:
            List[Document]: Similar documents
        """
        try:
            logger.info(f"Performing similarity search: {query}")
            
            if not self.vectorstore:
                raise ValueError("Vector store not initialized")
            
            results = self.vectorstore.similarity_search(query, k=k)
            logger.info(f"Found {len(results)} similar documents")
            return results
            
        except Exception as e:
            logger.error(f"Error in similarity search: {str(e)}")
            return []
    
    def add_documents(self, documents: List[Document]) -> None:
        """
        Add new documents to the vector store
        
        Args:
            documents (List[Document]): New documents to add
        """
        try:
            logger.info(f"Adding {len(documents)} new documents to vector store")
            
            if not self.vectorstore:
                raise ValueError("Vector store not initialized")
            
            # 文本分割
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200,
                length_function=len,
            )
            
            splits = text_splitter.split_documents(documents)
            
            # 添加到向量数据库
            self.vectorstore.add_documents(splits)
            
            # 重新创建QA链
            self.qa_chain = RetrievalQA.from_chain_type(
                llm=self.llm,
                chain_type="stuff",
                retriever=self.vectorstore.as_retriever(search_kwargs={"k": 3}),
                return_source_documents=True
            )
            
            logger.info("Documents added successfully")
            
        except Exception as e:
            logger.error(f"Error adding documents: {str(e)}")
            raise

def main():
    """
    Main function to demonstrate RAG examples
    主函数，演示RAG示例
    """
    try:
        # 创建RAG示例实例 - 使用指定的配置
        rag = RAGExample(
            api_key="api_key",
            base_url="https://sg.uiuiapi.com/v1"
        )
        
        # 创建示例文档
        print("=== 创建示例文档 ===")
        documents = rag.create_sample_documents()
        print(f"创建了 {len(documents)} 个示例文档\n")
        
        # 设置向量数据库
        print("=== 设置向量数据库 ===")
        rag.setup_vectorstore(documents)
        print("向量数据库设置完成\n")
        
        # 示例1: 基本RAG查询
        print("=== 示例1: 基本RAG查询 ===")
        question = "什么是人工智能？"
        result = rag.query_with_rag(question)
        print(f"问题: {result['question']}")
        print(f"答案: {result['answer']}")
        print(f"源文档数量: {len(result['source_documents'])}")
        print()
        
        # 示例2: 相似性搜索
        print("=== 示例2: 相似性搜索 ===")
        search_query = "机器学习算法"
        similar_docs = rag.similarity_search(search_query, k=2)
        print(f"搜索查询: {search_query}")
        print(f"找到 {len(similar_docs)} 个相似文档:")
        for i, doc in enumerate(similar_docs, 1):
            print(f"文档 {i}: {doc.page_content[:100]}...")
        print()
        
        # 示例3: 复杂查询
        print("=== 示例3: 复杂查询 ===")
        complex_question = "深度学习和机器学习有什么区别？"
        result = rag.query_with_rag(complex_question)
        print(f"问题: {result['question']}")
        print(f"答案: {result['answer']}")
        print()
        
        # 示例4: 添加新文档
        print("=== 示例4: 添加新文档 ===")
        new_doc = Document(
            page_content="""
            大语言模型（Large Language Models, LLMs）是近年来人工智能领域的重要突破。
            这些模型通过在海量文本数据上训练，能够理解和生成人类语言。
            
            主要的大语言模型包括：
            - GPT系列（OpenAI）
            - BERT（Google）
            - T5（Google）
            - LLaMA（Meta）
            
            大语言模型在自然语言处理、代码生成、文本摘要等任务上表现出色。
            """,
            metadata={"source": "new_document", "topic": "Large Language Models"}
        )
        
        rag.add_documents([new_doc])
        print("新文档添加完成")
        
        # 测试新文档的查询
        new_question = "什么是大语言模型？"
        result = rag.query_with_rag(new_question)
        print(f"问题: {result['question']}")
        print(f"答案: {result['answer']}")
        print()
        
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")
        print(f"运行出错: {str(e)}")

if __name__ == "__main__":
    main() 