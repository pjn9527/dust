import os
from dotenv import load_dotenv

# 自动加载 .env 文件中的机密变量
load_dotenv()

API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = "https://api.deepseek.com"
MODEL_NAME = "deepseek-v4-flash"

# 目录与文件路径配置
EXHIBITS_DIR = "exhibits"
MEMORY_FILE = "ghost_chronicles.txt"

# 引擎参数
MAX_STEPS = 15

# 确保展览馆目录在运行时存在
os.makedirs(EXHIBITS_DIR, exist_ok=True)