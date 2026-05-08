def parse_txt_file(file_path: str = None, file_content: bytes = None) -> list[str]:
    """
    解析 TXT 文件，返回分段后的文本列表
    支持：传入文件路径 或 上传的文件二进制内容
    """
    # 读取文本 👉 只改这一行！
    if file_content is not None:  # 原来的是 if file_content:
        text = file_content.decode("utf-8")
    else:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

    # 极简分段（按换行+空行切分，适合本地使用）
    chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]

    return chunks