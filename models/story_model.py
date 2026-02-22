from transformers import pipeline

def load_story_model():
    generator = pipeline(
        "text2text-generation",
        model="google/flan-t5-base"
    )
    return generator