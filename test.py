from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_PATH = r"C:\AI\Models\TinyLlama-1.1B-Chat-v1.0"

print("Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)

print("Loading model...")
model = AutoModelForCausalLM.from_pretrained(
MODEL_PATH,
low_cpu_mem_usage=True
)

prompt = """
Create requirement.md for a portfolio website.
"""

inputs = tokenizer(prompt, return_tensors="pt")

outputs = model.generate(
**inputs,
max_new_tokens=200,
temperature=0.7
)

response = tokenizer.decode(
outputs[0],
skip_special_tokens=True
)

print("\n===== RESPONSE =====\n")
print(response)
