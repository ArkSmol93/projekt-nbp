from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import requests
from datetime import datetime
import models
from database import engine, get_db

# Tworzenie tabel w bazie przy starcie
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="NBP Currency API")

# Pozwalamy Angularowi (port 4200) na komunikację z API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/currencies")
def get_distinct_currencies(db: Session = Depends(get_db)):
    """Zwraca listę unikalnych kodów walut z bazy danych"""
    rates = db.query(models.CurrencyRate.code).distinct().all()
    return [r[0] for r in rates]

@app.get("/currencies/{date_str}")
def get_rates_by_date(date_str: str, db: Session = Depends(get_db)):
    """Zwraca kursy walut z wybranego dnia"""
    try:
        target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise HTTPException(status_code=400, detail="Format daty to YYYY-MM-DD")
    
    rates = db.query(models.CurrencyRate).filter(models.CurrencyRate.date == target_date).all()
    return rates

@app.post("/currencies/fetch")
def fetch_from_nbp(date_str: str = Query(..., description="Format: YYYY-MM-DD"), db: Session = Depends(get_db)):
    """Pobiera dane z API NBP dla danej daty i zapisuje do bazy"""
    # Sprawdzamy czy już mamy te dane
    try:
        target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise HTTPException(status_code=400, detail="Format daty to YYYY-MM-DD")

    existing = db.query(models.CurrencyRate).filter(models.CurrencyRate.date == target_date).first()
    if existing:
        return {"message": "Dane dla tej daty są już w bazie."}

    # Zapytanie do NBP (Tabela A)
    url = f"https://api.nbp.pl/api/exchangerates/tables/A/{date_str}/?format=json"
    response = requests.get(url)

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="Brak danych w NBP dla tej daty (np. weekend/święto).")

    data = response.json()[0]
    rates_list = data["rates"]

    # Zapis do bazy danych
    for r in rates_list:
        db_rate = models.CurrencyRate(
            currency_name=r["currency"],
            code=r["code"],
            rate=r["mid"],
            date=target_date
        )
        db.add(db_rate)
    
    db.commit()
    return {"message": f"Pomyślnie pobrano i zapisano {len(rates_list)} kursów."}