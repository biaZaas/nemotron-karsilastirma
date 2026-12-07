import os, time
from getpass import getpass
from openai import OpenAI

api_key = os.environ.get("NVIDIA_API_KEY") or getpass("NVIDIA API key (ekranda gorunmez): ")
client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=api_key)

MODELLER = [
    "nvidia/nemotron-3.5-lightning-30b-a3b",
    "nvidia/nemotron-3.5-super-vl-120b-a12b",
]

soru = input("Sorun: ")

for model in MODELLER:
    print(f"\n===== {model} =====")
    bas = time.time()
    try:
        cevap = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": soru}],
            temperature=0.6,
            max_tokens=2048,
            extra_body={"chat_template_kwargs": {"enable_thinking": False}},
        )
        sure = time.time() - bas
        print(cevap.choices[0].message.content)
        print(f"\n[Sure: {sure:.1f} sn | Cikti token: {cevap.usage.completion_tokens}]")
    except Exception as e:
        print(f"HATA: {e}")
