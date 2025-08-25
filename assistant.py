import g4f

class ElenaAssistant:
    def __init__(self):
        pass

    def get_response(self, user_input):
        # Определяем контекст
        prompt = (
            f"Ты — ассистентка по имени Елена. "
            "Я помогаю пользователям управлять юзерботами на платформе Telegram. "
            "Я должна распознавать команды в произвольном формате и отвечать на любые вопросы или выполнять действия с юзерботами. "
            f"Пожалуйста, ответь на запрос на основе: {user_input}"
        )
        
        # Используем g4f для получения ответа от модели
        response = g4f.ChatCompletion.create(
            model="gemini-2.0-flash",  # Используем модель gemini-2.0-flash
            messages=[{"role": "user", "content": prompt}]
        )

        return response.get("content", "Извините, я не смогла сформулировать ответ.")