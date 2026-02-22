from transformers import BlipProcessor, BlipForQuestionAnswering

def load_vqa_model():
    processor = BlipProcessor.from_pretrained(
        "Salesforce/blip-vqa-base"
    )
    model = BlipForQuestionAnswering.from_pretrained(
        "Salesforce/blip-vqa-base"
    )
    return processor, model