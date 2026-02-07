import pickle
import torch
from transformers import GPT2LMHeadModel, GPT2Tokenizer

class SocratesModel:
    def __init__(self):
        self.model = None
        self.tokenizer = None
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        print(f"Using device: {self.device}")

    def load_model(self):
        try:
            with open('models/socrates_model.pkl', 'rb') as f:
                self.model = pickle.load(f)
            with open('models/socrates_tokenizer.pkl', 'rb') as f:
                self.tokenizer = pickle.load(f)
            self.model.to(self.device)
            print("Model loaded from pickle.")
        except FileNotFoundError:
            print("Model not found, loading pre-trained GPT-2.")
            self.tokenizer = GPT2Tokenizer.from_pretrained('gpt2')
            self.model = GPT2LMHeadModel.from_pretrained('gpt2')
            self.model.to(self.device)
            self.save_model()

    def save_model(self):
        with open('models/socrates_model.pkl', 'wb') as f:
            pickle.dump(self.model, f)
        with open('models/socrates_tokenizer.pkl', 'wb') as f:
            pickle.dump(self.tokenizer, f)
        print("Model saved.")

    def generate_response(self, prompt, max_length=100):
        inputs = self.tokenizer.encode(prompt, return_tensors='pt').to(self.device)
        outputs = self.model.generate(inputs, max_length=max_length, num_return_sequences=1, no_repeat_ngram_size=2, temperature=0.7)
        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return response

# For fine-tuning (optional, requires data)
    def fine_tune(self, data_path):
        # Placeholder for fine-tuning on philosophy data
        # Would require dataset preparation
        pass