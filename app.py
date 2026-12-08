import os
import requests
from flask import Flask

app = Flask(__name__)

@app.route("/")
def test_finna():
    osoite = "https://api.finna.fi/v1/search"

    try:
        vastaus = requests.get(
            osoite,
            params={
                "lookfor": "Harry Potter",
                "limit": 5
            },
            timeout=15
        )

        if vastaus.status_code == 200:
            data = vastaus.json()
            maara = len(data.get("records", []))

            return (
                f"Finna-yhteys toimii!<br>"
                f"HTTP-tilakoodi: 200<br>"
                f"Haettuja tietueita: {maara}"
            )

        return (
            f"Finna-yhteys epäonnistui.<br>"
            f"HTTP-tilakoodi: {vastaus.status_code}"
        )

    except Exception as virhe:
        return f"Yhteysvirhe: {virhe}"

if __name__ == "__main__":
    portti = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=portti)
