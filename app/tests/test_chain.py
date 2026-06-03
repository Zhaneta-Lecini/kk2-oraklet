from app.chain.steps import PromptBuilder, ResponseParser
from app.schemas import PromptBuilderInput, LLMRunnerOutput

def test_prompt_builder():
    """Testar att PromptBuilder bakar in frågan och statistiken i texten korrekt."""
    builder = PromptBuilder()
    input_data = PromptBuilderInput(
        question="Vilken låt är äldst?", 
        stats="title: Bohemian Rhapsody, year: 1975"
    )
    
    output = builder.invoke(input_data)
    
    # Kontrollera att både statistiken och frågan hamnade i den färdiga prompten
    assert "Vilken låt är äldst?" in output.prompt
    assert "Bohemian Rhapsody" in output.prompt
    assert "<|im_start|>system" in output.prompt # Kontrollerar att formatet är rätt

def test_response_parser():
    """Testar att ResponseParser städar bort onödiga mellanslag och skräp."""
    parser = ResponseParser()
    # Vi skapar ett medvetet fult svar med massa mellanslag och radbrytningar
    input_data = LLMRunnerOutput(raw_response="   \n  Svaret är The Weeknd.  \n ")
    
    output = parser.invoke(input_data)
    
    # Kontrollera att den städade utdatan är snygg och exakt
    assert output.extracted_answer == "Svaret är The Weeknd."