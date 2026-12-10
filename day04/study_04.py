import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Hello"},
    ],
    stream=False,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)

print(response.choices[0].message.content)
# 提示词工程
# prompt engineering
# 给大模型设定角色与能力
# 明确核心请求与任务
# 按步骤拆解复杂任务
# 可以指定风格和语气（可选）
# 明确输出格式
# 提供输入的示例