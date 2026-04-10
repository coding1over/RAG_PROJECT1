import os

from dotenv import load_dotenv

load_dotenv(override=True)

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY')
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

MILVUS_URI = 'http://42.193.106.129/:19530'
OPENAI_BASE_URL = os.getenv('OPENAI_BASE_URL')

COLLECTION_NAME = 't_collection100'


