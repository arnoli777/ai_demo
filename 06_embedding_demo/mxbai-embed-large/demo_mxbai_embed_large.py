import os
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import chromadb
from chromadb.config import Settings

corpus_file = os.path.join(os.path.dirname(__file__), '../corpus_examples.txt')
with open(corpus_file, 'r', encoding='utf-8') as f:
    lines = [line.strip() for line in f if line.strip() and not line.startswith('#')]

# mxbai-embed-large模型
model = SentenceTransformer('mixedbread-ai/mxbai-embed-large-v1')
embeddings = model.encode(lines, normalize_embeddings=True)

with open('vectors.txt', 'w', encoding='utf-8') as f:
    for line, vec in zip(lines, embeddings):
        f.write(f"{line}\t{vec.tolist()}\n")

with open('similarity.txt', 'w', encoding='utf-8') as f:
    for i in range(len(lines)):
        for j in range(i+1, len(lines)):
            sim = cosine_similarity([embeddings[i]], [embeddings[j]])[0][0]
            f.write(f"'{lines[i]}' vs '{lines[j]}': {sim:.4f}\n")

client = chromadb.Client(Settings(anonymized_telemetry=False))
collection = client.get_or_create_collection('mxbai_embed_large_demo')
for idx, (line, vec) in enumerate(zip(lines, embeddings)):
    collection.add(documents=[line], embeddings=[vec.tolist()], ids=[str(idx)])
print('mxbai-embed-large demo finished. 向量和相似度已保存。')
