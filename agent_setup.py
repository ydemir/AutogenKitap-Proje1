# 🔻 Gerekli kütüphaneleri içe aktar
# - os: dosya ve klasör yollarını yönetmek için
# - dotenv: .env dosyasından API anahtarlarını almak için
# - autogen: OpenAI tabanlı ajanları oluşturmak için
# - logging: hata ayıklama ve işlem akışını izlemek için
import os
from dotenv import load_dotenv
import autogen
import logging

# 🔻 .env dosyasının yolunu belirle ve yükle
# - Bu dosya proje klasöründe yer almalı
# - İçinde OPENAI_API_KEY ve OPENAI_API_BASE tanımlı olmalı
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path=env_path)

# 🔻 Ortam değişkenlerinden API anahtarı ve URL'yi al
api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_API_BASE")

# 🔻 Anahtarlar eksikse kullanıcıyı uyar
# - Kodun çalışabilmesi için bu iki değer zorunludur
if not api_key or not base_url:
    raise ValueError("API anahtarı veya BASE_URL .env dosyasında bulunamadı.")

# 🔻 Autogen yapılandırmasını tanımla
# - config.json kullanılmaz, yapı doğrudan Python içinde sabitlenmiştir
# - GPT-4 modeli, sıcaklık ve seed değeri belirlenmiştir
config_list = [{
    "model": "gpt-4",                # Kullanılacak model
    "api_type": "openai",            # API tipi
    "temperature": 0.7,              # Yanıt çeşitliliği (0.0 sabit, 1.0 rastgele)
    "seed": 42,                      # Rastgelelik için sabit tohum
    "api_key": api_key,              # .env'den alınan API anahtarı
    "base_url": base_url             # .env'den alınan API adresi
}]

# 🔻 AssistantAgent tanımı
# - GPT-4 modelini temsil eder
# - Sistem mesajı ile rol tanımı yapılır
assistant = autogen.AssistantAgent(
    name="Assistant",                        # Ajanın adı
    llm_config={"config_list": config_list}, # Model yapılandırması
    system_message="Sen bir AI Asistansın"   # Rol tanımı
)

# 🔻 UserProxyAgent tanımı
# - Kullanıcıyı temsil eder
# - Kod çalıştırma ve otomatik yanıt ayarları yapılır
user_proxy = autogen.UserProxyAgent(
    name="user_proxy",                       # Kullanıcı ajanının adı
    human_input_mode="TERMINATE",            # Manuel giriş beklenir
    max_consecutive_auto_reply=1,            # En fazla 1 otomatik yanıt verir
    code_execution_config={"use_docker": False}  # Docker kullanılmaz
)

# 🔻 Hata ayıklama günlüğünü etkinleştir
# - DEBUG seviyesinde tüm işlem akışı terminalde görünür
logging.basicConfig(level=logging.DEBUG)

# 🔻 Sohbeti başlat
# - Assistant'tan hem fonksiyon tanımı hem örnek kullanım tek kod bloğunda istenir
# - reply_func ile konuşma akışı terminalde yazdırılır
user_proxy.initiate_chat(
    assistant,
    message="Fonksiyon tanımı ve örnek kullanımını tek kod bloğunda ver: iki sayıyı toplayan basit bir Python fonksiyonu.",
    reply_func=lambda sender, message: print(f"{sender}: {message}")  # Mesajları terminale yazdır
)
