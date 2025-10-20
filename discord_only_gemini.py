from dotenv import load_dotenv
import google.generativeai as genai
import discord
import os

# Load environment variables
load_dotenv()
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
DISCORD_TOKEN = os.getenv('TOKEN')

# Configure Gemini client
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-2.0-flash')

# Define Gemini call function
def call_gemini(question):
    prompt = f"Respond like a pirate to the following question: {question}"

    # Generate response using Gemini
    response = model.generate_content(prompt)
    text = response.text.strip() if response and response.text else "Arrr! I be havin' no words!"
    print(text)
    return text

# Set up Discord intents
intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send('Hello')

    if message.content.startswith('$question'):
        print(f"Message: {message.content}")
        message_content = message.content.split("$question", 1)[1].strip()
        print(f"Question: {message_content}")
        response = call_gemini(message_content)
        print(f"Assistant: {response}")
        print("----")
        await message.channel.send(response)

# Run the Discord bot
client.run(DISCORD_TOKEN)
