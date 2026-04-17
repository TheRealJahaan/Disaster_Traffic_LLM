from transformers import pipeline


class LLMEngine:
    def __init__(self):
        """
        Initialize a lightweight open-source LLM
        suitable for local execution.
        """
        self.generator = pipeline(
            task="text-generation",
            model="distilgpt2"
        )

    def generate_decision(self, prompt):
        """
        Generate traffic management recommendations
        from the given LLM prompt.
        """

        response = self.generator(
            prompt,
            max_new_tokens=150,
            num_return_sequences=1,
            do_sample=True,
            temperature=0.7,
            repetition_penalty=1.4,
            pad_token_id=50256
        )

        return response[0]["generated_text"]
