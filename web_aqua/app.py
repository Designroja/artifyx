from flask import Flask, request, send_file, render_template_string
from io import BytesIO
from PIL import Image, ImageEnhance, ImageOps, ImageFilter, ImageDraw
import time, socket

app = Flask(__name__)

def cid(): return socket.gethostname()[:8]

TEMPLATE = """
<html><body style="background:linear-gradient(120deg,#a6e3e9,#cbf1f5);font-family:Poppins;text-align:center;">
<h1 style="color:#003366;">🌊 ArtifyX - AquaDream (v1)</h1>
<p>Container: {{ cid }} | Time: {{ ts }}</p>
<form method="POST" enctype="multipart/form-data">
<input type="file" name="img" style="padding:10px;border-radius:10px;">
<button style="background:#00bcd4;color:white;padding:10px 20px;border:none;border-radius:10px;">Upload</button>
</form>
{% if img %}
<hr>
<img src="{{ img }}" style="max-width:80%;border-radius:20px;box-shadow:0 0 20px #007b7f;">
{% endif %}
</body></html>
"""

@app.route("/", methods=["GET","POST"])
def index():
    if request.method=="POST" and 'img' in request.files:
        image = Image.open(request.files['img']).convert("RGB")
        # Aqua Effect: Enhance contrast, blur edges, add reflection
        img = image.filter(ImageFilter.SMOOTH_MORE)
        enhancer = ImageEnhance.Color(img)
        img = enhancer.enhance(1.6)
        img = ImageOps.autocontrast(img)
        # Reflection
        reflection = img.transpose(Image.FLIP_TOP_BOTTOM)
        combined = Image.new("RGB", (img.width, img.height * 2))
        combined.paste(img, (0, 0))
        combined.paste(reflection, (0, img.height))
        draw = ImageDraw.Draw(combined)
        draw.text((10, 10), f"AquaDream | {cid()}", fill=(255, 255, 255))
        buf = BytesIO(); combined.save(buf, format='PNG'); buf.seek(0)
        return send_file(buf, mimetype='image/png')
    return render_template_string(TEMPLATE, cid=cid(), ts=time.strftime("%H:%M:%S"), img=None)

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000)
