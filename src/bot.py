
import discord
from discord.ext import commands
from dotenv import load_dotenv
from pathlib import Path
import os
import json
import re

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

BASE_DIR = Path(__file__).resolve().parent.parent
RESPONSES_FILE = BASE_DIR / "data" / "responses.json"

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


def normalize_text(text):
    text = text.casefold().strip()
    text = re.sub(r"[^\w\s]", "", text)
    return " ".join(text.split())


def load_responses():
    try:
        with open(RESPONSES_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

    except FileNotFoundError:
        print(f"[ERROR] File not found: {RESPONSES_FILE}")
        return []

    except json.JSONDecodeError as error:
        print(
            f"[ERROR] Invalid JSON at line {error.lineno}, "
            f"column {error.colno}"
        )
        return []

    except OSError as error:
        print(f"[ERROR] Could not read JSON file: {error}")
        return []

    if not isinstance(data, dict):
        print("[ERROR] JSON must contain an object.")
        return []

    responses = data.get("responses")

    if not isinstance(responses, list):
        print("[ERROR] 'responses' must be a list.")
        return []

    valid_responses = []

    for index, item in enumerate(responses, start=1):

        if not isinstance(item, dict):
            print(f"[WARNING] Invalid response at entry {index}.")
            continue

        question = item.get("question")
        answer = item.get("answer")

        if not isinstance(question, str) or not question.strip():
            print(f"[WARNING] Invalid question at entry {index}.")
            continue

        if not isinstance(answer, str) or not answer.strip():
            print(f"[WARNING] Invalid answer at entry {index}.")
            continue

        valid_responses.append({
            "question": question.strip(),
            "answer": answer.strip()
        })

    return valid_responses


@bot.event
async def on_ready():
    print(f"Botix-S is online as {bot.user}")
    print("[INFO] Bot is ready to receive messages.")


@bot.event
async def on_message(message):

    if message.author.bot:
        return

    print("Message received:", message.content)

    user_message = normalize_text(message.content)

    # Load the latest JSON data
    responses = load_responses()

    for item in responses:

        question = normalize_text(item["question"])

        if user_message and user_message == question:
            await message.channel.send(item["answer"])
            break

    await bot.process_commands(message)


if not TOKEN:
    raise SystemExit("[ERROR] DISCORD_TOKEN is missing from .env")

bot.run(TOKEN)
