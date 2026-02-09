from fastapi import Query

def standard_params(limit: int | None = Query(default= 10)):
    return {"limit": limit}