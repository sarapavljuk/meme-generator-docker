import os
from datetime import datetime
from flask import Flask, render_template, request, url_for
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)

GENERATED_FOLDER = os.path.join("static", "generated")
os.makedirs(GENERATED_FOLDER, exist_ok=True)

DEFAULT_FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def generate_meme(image_path, top_text, bottom_text):
    img = Image.open(image_path).convert("RGB")
    width, height = img.size
    draw = ImageDraw.Draw(img)

    font_size = int(height / 28)
    try:
        font = ImageFont.truetype(DEFAULT_FONT_PATH, font_size)
    except IOError:
        font = ImageFont.load_default()

    top_text = top_text.upper()
    bottom_text = bottom_text.upper()

    def draw_text_centered(text, y_pos):
        if not text:
            return
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) / 2

        outline_range = 3
        for dx in range(-outline_range, outline_range + 1):
            for dy in range(-outline_range, outline_range + 1):
                draw.text((x + dx, y_pos + dy), text, font=font, fill="black")

        draw.text((x, y_pos), text, font=font, fill="white")

    draw_text_centered(top_text, 10)

    if bottom_text:
        bbox = draw.textbbox((0, 0), bottom_text, font=font)
        text_height = bbox[3] - bbox[1]
        bottom_y = height - text_height - 10
        draw_text_centered(bottom_text, bottom_y)

    filename = f"meme_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}.jpg"
    output_path = os.path.join(GENERATED_FOLDER, filename)
    img.save(output_path, format="JPEG")

    return filename

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    if "image" not in request.files:
        return "Datoteka ni prejeta", 400

    file = request.files["image"]
    if file.filename == "":
        return "Datoteka ni izbrana", 400

    top_text = request.form.get("top_text", "")
    bottom_text = request.form.get("bottom_text", "")

    temp_filename = f"upload_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}.jpg"
    temp_path = os.path.join(GENERATED_FOLDER, temp_filename)
    file.save(temp_path)

    meme_filename = generate_meme(temp_path, top_text, bottom_text)

    try:
        os.remove(temp_path)
    except OSError:
        pass

    meme_url = url_for("static", filename=f"generated/{meme_filename}")
    return render_template("index.html", meme_url=meme_url)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
