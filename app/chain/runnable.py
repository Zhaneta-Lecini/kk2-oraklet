from typing import TypeVar, Generic, Any

I = TypeVar('I')
O = TypeVar('O')

class Runnable(Generic[I, O]):
    """Basklassen för alla steg i vår kedja."""
    def invoke(self, input_data: I) -> O:
        raise NotImplementedError("Varje steg måste ha en egen invoke-metod")

    def __or__(self, other: 'Runnable[O, Any]') -> 'Runnable[I, Any]':
        """Det här är magin som låter oss skriva: steg1 | steg2"""
        return RunnableSequence(self, other)

class RunnableSequence(Runnable[Any, Any]):
    """Håller koll på två steg som är ihopkopplade."""
    def __init__(self, first: Runnable, second: Runnable):
        self.first = first
        self.second = second

    def invoke(self, input_data: Any) -> Any:
        # Skickar först datan genom steg 1, och sen resultatet in i steg 2
        return self.second.invoke(self.first.invoke(input_data))