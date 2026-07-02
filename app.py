from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

# IBM Watson ML Configuration
API_KEY = "jsyEMu5X3jstv1SHMKL3DHs_jLtXt1T3IsFUFInfUNEw"
ML_ENDPOINT = "https://au-syd.ml.cloud.ibm.com/ml/v4/deployments/019f213e-2514-772c-bfac-339f83a54a09/predictions?version=2021-05-01"
IAM_TOKEN_URL = "https://iam.cloud.ibm.com/identity/token"

# Crop emoji mapping for visual flair
CROP_EMOJI = {
    "rice": "🌾", "maize": "🌽", "chickpea": "🫘", "kidneybeans": "🫘",
    "pigeonpeas": "🌿", "mothbeans": "🌿", "mungbean": "🌱", "blackgram": "🌱",
    "lentil": "🌿", "pomegranate": "🍎", "banana": "🍌", "mango": "🥭",
    "grapes": "🍇", "watermelon": "🍉", "muskmelon": "🍈", "apple": "🍎",
    "orange": "🍊", "papaya": "🍈", "coconut": "🥥", "cotton": "🌸",
    "jute": "🌿", "coffee": "☕",
}

CROP_INFO = {
    "rice": "Thrives in humid, waterlogged conditions. Staple food for over half the world.",
    "maize": "Versatile cereal crop requiring warm temperatures and moderate rainfall.",
    "chickpea": "Drought-tolerant legume, rich in protein and fibre.",
    "kidneybeans": "Grows well in well-drained soil with moderate moisture.",
    "pigeonpeas": "Hardy legume suited to semi-arid tropical climates.",
    "mothbeans": "Extremely drought-resistant crop grown in arid regions.",
    "mungbean": "Fast-growing legume ideal for warm, humid climates.",
    "blackgram": "Short-duration pulse crop, excellent soil nitrogen fixer.",
    "lentil": "Cool-season legume with high protein content.",
    "pomegranate": "Prefers semi-arid climate; tolerates drought and poor soils.",
    "banana": "Tropical fruit needing high humidity and warm temperatures.",
    "mango": "Tropical fruit thriving in hot, dry seasons followed by monsoon.",
    "grapes": "Requires warm, dry summers and well-drained soils.",
    "watermelon": "Warm-season crop needing sandy loam soil and full sun.",
    "muskmelon": "Grows best in dry, warm climates with sandy soil.",
    "apple": "Cool-climate fruit requiring chilling hours for proper flowering.",
    "orange": "Subtropical citrus needing moderate rainfall and well-drained soil.",
    "papaya": "Fast-growing tropical fruit sensitive to waterlogging.",
    "coconut": "Tropical palm thriving in coastal, humid environments.",
    "cotton": "Warm-season fibre crop requiring deep, well-drained soil.",
    "jute": "Needs hot, humid climate and well-distributed rainfall.",
    "coffee": "Shade-grown tropical crop needing rich, well-drained soil.",
}


def get_ibm_token():
    """Fetch a fresh IAM bearer token using the API key."""
    resp = requests.post(
        IAM_TOKEN_URL,
        data={"apikey": API_KEY, "grant_type": "urn:ibm:params:oauth:grant-type:apikey"},
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()["access_token"]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    # Validate inputs
    required_fields = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing field: {field}"}), 400

    try:
        values = [[
            float(data["N"]),
            float(data["P"]),
            float(data["K"]),
            float(data["temperature"]),
            float(data["humidity"]),
            float(data["ph"]),
            float(data["rainfall"]),
        ]]

        token = get_ibm_token()

        payload = {
            "input_data": [{
                "fields": ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"],
                "values": values,
            }]
        }

        ml_resp = requests.post(
            ML_ENDPOINT,
            json=payload,
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
            timeout=30,
        )
        ml_resp.raise_for_status()
        result = ml_resp.json()

        # Extract predicted label
        predictions = result.get("predictions", [{}])
        pred_values = predictions[0].get("values", [[]])[0]
        label = pred_values[0] if pred_values else "Unknown"
        label_lower = str(label).lower()

        return jsonify({
            "crop": label,
            "emoji": CROP_EMOJI.get(label_lower, "🌱"),
            "info": CROP_INFO.get(label_lower, "A great choice for your soil and climate conditions!"),
        })

    except requests.HTTPError as e:
        return jsonify({"error": f"IBM Watson ML error: {e.response.text}"}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
