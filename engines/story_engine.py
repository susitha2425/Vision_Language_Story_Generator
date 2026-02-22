from transformers import pipeline

# Load GPT2 text generation pipeline
generator = pipeline(
    "text-generation",
    model="gpt2"
)

def generate_story(caption):

    # Structured prompt for better storytelling
    prompt = f"""
Write a short, creative and meaningful story (5-6 sentences) about {caption}.
Include:
- A setting
- Emotion
- A small lesson or moral
Make it engaging and simple.
Story:
"""

    result = generator(
        prompt,
        max_length=150,
        num_return_sequences=1,
        temperature=0.9,
        repetition_penalty=1.2,
        do_sample=True
    )

    story = result[0]['generated_text']

    # Remove prompt from output
    story = story.replace(prompt, "")

    return story.strip()