from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random, re, math

app = FastAPI(title="Bob NPC API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class NPCRequest(BaseModel):
    message: str
    player: str = "Player"
    npc_name: str = "Bob"

def solve_math(text):
    t = text.lower().replace("what is","").replace("what's","").replace("solve","").replace("calculate","").replace("how much is","").strip()
    t = t.replace("x","*").replace("÷","/").replace("×","*")
    # percent: 20% of 50
    m = re.search(r"(\d+\.?\d*)\s*%\s*of\s*(\d+\.?\d*)", t)
    if m:
        return f"{m.group(1)}% of {m.group(2)} = {float(m.group(1))/100*float(m.group(2))}"
    # sqrt
    m = re.search(r"square root of (\d+\.?\d*)", t)
    if m:
        return f"Square root of {m.group(1)} = {math.sqrt(float(m.group(1)))}"
    # normal math: only numbers and operators
    cleaned = re.sub(r"[^0-9\.\+\-\*/\(\)\^ ]", "", t)
    if re.search(r"\d", cleaned) and re.search(r"[\+\-\*/\^]", cleaned):
        try:
            cleaned_eval = cleaned.replace("^","**")
            result = eval(cleaned_eval, {"__builtins__": {}})
            return f"{cleaned.strip()} = {result}. Did that in my head, no calculator!"
        except:
            pass
    return None

def brain(message, player, npc_name):
    msg = message.lower().strip()
    if not msg:
        return "Say something! I'm listening, I answer everything."

    # MATH FIRST
    if any(w in msg for w in ["+", "-", "*", "/", "x ", "what is", "what's", "solve", "calculate", "square root", "% of", "how much is"]):
        solved = solve_math(msg)
        if solved:
            return solved

    if "birthday" in msg or "happy birthday" in msg:
        return f"HAPPY BIRTHDAY {player}!!! 🎂🎉 How old are you turning? We gotta celebrate! Cake for everyone! What do you want for your birthday?"
    if any(w in msg for w in ["hi","hello","hey","yo","sup","wassup"]):
        return random.choice([f"Yo {player}!! What's good? Ask me anything, I know EVERYTHING.", f"Heyyy {player}, you came to chill with me? Let's talk about anything."])
    if "joke" in msg or "funny" in msg:
        return random.choice([
            "Why did the Noob cross the road? To get to the other obby! What do you want next - another joke or a roast?",
            "What do you call a fake noodle? An impasta! I got 100 more jokes, just say 'another joke'."
        ])
    if "roast" in msg:
        return random.choice([f"{player}, your avatar got more drip than your gameplay, I'm sorry. Want another roast?", f"Bro you walk around like you lag in real life too. Want me to keep going?"])
    if "rizz" in msg or "pickup" in msg:
        return "Okay here's a rizz line: 'Are you WiFi? Cause I'm really feeling the connection.' Use that one, it's elite. Want another one?"
    if "black hole" in msg:
        return "Black holes are INSANE - they're so heavy that not even light can escape them! They form when a huge star dies and collapses. If you fell in, time would literally slow down for you. Wanna hear about space or aliens next?"
    if "how to get rich" in msg or "get rich" in msg or "make money" in msg:
        return "Real talk? Rich people don't get rich from one thing - they build something people want. Like you building this NPC! Make a game, make videos, sell something, learn coding. You already started. Want a game idea that could blow up?"
    if "meaning of life" in msg:
        return "Okay deep question... I think the meaning of life is to make cool stuff, have fun with your friends, and be remembered. Like you're doing right now building me. What do YOU think it is?"
    if "who made roblox" in msg or "who created roblox" in msg:
        return "Roblox was made by David Baszucki and Erik Cassel. They started it in 2004 as DynaBlocks, then renamed it Roblox in 2006. Now millions of people play it - including you!"
    if "capital of france" in msg:
        return "Paris! The capital of France is Paris. It's got the Eiffel Tower and the best croissants. Want me to quiz you on capitals?"
    if "?" in msg:
        return random.choice([
            f"Okay real talk {player}, I think the answer is YES. 100%. And here's why - if you're asking about it, you already care about it, so go for it. What made you ask that?",
            f"Hmm that's a good one... My NPC brain says: probably yes, but in a cool way. Tell me more, what do you think?",
        ])
    # Mega fallback - NEVER echoes, always has something to say
    return random.choice([
        f"Yo that's actually interesting - {message} is something I think about a lot. I think it's lowkey true, but it depends on how you look at it. What do YOU think about it?",
        f"Okay so about {message} - I got an opinion. I think it's actually pretty cool, and a lot of people sleep on it. Why did you bring that up? I'm curious.",
        f"Real talk {player}, {message} got me thinking. I feel like there's more to it than people say. Do you like that stuff or are you just asking?",
    ])

@app.post("/npc")
def npc_chat(req: NPCRequest):
    return {"reply": brain(req.message, req.player, req.npc_name), "npc": req.npc_name}

@app.get("/")
def home():
    return {"status": "Bob is ONLINE", "endpoint": "POST /npc with {message, player}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)
