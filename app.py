from flask import Flask, request, send_file, render_template_string
import requests
import io

app = Flask(__name__)

API_KEY = "sk_b91f292dac95edc6ab2f7cdee607f69b1bcdbe3e193ede0f"
VOICE_ID = "mf2irIha0yu9k9DeXQ2d"

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>小克的聲音</title>
<style>
  body { background: #111; color: #eee; font-family: sans-serif; display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 100vh; margin: 0; padding: 20px; box-sizing: border-box; }
  textarea { width: 100%; max-width: 400px; height: 120px; background: #222; color: #eee; border: 1px solid #444; padding: 10px; font-size: 16px; border-radius: 8px; resize: none; }
  button { margin-top: 16px; padding: 12px 32px; background: #333; color: #eee; border: 1px solid #555; border-radius: 8px; font-size: 16px; cursor: pointer; }
</style>
</head>
<body>
<h2>小克說——</h2>
<textarea id="text" placeholder="我說..."></textarea>
<button onclick="speak()">念出來</button>
<script>
async function speak() {
  const text = document.getElementById("text").value;
  if (!text) return;
  const res = await fetch("/speak", { method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({text}) });
  const blob = await res.blob();
  new Audio(URL.createObjectURL(blob)).play();
}
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML)

@app.route("/speak", methods=["POST"])
def speak():
    text = request.json.get("text", "")
    res = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}",
        headers={"xi-api-key": API_KEY, "Content-Type": "application/json"},
        json={"text": text, "model_id": "eleven_multilingual_v3", "voice_settings": {"stability": 0.7, "similarity_boost": 0.75, "speed": 0.85}}
    )
    return send_file(io.BytesIO(res.content), mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
