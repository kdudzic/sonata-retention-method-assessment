from pathlib import Path
from openai import OpenAI

ROOT = Path(__file__).resolve().parent
url = (ROOT / "endpoint.txt").read_text().strip()
key = (Path.home() / ".config/sonata/vllm_key")
client = OpenAI(base_url=url, api_key=key.read_text().strip())

print("endpoint:", url)
print("models:", [m.id for m in client.models.list().data])

SYS = ('Reply with JSON only: '
       '{"decision": "KEEP_FOR_REVIEW" or "DISCARD"}')
USER = "Post: jutro idę z kolegami na mecz, będzie ogień."
msgs = [{"role": "system", "content": SYS},
        {"role": "user", "content": USER}]


def call(think):
    extra = {}
    if think is not None:
        extra["chat_template_kwargs"] = {"enable_thinking": think}
    r = client.chat.completions.create(
        model="qwen/qwen3.8-27b", messages=msgs,
        temperature=0, max_tokens=60, seed=0,
        logprobs=True, top_logprobs=8, extra_body=extra)
    return r.choices[0]


def show(tag, ch):
    text = ch.message.content or ""
    print(f"\n== {tag}")
    print("text:", repr(text[:200]))
    print("starts with JSON:", text.lstrip().startswith("{"))
    for t in ch.logprobs.content:
        if t.token.strip().strip('"')[:1] in ("K", "D"):
            alts = [(a.token, round(a.logprob, 4))
                    for a in t.top_logprobs]
            print("decision token:", repr(t.token), alts)
            return alts


a = show("no-think run 1", call(False))
b = show("no-think run 2", call(False))
print("\nidentical logprobs:", a == b)
show("default (no kwargs)", call(None))
