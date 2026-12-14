import logging
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
from django.conf import settings
import torch

logger = logging.getLogger(__name__)
MODEL_NAME = "gpt2"
_tokenizer = None
_model = None

gererator = pipeline("text-generation", model ="gpt2")


# def generate_caption(prompt: str) -> str:
#     response = gererator(
#         f"Generate a funny meme caption about {prompt}:",
#         max_length = 30,
#         temperature = 0.9
#     )
#     return response[0]["generated_text"]


def load_model():
    """
    Load GPT-2 only one per process.
    """

    global _tokenizer, _model

    if _model is None or _tokenizer is None:
        logger.info("Loading GPT-2 model...")
        token = settings.HF_TOKEN

        _tokenizer = AutoTokenizer.from_pretrained(
            MODEL_NAME,
            token = token
        )

        _model = AutoModelForCausalLM.from_pretrained(
            MODEL_NAME,
            token = token
        )

        _model.eval()

        logger.info("GPT-2 model loaded successfully.")
    return _tokenizer, _model



def generate_caption(prompt, max_length = 60):
    """
    Generate a meme caption using GPT-2.
    """

    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    tokenizer, model = load_model()

    inputs = tokenizer(
        prompt,
        return_tensors = "pt"
    )
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens= max_length,
            do_sample = True,
            temperature = 0.8,
            top_k = 50,
            top_p = 0.95,
            pad_return_sequences = 1,
            pad_token_id = tokenizer.eos_token_id
        )

    caption = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return caption