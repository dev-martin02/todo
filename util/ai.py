from openai import OpenAI

local_client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio"
)

class AI:
    def __init__(self, model: str = "deepseek/deepseek-r1-0528-qwen3-8b", system_prompt: str = "You are a helpful assistant"):
        self.client = local_client
        self.model = model
        self.system_prompt = system_prompt

    def generate_response(self, prompt: str, schema: dict = None):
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
        return response.choices[0].message.content