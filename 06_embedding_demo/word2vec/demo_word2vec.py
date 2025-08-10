import os
import numpy as np
from gensim.models import Word2Vec
from sklearn.metrics.pairwise import cosine_similarity
import chromadb
from chromadb.config import Settings

# 读取语料
corpus_file = os.path.join(os.path.dirname(__file__), '../corpus_examples.txt')
with open(corpus_file, 'r', encoding='utf-8') as f:
    lines = [line.strip() for line in f if line.strip() and not line.startswith('#')]

# 分词（简单空格分词，实际可用更好分词工具）
corpus = [list(line) for line in lines]

# 训练Word2Vec
model = Word2Vec(sentences=corpus, vector_size=64, window=3, min_count=1, workers=1)

# 获取句子向量（平均词向量）
def get_sentence_vector(sentence):
    words = list(sentence)
    vectors = [model.wv[w] for w in words if w in model.wv]
    if not vectors:
        return np.zeros(model.vector_size)
    return np.mean(vectors, axis=0)

sentence_vectors = [get_sentence_vector(line) for line in lines]

# 保存向量到txt
with open('vectors.txt', 'w', encoding='utf-8') as f:
    for line, vec in zip(lines, sentence_vectors):
        f.write(f"{line}\t{vec.tolist()}\n")

# 计算相似度并保存
with open('similarity.txt', 'w', encoding='utf-8') as f:
    for i in range(len(lines)):
        for j in range(i+1, len(lines)):
            sim = cosine_similarity([sentence_vectors[i]], [sentence_vectors[j]])[0][0]
            f.write(f"'{lines[i]}' vs '{lines[j]}': {sim:.4f}\n")

# 存入chromadb
client = chromadb.Client(Settings(anonymized_telemetry=False))
collection = client.get_or_create_collection('word2vec_demo')
for idx, (line, vec) in enumerate(zip(lines, sentence_vectors)):
    collection.add(documents=[line], embeddings=[vec.tolist()], ids=[str(idx)])
print('Word2Vec demo finished. 向量和相似度已保存。')
