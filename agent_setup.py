import json
import autogen

# JSON dosyasından config oku
with open("config.json", "r", encoding="utf-8") as f:
    config_list = json.load(f)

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
    message="Basit bir python fonsiyonu yaz hesaplanabilir."
)
