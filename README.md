# 🔮 KK2 Oraklet

Ett lokalt AI-orakel byggt som ett REST-API för att analysera datamängder. Applikationen kombinerar traditionell dataanalys med generativ AI för att besvara frågor om uppladdad data.

## 🚀 Om projektet

Detta projekt är Kunskapskontroll 2 (KK2) i utbildningen Mjukvaru- och AI-utveckling vid Handelsakademin. Målet med projektet är att bygga en stabil backend-applikation som kan:
1. Ta emot och validera CSV-filer via filuppladdning.
2. Använda `Pandas` för att extrahera statistik från datan.
3. Skicka in statistiken tillsammans med en användarfråga till en lokal LLM (Large Language Model).
4. Returnera ett strukturerat svar till användaren.

## 🛠️ Teknologier

* **FastAPI:** För att bygga och dokumentera API:et (Swagger UI).
* **Pandas:** För att läsa, städa och hantera uppladdad CSV-data.
* **HuggingFace (Transformers):** För att köra AI-modellen `SmolLM2-135M-Instruct` lokalt.
* **Pydantic:** För strikt datavalidering av in- och utdata.
* **Pytest:** För enhetstester och end-to-end-tester.

## 📦 Hur man kör projektet lokalt

1. **Klona repot:**
   ```bash
   git clone [https://github.com/Zhaneta-Lecini/kk2-oraklet.git](https://github.com/Zhaneta-Lecini/kk2-oraklet.git)
   cd kk2-oraklet
   ```

2. **Skapa och aktivera en virtuell miljö (Windows):**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Installera beroenden:**
   ```bash
   pip install -e .
   ```

4. **Starta servern:**
   ```bash
   uvicorn app.main:app --reload
   ```

5. **Testa i webbläsaren:**
   Gå till `http://127.0.0.1:8000/docs` i din webbläsare för att använda gränssnittet.

## 🚦 Testerna
Projektet har 100% godkända tester (6/6). För att köra testerna i terminalen:
   ```bash
   pytest app/tests/ -v
   ```
   