import os
from openai import OpenAI
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import chromadb
from chromadb.config import Settings


# 支持从环境变量获取API KEY和BASE URL
api_key = os.getenv('OPENAI_API_KEY')
base_url = os.getenv('OPENAI_BASE_URL')
if not api_key:
    raise ValueError('请设置OPENAI_API_KEY环境变量')
client = OpenAI(api_key=api_key, base_url=base_url)

corpus_file = os.path.join(os.path.dirname(__file__), '../corpus_examples.txt')
with open(corpus_file, 'r', encoding='utf-8') as f:
    lines = [line.strip() for line in f if line.strip() and not line.startswith('#')]

# 获取ada-002 embedding
embeddings = []
for text in lines:
    response = client.embeddings.create(
        input=text,
        model="text-embedding-ada-002"
    )
    embeddings.append(np.array(response.data[0].embedding))

with open('vectors.txt', 'w', encoding='utf-8') as f:
    for line, vec in zip(lines, embeddings):
        f.write(f"{line}\t{vec.tolist()}\n")

with open('similarity.txt', 'w', encoding='utf-8') as f:
    for i in range(len(lines)):
        for j in range(i+1, len(lines)):
            sim = cosine_similarity([embeddings[i]], [embeddings[j]])[0][0]
            f.write(f"'{lines[i]}' vs '{lines[j]}': {sim:.4f}\n")

client = chromadb.Client(Settings(anonymized_telemetry=False))
collection = client.get_or_create_collection('ada002_demo')
for idx, (line, vec) in enumerate(zip(lines, embeddings)):
    collection.add(documents=[line], embeddings=[vec.tolist()], ids=[str(idx)])
print('text-embedding-ada-002 demo finished. 向量和相似度已保存。')
