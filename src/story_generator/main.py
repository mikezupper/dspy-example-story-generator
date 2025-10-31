# story_generator/main.py
import dspy

# Point DSPy at your remote Ollama server + model.
# Example model: llama3.2 (change if you prefer a different one that’s pulled on the server)
# NOTE: No API key required for local Ollama.
lm = dspy.LM(
    "ollama_chat/llama3.1:8b",
    api_base="http://10.0.0.133:11434",
    api_key="",
    temperature=0.8,
    max_tokens=400,
)
dspy.configure(lm=lm)

# Define a minimal signature: no inputs, just an output "story".
class HalloweenStory(dspy.Signature):
    """Write a unique, PG-13 Halloween story as ONE paragraph (150–220 words).
    It should be eerie but fun, set on Halloween night, and avoid dialogue formatting and lists."""
    story = dspy.OutputField(desc="The one-paragraph Halloween story.")

# Use a single-step predictor for simplicity.
generate = dspy.Predict(HalloweenStory)

def main():
    result = generate()
    print(result.story.strip())

if __name__ == "__main__":
    main()
