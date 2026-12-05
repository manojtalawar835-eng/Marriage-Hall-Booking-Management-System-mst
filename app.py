"""Entry point:  python app.py   ->  http://localhost:8080"""
import config
from marriagehall import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=config.SERVER_PORT, debug=False)
