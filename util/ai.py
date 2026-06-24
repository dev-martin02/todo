import time
from openai import OpenAI

local_client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio"
)

class AI:
    def __init__(self, model: str = "llama-3.2-3b-instruct", system_prompt: str = "You are a helpful assistant"):
        self.client = local_client
        self.model = model
        self.system_prompt = system_prompt

    def generate_response(self, prompt: str, schema: dict = None):
        start = time.perf_counter()
        if schema:
            response = self.client.chat.completions.parse(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": prompt}
                ],
                response_format=schema
            )
        else:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": prompt}
                ]
        )
        elapsed = time.perf_counter() - start
        print(response.usage)
        tokens_per_sec = response.usage.completion_tokens / elapsed
        print(f"Response time: {elapsed:.2f}s | {tokens_per_sec:.2f} tokens/s")
        return response.choices[0].message.content