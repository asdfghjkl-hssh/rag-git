import chromadb
from chromadb.utils import embedding_functions

# 本地持久化 Chroma（项目根目录自动创建 chroma_db 文件夹）
CHROMA_PATH = "./chroma_db"

# 初始化 Chroma 客户端
client = chromadb.PersistentClient(path=CHROMA_PATH)

# 默认向量嵌入（本地运行，不用 API Key）
embedding_func = embedding_functions.DefaultEmbeddingFunction()

# 获取/创建集合（存储知识库文本）
def get_chroma_collection():
    collection = client.get_or_create_collection(
        name="local_kb_collection",
        embedding_function=embedding_func
    )
    return collection