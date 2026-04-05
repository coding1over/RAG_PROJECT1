from langchain_openai import OpenAIEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
from utils.env_utils import OPENAI_API_KEY

# openai_embedding = OpenAIEmbeddings(
#     openai_api_key=OPENAI_API_KEY,
#     openai_api_base="https://xiaoai.plus/v1"
# )

model_name = "BAAI/bge-small-zh-v1.5"
model_kwargs = {"device": "cpu"}
encode_kwargs = {"normalize_embeddings": True}
bge_embedding = HuggingFaceEmbeddings(
    model_name=model_name, model_kwargs=model_kwargs, encode_kwargs=encode_kwargs
)


# # ===================== 本地 BGE 嵌入（你要的版本）=====================
#
# # 本地模型路径
# LOCAL_BGE_PATH = r"D:\my_project\RAG_PROJECT\models\models--BAAI--bge-small-zh-v1.5"
#
# # 正确加载本地模型（这是唯一能跑的写法）
# bge_embedding = HuggingFaceEmbeddings(
#     model_name="BAAI/bge-small-zh-v1.5",  # 写模型名
#     model_kwargs={
#         "device": "cpu",
#         "local_files_only": True,  # 强制只看本地
#         "trust_remote_code": True
#     },
#     encode_kwargs={"normalize_embeddings": True},
#     cache_folder=LOCAL_BGE_PATH  # 这里填你的本地路径！！！
# )


