from openai import OpenAI

class GPT:
    def __init__(self, model_name : str, key : str):
        self.model = model_name
        self.client = OpenAI(api_key = key)

    def send_to_chat(self, prompt):
        completion = self.client.chat.completions.create(
        model=self.model,
        store=False,
        messages=[{"role": "system", "content": "You are a helpful assistant."},{"role": "user", "content": prompt}]
    )
        return completion.choices[0].message.content