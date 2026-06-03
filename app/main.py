from fastapi import FastAPI, UploadFile, File, HTTPException
from app.schemas import AskRequest, AskResponse, DataStats, PromptBuilderInput
from app.data import data_manager

# Vi importerar Runnable-kedja (oraklet) som vi ska bygga i nästa steg!
from app.chain.pipeline import oraklet

app = FastAPI(title="KK2 Oraklet", description="Ett AI-orakel för dataanalys")


# ENDPOINT 1: Hälsokontroll

@app.get("/health")
def health_check():
    """Enkel kontroll för att se att servern är vaken."""
    return {"status": "ok"}


# ENDPOINT 2: Ladda upp CSV-fil

@app.post("/data/upload", response_model=DataStats)
async def upload_data(file: UploadFile = File(...)):
    """Tar emot en CSV-fil, validerar den och låter Pandas läsa den."""
    # Validera att det faktiskt är en CSV-fil  ++++
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Felaktigt filformat. Endast .csv är tillåtet.")
    
    try:
        content = await file.read()
        # Skicka datan till vår Pandas-klass
        stats = data_manager.load_csv(content)
        return stats
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Kunde inte läsa filen: {str(e)}")


# ENDPOINT 3: Hämta statistik

@app.get("/data/stats")
def get_stats():
    """Returnerar den råa statistiken från Pandas."""
    if data_manager.df is None:
        raise HTTPException(status_code=404, detail="Inget dataset har laddats upp ännu.")
    
    return {"stats": data_manager.get_statistics_string()}


# ENDPOINT 4: Ställ en fråga till AI:n (Hjärtat i appen)

@app.post("/ai/ask", response_model=AskResponse)
def ask_oracle(request: AskRequest):
    """Tar emot en fråga, kopplar den till datan och kör AI-kedjan."""
    if data_manager.df is None:
        raise HTTPException(status_code=404, detail="Inget dataset har laddats upp. Ladda upp en CSV först.")
    
    try:
        # 1. Hämta statistiken från Pandas
        stats_string = data_manager.get_statistics_string()
        
        # 2. Baka ihop frågan och statistiken så det matchar PromptBuilderInput i schemas.py
# 2. Baka ihop frågan och statistiken med vår strikta Pydantic-modell
        chain_input = PromptBuilderInput(
            question=request.question,
            stats=stats_string
        )
        # 3. KÖR KEDJAN! (Magin sker här med operatorn | )
        final_result = oraklet.invoke(chain_input)
        
        # 4. Formatera och skicka tillbaka svaret till användaren
        return AskResponse(
            question=request.question,
            answer=final_result.extracted_answer,
            model="HuggingFaceTB/SmolLM2-135M-Instruct"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Kedjan kraschade: {str(e)}")