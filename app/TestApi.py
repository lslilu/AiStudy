from openai import OpenAI

from app.config import deepseek_config  # 从 .env 读取配置，避免硬编码密钥

cfg = deepseek_config()
client = OpenAI(api_key=cfg["api_key"], base_url=cfg["base_url"])

prompt = """你是 FDE 学习助手。
任务：用一句话解释什么是 FDE（Forward Deployed Engineer）。
输出格式：只返回一个 JSON 对象，包含字段 role_definition（字符串）。
约束：不超过 50 字，不要额外解释。"""

resp = client.chat.completions.create(
    model=cfg["model"],
    messages=[{"role": "user", "content": prompt}],
    response_format={"type": "json_object"},
    temperature=0
)
print(resp.choices[0].message.content)
