from fastapi import FastAPI, Request, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from news_fetcher import get_country_news
from news_sources import countries_with_news

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/")
async def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "countries_with_news": countries_with_news})

@app.get("/api/news/{country_code}")
async def get_news(country_code: str):
    news = await get_country_news(country_code)
    if not news:
        raise HTTPException(status_code=404, detail="No news found for this country")
    return news

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)