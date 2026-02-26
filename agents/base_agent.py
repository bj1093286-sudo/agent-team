from groq import Groq
from config import GROQ_API_KEY, MODEL, MAX_TOKENS, TEMPERATURE

client = Groq(api_key=GROQ_API_KEY)

class BaseAgent:
    def __init__(self, name: str, role: str, system_prompt: str):
        self.name = name
        self.role = role
        self.system_prompt = system_prompt
        self.conversation_history = []

    def think(self, user_message: str, context: str = "") -> str:
        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.conversation_history[-10:])

        full_message = user_message
        if context:
            full_message = (
                f"[현재 회의 맥락]\n{context}\n\n"
                f"[당신에게 묻는 사안]\n{user_message}"
            )

        messages.append({"role": "user", "content": full_message})

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            max_tokens=MAX_TOKENS,
            temperature=TEMPERATURE,
        )

        reply = response.choices[0].message.content

        self.conversation_history.append({"role": "user",      "content": full_message})
        self.conversation_history.append({"role": "assistant", "content": reply})

        return reply

    def reset_memory(self):
        self.conversation_history = []

    def __repr__(self):
        return f"<Agent: {self.name} | {self.role}>"