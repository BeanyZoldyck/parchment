from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai
import random
from groq import Groq
import os
from dotenv import load_dotenv

app = FastAPI()
load_dotenv()

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)


def generate(topic: str) -> str:
    """
    Takes a topic and generates a post on it using the Gemini API.
    """
    # Using gemini-1.5-flash as it is fast and highly capable for text processing
    # model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = (
        f"Please generate a shortform post about {topic}"
        "Make the post educational in nature, giving new insight or knowledge to someone interested in the topic"
        "and do not use markdown blocks or em dashes, give only the post content:\n\n"
    )
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model="llama-3.1-8b-instant",
    )

    return chat_completion.choices[0].message.content or ""


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class TopicsRequest(BaseModel):
    topics: list[str]


saved_topics: list[str] = []

FIRST_NAMES = [
    "Ada",
    "Albert",
    "Katherine",
    "Nikola",
    "Rosalind",
    "Alan",
    "Grace",
    "Hedy",
]

LAST_NAMES = [
    "Lovelace",
    "Einstein",
    "Johnson",
    "Tesla",
    "Franklin",
    "Turing",
    "Hopper",
    "Lamarr",
]

USERNAMES = [
    "analytical_engine",
    "relativity_pro",
    "hidden_figure",
    "alternating_current",
    "double_helix",
    "enigma_cracker",
    "cobol_queen",
    "frequency_hopper",
]

POST_CONTENTS = [
    "Just shipped a new feature! The team worked late but it was worth it. 🚀 #coding #devlife",
    "Hot take: tabs are better than spaces. Fight me.",
    "Spent 3 hours debugging only to find a missing semicolon. Classic.",
    "New project idea: an app that orders coffee for you when you're tired. Who's with me?",
    "The documentation said it would work. It did not work.",
    "Debugging is like being a detective in a crime movie where you're also the murderer.",
    "Monday mood: coffee + code + hope for the best ☕💻",
    "Finally fixed that bug that's been haunting me for days. The solution was simple.",
    "Learning Rust has been a journey. My brain hurts but I'm growing.",
    "AI won't replace developers, but developers who use AI will replace those who don't.",
    "Code review tip: be kind. We're all learning.",
    "The best code is the code you don't have to write.",
    "Controversial opinion: comments in code are a sign of good communication, not bad code.",
    "Just discovered my side project has users. Time to pretend I planned this.",
    "Debugging production at 2am really builds character.",
]

IMAGES = [
    "https://picsum.photos/seed/1/600/400",
    "https://picsum.photos/seed/2/600/400",
    "https://picsum.photos/seed/3/600/400",
    "https://picsum.photos/seed/4/600/400",
    "https://picsum.photos/seed/5/600/400",
    None,
    None,
    None,
    None,
    None,
    None,
    None,
    None,
    None,
    None,
    None,
    None,
]


def generate_post():
    first_name = random.choice(FIRST_NAMES)
    last_name = random.choice(LAST_NAMES)
    username = random.choice(USERNAMES) + str(random.randint(100, 999))

    hours_ago = random.randint(0, 23)
    timestamp = f"{hours_ago}h"
    if hours_ago == 0:
        timestamp = f"{random.randint(1, 59)}m"
    image = random.choice(IMAGES)
    return {
        "author": {"name": f"{first_name} {last_name}", "username": username},
        "content": generate(random.choice(saved_topics))
        + ("\n here is a random image." if image else ""),
        "image": image,
        "timestamp": timestamp,
        "stats": {
            "replies": random.randint(0, 150),
            "retweets": random.randint(0, 500),
            "likes": random.randint(10, 2000),
        },
    }


@app.get("/gen")
def gen():
    return generate_post()


@app.post("/submit")
def submit(request: TopicsRequest):
    global saved_topics
    saved_topics = request.topics
    return {"status": "ok", "topics": saved_topics}
