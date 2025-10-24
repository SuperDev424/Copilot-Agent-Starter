import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# 加载 .env 文件中的环境变量
load_dotenv()

# 从环境变量读取配置
api_key = os.getenv("OPENAI_API_KEY")
api_base = os.getenv("OPENAI_API_BASE")
model_id = os.getenv("OPENAI_API_MODEL_ID")


# 初始化 ChatOpenAI（兼容百炼 Qwen）
llm_model = ChatOpenAI(
    model=model_id,
    api_key=api_key,
    base_url=api_base,
    temperature=0.7,
)