from flask import Flask, request, jsonify, render_template_string
import g4f

app = Flask(__name__)

# 🤖 AI ENGINE
def get_ai_response(query):
    try:
        response = g4f.ChatCompletion.create(
            model=g4f.models.gpt_4,
            messages=[
                {"role": "system", "content": "You are Cyber AI Pro Max. Provide detailed, expert-level responses with code blocks if necessary."},
                {"role": "user", "content": query}
            ]
        )
        return response
    except Exception as e:
        return f"⚠️ Error: {str(e)}"

# 🌐 NEXT-GEN CYBER DASHBOARD UI (CHAMAK ANIMATION EDITION)
HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>⚡ CYBER AI PRO MAX | ADAN FAISAL</title>
    
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;900&family=Inter:wght@300;500;700&display=swap" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.8.0/styles/tokyo-night-dark.min.css">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.8.0/highlight.min.js"></script>
    
    <style>
        :root { 
            --primary: #00f2fe; 
            --secondary: #4facfe;
            --bg-dark: #05070a;
            --glass: rgba(15, 20, 28, 0.85);
            --border: rgba(0, 242, 254, 0.3);
        }
        
        body { 
            margin: 0; background: var(--bg-dark); 
            font-family: 'Inter', sans-serif; color: #e5e7eb; 
            height: 100vh; display: flex; flex-direction: column; overflow: hidden;
        }

        /* 🏆 HEADER SECTION */
        .header { 
            padding: 15px 30px; background: var(--glass);
            backdrop-filter: blur(20px); border-bottom: 2px solid var(--primary);
            display: flex; justify-content: space-between; align-items: center;
            box-shadow: 0 0 30px rgba(0, 242, 254, 0.2); z-index: 100;
        }

        .brand h1 { 
            margin: 0; font-family: 'Orbitron', sans-serif; font-size: 22px; 
            color: white; letter-spacing: 2px;
        }

        /* ✨ CHAMAK ANIMATION (MADE BY ADAN FAISAL) */
        .chamak-text {
            font-family: 'Orbitron', sans-serif;
            font-size: 16px;
            font-weight: 900;
            letter-spacing: 3px;
            text-transform: uppercase;
            padding: 10px 25px;
            border: 2px solid transparent;
            border-radius: 10px;
            background: rgba(0,0,0,0.5);
            /* Purana Python chamak effect */
            animation: chamakEffect 3s infinite linear, glowPulse 1.5s infinite alternate;
        }

        @keyframes chamakEffect {
            0% { color: #00f2fe; text-shadow: 0 0 10px #00f2fe; border-color: #00f2fe; }
            25% { color: #ff00ff; text-shadow: 0 0 10px #ff00ff; border-color: #ff00ff; }
            50% { color: #4facfe; text-shadow: 0 0 10px #4facfe; border-color: #4facfe; }
            75% { color: #00ff00; text-shadow: 0 0 10px #00ff00; border-color: #00ff00; }
            100% { color: #00f2fe; text-shadow: 0 0 10px #00f2fe; border-color: #00f2fe; }
        }

        @keyframes glowPulse {
            from { box-shadow: 0 0 5px rgba(0, 242, 254, 0.2); transform: scale(1); }
            to { box-shadow: 0 0 20px rgba(0, 242, 254, 0.6); transform: scale(1.05); }
        }

        /* 💬 CHAT AREA */
        #chat-container { 
            flex: 1; overflow-y: auto; padding: 40px 10%; 
            display: flex; flex-direction: column; gap: 20px;
        }

        .msg { 
            padding: 20px; border-radius: 15px; max-width: 85%; 
            animation: fadeIn 0.4s ease; line-height: 1.6;
        }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; } }

        .user { background: #1a202c; align-self: flex-end; border: 1px solid #2d3748; }
        .ai { 
            background: var(--glass); align-self: flex-start; 
            border: 1px solid var(--border); border-left: 5px solid var(--primary);
        }

        /* 🧪 LOADING ANIMATION */
        .loader { display: none; align-self: flex-start; margin-left: 10%; margin-bottom: 20px; }
        .loader-box {
            background: #000; padding: 10px 20px; border-radius: 50px;
            border: 1px solid var(--primary); display: flex; align-items: center; gap: 10px;
        }
        .dot { width: 8px; height: 8px; background: var(--primary); border-radius: 50%; animation: bounce 1.4s infinite; }
        .dot:nth-child(2) { animation-delay: 0.2s; }
        .dot:nth-child(3) { animation-delay: 0.4s; }
        @keyframes bounce { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-10px); } }

        /* 🎹 FOOTER */
        .footer { padding: 25px 10%; background: rgba(0,0,0,0.8); }
        .input-group { 
            display: flex; gap: 15px; background: #111; padding: 10px; 
            border-radius: 15px; border: 1px solid var(--border);
        }
        textarea { 
            flex: 1; background: transparent; border: none; color: white; 
            padding: 10px; outline: none; font-size: 16px; resize: none;
        }
        button { 
            background: var(--primary); border: none; padding: 0 25px; 
            border-radius: 10px; font-weight: bold; cursor: pointer; transition: 0.3s;
        }
        button:hover { transform: scale(1.05); box-shadow: 0 0 15px var(--primary); }

        pre { background: #000 !important; padding: 15px; border-radius: 10px; border: 1px solid #333; overflow-x: auto; }
    </style>
</head>
<body>

<header class="header">
    <div class="brand">
        <h1>CYBER AI V4</h1>
        <div style="font-size: 10px; color: var(--primary); letter-spacing: 2px;">NEURAL LINK ACTIVE</div>
    </div>
    <div class="chamak-text">MADE BY ADAN FAISAL</div>
</header>

<main id="chat-container">
    <div class="msg ai">
        <b>SYSTEM INITIALIZED.</b><br>
        Cyber Intelligence Core is online. Developed and Encrypted by <b>Adan Faisal</b>. 
        Please provide your query.
    </div>
</main>

<div id="loader" class="loader">
    <div class="loader-box">
        <span style="color: var(--primary); font-size: 12px; font-weight: 900;">AI ANALYZING</span>
        <div class="dot"></div><div class="dot"></div><div class="dot"></div>
    </div>
</div>

<footer class="footer">
    <div class="input-group">
        <textarea id="userInput" placeholder="Ask Adan Faisal's AI..." rows="1"></textarea>
        <button onclick="sendRequest()">SEND</button>
    </div>
    <div style="text-align: center; color: #444; font-size: 10px; margin-top: 10px; letter-spacing: 3px;">
        © 2024 ADAN FAISAL SYSTEMS PRO MAX
    </div>
</footer>

<script>
    const chatContainer = document.getElementById("chat-container");
    const loader = document.getElementById("loader");

    function addMessage(text, role) {
        const div = document.createElement("div");
        div.className = `msg ${role}`;
        if(role === 'ai') {
            div.innerHTML = marked.parse(text);
        } else {
            div.innerText = text;
        }
        chatContainer.appendChild(div);
        chatContainer.scrollTop = chatContainer.scrollHeight;
        document.querySelectorAll('pre code').forEach((block) => hljs.highlightElement(block));
    }

    async function sendRequest() {
        const input = document.getElementById("userInput");
        const msg = input.value.trim();
        if(!msg) return;

        addMessage(msg, "user");
        input.value = "";

        loader.style.display = "block";
        chatContainer.appendChild(loader);
        chatContainer.scrollTop = chatContainer.scrollHeight;

        try {
            const res = await fetch("/chat", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ message: msg })
            });
            const data = await res.json();
            loader.style.display = "none";
            addMessage(data.reply, "ai");
        } catch (e) {
            loader.style.display = "none";
            addMessage("⚠️ CRITICAL ERROR: Could not sync with AI Core.", "ai");
        }
    }

    document.getElementById("userInput").addEventListener("keydown", (e) => {
        if(e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            sendRequest();
        }
    });
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    msg = data.get("message")
    reply = get_ai_response(msg)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)