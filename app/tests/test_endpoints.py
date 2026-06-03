import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.data import data_manager

# Skapar en låtsas-webbläsare för att testa vårt API
client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_data():
    """Körs automatiskt före varje test för att rensa minnet, så testerna inte stör varandra."""
    data_manager.df = None
    yield

def test_health_check():
    """Testar att servern är vaken."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_stats_without_data_gives_404():
    """Testar att vi får en 404-felkod om vi frågar efter statistik utan att ladda upp en fil först."""
    response = client.get("/data/stats")
    assert response.status_code == 404
    assert "Inget dataset" in response.json()["detail"]

def test_upload_csv():
    """Testar att vi kan ladda upp en CSV-fil och att Pandas läser den rätt."""
    csv_content = b"title,artist,genre,popularity,year\nTestlaten,Testartist,Pop,90,2024"
    
    response = client.post(
        "/data/upload",
        files={"file": ("test.csv", csv_content, "text/csv")}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["rows"] == 1
    assert "artist" in data["columns"]

def test_ask_ai_with_mocked_model(monkeypatch):
    """Testar hela flödet men 'mockar' (låtsas) AI-modellen så testet går snabbt."""
    
    # 1. Ladda upp lite låtsasdata först
    csv_content = b"title,artist\nTestlaten,Testartist"
    client.post("/data/upload", files={"file": ("test.csv", csv_content, "text/csv")})
    
    # 2. Skapa en fejkad version av Oraklet som alltid returnerar samma sak
    from app.schemas import ResponseParserOutput
    from app.chain.pipeline import oraklet
    
    def fake_invoke(*args, **kwargs):
        return ResponseParserOutput(extracted_answer="Mockat svar: Testartist")
        
    # Byt ut den riktiga invoke-metoden mot vår fejkade under just detta testet
    monkeypatch.setattr(oraklet, "invoke", fake_invoke)
    
    # 3. Ställ en fråga via API:et
    response = client.post("/ai/ask", json={"question": "Vem gjorde låten?"})
    
    assert response.status_code == 200
    assert response.json()["answer"] == "Mockat svar: Testartist"