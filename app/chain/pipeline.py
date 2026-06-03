from app.chain.steps import PromptBuilder, LLMRunner, ResponseParser

# 1. Skapa instanser av dina tre steg
prompt_builder = PromptBuilder()
llm_runner = LLMRunner()
response_parser = ResponseParser()

# 2. Koppla ihop dem till en enda kedja med |-operatorn!
# Det här är din typade LLM-kedja som FastAPI anropar.
oraklet = prompt_builder | llm_runner | response_parser