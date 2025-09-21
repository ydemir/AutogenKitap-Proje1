import os
import json
from dotenv import load_dotenv
import autogen

# .env dosyasını yükle
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_API_BASE")

# config.json dosyasını yükle
with open(os.path.join(os.path.dirname(__file__), 'config.json'), 'r', encoding='utf-8') as f:
    config_list_raw = json.load(f)

config = config_list_raw[0]

config_list = [{
    "model": config["model"],
    "api_type": config["api_type"],
    "temperature": config["temperature"],
    "seed": config["seed"],
    "api_key": api_key,
    "base_url": base_url
}]

assistant = autogen.AssistantAgent(
    name="Assistant",
    llm_config={"config_list": config_list},
    system_message="Sen bir AI Asistansın"
)

user_proxy = autogen.UserProxyAgent(
    name="user_proxy",
    human_input_mode="TERMINATE",
    max_consecutive_auto_reply=1,
    code_execution_config={"use_docker": False}
)

user_proxy.initiate_chat(
    assistant,
    message="Basit bir python fonksiyonu yaz, hesaplanabilir."
)
