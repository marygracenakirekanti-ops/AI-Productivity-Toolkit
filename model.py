"""Run an instruction-tuned model locally. Downloads weights on first use."""
MODEL_ID = "google/flan-t5-small"

class LocalModel:
    def __init__(self, model_id=MODEL_ID):
        import torch
        from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
        self.torch = torch
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.tokenizer = AutoTokenizer.from_pretrained(model_id)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_id).to(self.device)
        self.model.eval()

    def generate(self, prompt):
        inputs = self.tokenizer(prompt, return_tensors="pt")
        if inputs["input_ids"].shape[1] > 512:
            raise ValueError("Input is too long for this demo (512 tokens including the prompt). Shorten it.")
        inputs = inputs.to(self.device)
        with self.torch.inference_mode():
            ids = self.model.generate(**inputs, max_new_tokens=128, do_sample=False)
        return self.tokenizer.decode(ids[0], skip_special_tokens=True)
