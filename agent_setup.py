# 🔻 Gerekli kütüphaneleri içe aktar
# - os: dosya yollarını yönetmek için
# - dotenv: .env dosyasından gizli anahtarları almak için
# - autogen: OpenAI tabanlı ajanları çalıştırmak için
import os
from dotenv import load_dotenv
import autogen

# 🔻 .env dosyasını yükle ve API bilgilerini al
# - .env dosyası bu dosyayla aynı klasörde olmalı
# - OPENAI_API_KEY ve OPENAI_API_BASE değerleri alınır
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_API_BASE")

# 🔻 Eğer anahtarlar eksikse hata ver
if not api_key or not base_url:
    raise ValueError("API anahtarı veya BASE_URL .env dosyasında bulunamadı.")

# 🔻 Yapılandırma doğrudan bu dosyada tanımlanır
# - config.json yerine sabit Python listesi kullanılır
config_list = [{
    "model": "gpt-4",
    "api_type": "openai",
    "temperature": 0.7,
    "seed": 42,
    "api_key": api_key,
    "base_url": base_url
}]

# 🔻 AssistantAgent tanımı
# - GPT-4 modelini temsil eder
# - Sistem mesajı ile rolü belirlenir
assistant = autogen.AssistantAgent(
    name="Assistant",
    llm_config={"config_list": config_list},
    system_message="Sen bir AI Asistansın"
)

# 🔻 UserProxyAgent tanımı
# - Kullanıcıyı temsil eder
# - Otomatik cevap sayısı ve kod çalıştırma ayarları belirlenir
user_proxy = autogen.UserProxyAgent(
    name="user_proxy",
    human_input_mode="TERMINATE",  # Kullanıcıdan manuel giriş beklenir
    max_consecutive_auto_reply=1,  # En fazla 1 otomatik cevap verir
    code_execution_config={"use_docker": False}  # Docker kullanılmaz
)

# 🔻 Sohbeti başlat
# - Kullanıcıdan gelen mesajla AssistantAgent tetiklenir
user_proxy.initiate_chat(
    assistant,
    message="Basit bir python fonksiyonu yaz, hesaplanabilir."
)
