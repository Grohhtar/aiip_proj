import ollama

MODEL_NAME = "llama3.2"  

def call_llm(prompt: str) -> str:
    response = ollama.generate(
        model=MODEL_NAME,
        prompt=prompt,
        options={
            "temperature": 0.1,
            "num_predict": 256,
        }
    )

    return response["response"]
