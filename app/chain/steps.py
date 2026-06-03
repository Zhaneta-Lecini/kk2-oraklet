from transformers import pipeline
from app.chain.runnable import Runnable
from app.schemas import (
    PromptBuilderInput, PromptBuilderOutput,
    LLMRunnerOutput, ResponseParserOutput
)


# STEG 1: PromptBuilder

class PromptBuilder(Runnable[PromptBuilderInput, PromptBuilderOutput]):
    def invoke(self, input_data: PromptBuilderInput) -> PromptBuilderOutput:
        #  Genomtänkt promptdesign som sätter AI:ns roll.
        # Formatet <|system|>, <|user|> och <|assistant|> är exakt hur SmolLM2 vill ha det.
        prompt = f"""<|im_start|>system
You are a helpful data assistant. Look at the dataset below and answer the user's question accurately. Keep the answer very short and concise.
<|im_end|>
<|im_start|>user
Dataset:
{input_data.stats}

Question: {input_data.question}
<|im_end|>
<|im_start|>assistant
"""
        return PromptBuilderOutput(prompt=prompt)


# STEG 2: LLMRunner

class LLMRunner(Runnable[PromptBuilderOutput, LLMRunnerOutput]):
    def __init__(self):
        # Laddar modellen när servern startar. 
        # (Tar några sekunder och laddar ner ~300MB första gången).
        print("Laddar SmolLM2-hjärnan... (Vänta ett ögonblick)")
        self.pipe = pipeline("text-generation", model="HuggingFaceTB/SmolLM2-135M-Instruct")

    def invoke(self, input_data: PromptBuilderOutput) -> LLMRunnerOutput:
        # Skickar in prompten och ber om max 100 nya ord tillbaka
        result = self.pipe(
            input_data.prompt, 
            max_new_tokens=50, # Vi vill inte ha en roman tillbaka, bara det korta svaret
            return_full_text=False, # Vi vill bara ha det NYA svaret, inte hela prompten tillbaka
            do_sample=True,         # Låter modellen vara lite flexibel
            temperature=0.3, # Låg temperatur gör modellen mer logisk och mindre flummig
            repetition_penalty=1.2  # STRAFFAR modellen om den börjar upprepa sig!
        )
        
        raw_text = result[0]['generated_text']
        return LLMRunnerOutput(raw_response=raw_text)


# STEG 3: ResponseParser

class ResponseParser(Runnable[LLMRunnerOutput, ResponseParserOutput]):
    def invoke(self, input_data: LLMRunnerOutput) -> ResponseParserOutput:
        # Modeller kan lägga till onödiga blanksteg eller skräptecken.
        # Vi städar upp texten med .strip() innan den skickas till användaren.
        cleaned_answer = input_data.raw_response.strip()
        
        return ResponseParserOutput(extracted_answer=cleaned_answer)