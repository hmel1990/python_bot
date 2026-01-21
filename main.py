import os
from dotenv import load_dotenv

load_dotenv()


from openai import AzureOpenAI

# 1. Настройка параметров подключения
# Рекомендуется использовать переменные окружения для безопасности
ENDPOINT = "https://your-resource-name.openai.azure.com/"
API_KEY = "your-api-key-here"
API_VERSION = "2024-02-01"
DEPLOYMENT_NAME = "gpt-4" # Или ваше имя деплоя для gpt-35-turbo

# Инициализация клиента
client = AzureOpenAI(
    azure_endpoint=ENDPOINT,
    api_key=API_KEY,
    api_version=API_VERSION
)

def process_text(user_input):
    prompt = f"""
    Проанализируй следующий текст и выполни две задачи:
    1. Напиши краткий пересказ текста.
    2. Сформулируй 3 вопроса по содержанию текста.
    
    Текст для анализа:
    {user_input}
    
    Формат ответа:
    ПЕРЕСКАЗ:
    [Ваш пересказ]
    
    ВОПРОСЫ:
    1. [Вопрос 1]
    2. [Вопрос 2]
    3. [Вопрос 3]
    """

    try:
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=[
                {"role": "system", "content": "Ты полезный помощник, который анализирует тексты."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Произошла ошибка при обращении к Azure OpenAI: {e}"

def main():
    print("--- Анализатор текста Azure OpenAI ---")
    text = input("Введите текст для анализа:\n")
    
    if not text.strip():
        print("Текст не может быть пустым.")
        return

    print("\nОбработка...\n")
    result = process_text(text)
    
    print("--- РЕЗУЛЬТАТ ---")
    print(result)

if __name__ == "__main__":
    main()