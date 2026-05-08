from langchain_core.prompts import PromptTemplate

from file_upload.file_parser import parse_txt_file
from chroma_config.chroma_db import get_chroma_collection
from langchain_openai import ChatOpenAI
import os

llm=ChatOpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen3-max",
    temperature=0.7,
)

# 提示词模板（RAG核心）
prompt = PromptTemplate(
    template="""根据下面的知识库内容回答问题，不要编造答案：
知识库：{context}
问题：{question}
回答：""",
    input_variables=["context", "question"]
)

# ----------------------
# 1. 上传TXT文本 → 存入Chroma
# ----------------------
def add_txt_to_chroma(file_content: bytes, filename: str):
    # 解析文本
    chunks = parse_txt_file(file_content=file_content)
    collection = get_chroma_collection()

    # 批量存入向量库
    ids = [f"{filename}_{i}" for i in range(len(chunks))]
    collection.add(
        documents=chunks,
        ids=ids,
        metadatas=[{"filename": filename} for _ in chunks]
    )
    return len(chunks)

# ----------------------
# 2. 根据问题检索 + AI回答
# ----------------------
def ask_rag(question: str):
    collection = get_chroma_collection()
    # 检索相关文本
    results = collection.query(query_texts=[question], n_results=3)
    context = "\n".join(results["documents"][0])

    # AI生成回答
    chain = prompt | llm
    answer = chain.invoke({"context": context, "question": question}).content
    return answer, context
if __name__ == "__main__":
    # ================= 第一步：检查API_KEY是否配置 =================
    if not os.getenv("DASHSCOPE_API_KEY"):
        print("❌ 请先配置环境变量 DASHSCOPE_API_KEY！")
        exit()

    # ================= 第二步：模拟上传TXT文件（测试用文本） =================
    # 模拟一段本地知识库文本（你可以改成自己的内容）
    test_txt_content = """
    我的个人知识库测试内容：
    1. 我最喜欢的编程语言是Python
    2. 我正在开发一个本地RAG知识库项目
    3. 我使用的向量数据库是Chroma
    """
    # 转为字节流（模拟上传的文件）
    file_bytes = test_txt_content.encode("utf-8")

    # 存入Chroma向量库
    print("🔄 正在将测试文本存入Chroma...")
    chunk_num = add_txt_to_chroma(file_bytes, "测试文档.txt")
    print(f"✅ 文本分段完成，共存入 {chunk_num} 条数据")

    # ================= 第三步：提问测试（RAG检索+AI回答） =================
    print("\n🔍 开始提问测试...")
    user_question = "开发什么项目？"  # 你的问题
    answer, context = ask_rag(user_question)

    # ================= 第四步：打印结果 =================
    print("="*50)
    print(f"❓ 用户问题：{user_question}")
    print(f"📄 检索到的知识库内容：\n{context}")
    print(f"🤖 AI回答：\n{answer}")
    print("="*50)
