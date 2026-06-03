import os
import uuid
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from livekit import api
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/token", methods=["POST"])
def get_token():
    """Generate a LiveKit token for the user to join a room."""
    try:
        room_name = f"jarvis-room-{uuid.uuid4().hex[:8]}"
        participant_name = request.json.get("name", f"user-{uuid.uuid4().hex[:6]}")

        livekit_url = os.environ.get("LIVEKIT_URL")
        api_key = os.environ.get("LIVEKIT_API_KEY")
        api_secret = os.environ.get("LIVEKIT_API_SECRET")

        if not all([livekit_url, api_key, api_secret]):
            return jsonify({"error": "LiveKit credentials not configured"}), 500

        token = api.AccessToken(api_key, api_secret) \
            .with_identity(participant_name) \
            .with_name(participant_name) \
            .with_grants(api.VideoGrants(
                room_join=True,
                room=room_name,
                can_publish=True,
                can_subscribe=True,
            ))

        return jsonify({
            "token": token.to_jwt(),
            "room": room_name,
            "url": livekit_url,
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "agent": "Jarvis Swahili"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=False)
