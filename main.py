from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import random
from pydantic import BaseModel, ConfigDict

app = FastAPI()

# Hardcoded list of quotes
quotes = [
    {"id": 1, "text": "The only way to do great work is to love what you do.", "author": "Steve Jobs", "category": "success"},
    {"id": 2, "text": "Success is not the key to happiness. Happiness is the key to success.", "author": "Albert Schweitzer", "category": "motivation"},
    {"id": 3, "text": "Wisdom begins in wonder.", "author": "Socrates", "category": "wisdom"},
    {"id": 4, "text": "Life is 10% what happens to us and 90% how we react to it.", "author": "Charles R. Swindoll", "category": "humor"},
    {"id": 5, "text": "The only impossible journey is the one you never begin.", "author": "Tony Robbins", "category": "success"},
    {"id": 6, "text": "The future belongs to those who believe in the beauty of their dreams.", "author": "Eleanor Roosevelt", "category": "wisdom"},
    {"id": 7, "text": "Believe you can and you're halfway there.", "author": "Theodore Roosevelt", "category": "motivation"},
    {"id": 8, "text": "To succeed in life, you need three things: a wishbone, a backbone, and a funny bone.", "author": "Reba McEntire", "category": "humor"},
    {"id": 9, "text": "In the middle of every difficulty lies opportunity.", "author": "Albert Einstein", "category": "success"},
    {"id": 10, "text": "An unexamined life is not worth living.", "author": "Socrates", "category": "wisdom"},
    {"id": 11, "text": "You miss 100% of the shots you don’t take.", "author": "Wayne Gretzky", "category": "motivation"},
    {"id": 12, "text": "I'm not arguing, I'm just explaining why I'm right.", "author": "Unknown", "category": "humor"},
    {"id": 13, "text": "The best time to plant a tree was 20 years ago. The second best time is now.", "author": "Chinese Proverb", "category": "success"},
    {"id": 14, "text": "Life itself is the most wonderful fairy tale.", "author": "Hans Christian Andersen", "category": "wisdom"},
    {"id": 15, "text": "Turn your wounds into wisdom.", "author": "Oprah Winfrey", "category": "motivation"},
    {"id": 16, "text": "If you tell the truth, you don't have to remember anything.", "author": "Mark Twain", "category": "humor"},
    {"id": 17, "text": "Success usually comes to those who are too busy to be looking for it.", "author": "Henry David Thoreau", "category": "success"},
    {"id": 18, "text": "Your time is limited, so don’t waste it living someone else’s life.", "author": "Steve Jobs", "category": "wisdom"},
    {"id": 19, "text": "Do or do not. There is no try.", "author": "Yoda", "category": "motivation"},
    {"id": 20, "text": "The road to success and the road to failure are almost exactly the same.", "author": "Colin R. Davis", "category": "humor"},
]

# Define Pydantic model for Quote
class Quote(BaseModel):
    id: int
    text: str
    author: str
    category: str

@app.get("/api/quote", response_model=Quote)
def get_random_quote():
    return random.choice(quotes)

@app.get("/api/quote", response_model=Quote)
def get_random_quote_by_category(category: str):
    filtered_quotes = [quote for quote in quotes if quote['category'] == category]
    if filtered_quotes:
        return random.choice(filtered_quotes)
    return {"message": "No quotes found for the selected category."}

@app.get("/api/quotes", response_model=list[Quote])
def get_all_quotes():
    return quotes

@app.get("/api/categories")
def get_categories():
    categories = set(quote['category'] for quote in quotes)
    return list(categories)

app.mount("/", StaticFiles(directory="static", html=True))