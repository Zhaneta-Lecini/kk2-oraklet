import pandas as pd
import io
from typing import Optional, Dict, Any
from app.schemas import DataStats

class DataManager:
    """
    En klass för att hantera Pandas-operationer.
    Håller datasetet i minnet (RAM) och kan svara på frågor om det.
    """
    def __init__(self):
        # Vi börjar med ett tomt dataset
        self.df: Optional[pd.DataFrame] = None
    
    def load_csv(self, file_content: bytes) -> DataStats:
        """
        Tar emot råa bytes från en uppladdad fil, läser in den med Pandas 
        och sparar den i minnet. Returnerar därefter en snygg sammanfattning.
        """
        try:
            # io.BytesIO gör att Pandas kan läsa direkt från minnet istället för från en fil på hårddisken
            self.df = pd.read_csv(io.BytesIO(file_content))
            
            # Skapa sammanfattningen (DataStats-schema)
            stats = DataStats(
                rows=len(self.df),
                columns=self.df.columns.tolist(),
                dtypes={col: str(dtype) for col, dtype in self.df.dtypes.items()}
            )
            return stats
        except Exception as e:
            # Om filen var trasig eller inte en riktig CSV, nollställ och kasta felet vidare
            self.df = None
            raise ValueError(f"Kunde inte läsa CSV-filen: {str(e)}")

    def get_statistics_string(self) -> str:
        """
        Returnerar resultatet av df.describe() som en ren textsträng.
        Denna sträng är den som PromptBuilder kommer använda för att ge AI:n kontext.
        """
        if self.df is None:
            raise ValueError("Inget dataset har laddats upp ännu.")
        
        # describe() ger oss en tabell med mean, min, max etc för alla sifferkolumner
        # Vi skickar hela tabellen till AI:n så den kan läsa artisternas namn!
        description = self.df.to_string()
        return description

# Skapa en enda instans av hanteraren som hela appen kan dela på (en sk. Singleton)
data_manager = DataManager()