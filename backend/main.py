from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field 

from database import get_connection, init_db

app = FastAPI()


# Allow the NUXT app (port 3000) to call this API (port 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],

)

init_db() 


# The shape of the request body: {"amount": 100}
class AmountIn(BaseModel):
    amount: float = Field(gt=0) # gt=0 means "must be greater than 0"


def get_balance(conn):
    # Balance = all deposits mines all withdrawals
    row = conn.execute("""
    SELECT COALESCE(SUM(CASE WHEN type = 'Deposit' THEN amount ELSE -amount END
    ), 0) AS balance 
    FROM transactions
    """).fetchone()
    return row["balance"]



@app.get("/balance")
def balance(): 
    with get_connection() as conn:
        return {"balance": get_balance(conn)}


@app.post("/deposit") 
def deposit(data: AmountIn):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO transactions (type, amount) VALUES (?, ?)",
            ("Deposit", data.amount), 
        )
        return {"balance": get_balance(conn)}


@app.post("/withdraw")
def withdraw(data: AmountIn):
    with get_connection() as conn:
        if data.amount > get_balance(conn): 
            raise HTTPException(status_code=400, detail="You do not have enough funds.")
        conn.execute(
            "INSERT INTO transactions (type, amount) VALUES (?, ?)",
            ("Withdraw", data.amount),
        )
        return {"balance": get_balance(conn)}


@app.get("/history")
def history(): 
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, type, amount, created_at FROM transactions ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]    





@app.get("/count")
def count():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT COUNT(*) AS count FROM transactions"
        ).fetchall()
        return [dict(row) for row in rows]
