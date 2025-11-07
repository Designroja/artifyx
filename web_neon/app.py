from flask import Flask, request, send_file, render_template_string
from io import BytesIO
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
import socket, time

app = Flask(__name__)

def cid(): return socket.gethostname()[:8]

@app.route("/", methods=["GET","POST"])
def index():
    html = """
    <html><body style="background:black;color:#0ff;font-family:Poppins;text-align:center;">
    <h1 style="color:#00ffff;">💫 ArtifyX - NeonVision (v3)</h1>
    <form method="POST" enctype="multipart/form-data">
      <input type="file" name="img" style="background:#222;color:white;">
      <button style="background:#0ff;color:black;">Glowify</button>
    </form>
    {% if img %}<hr><img src="{{ img }}" style="max-width:80%;border:3px solid #0ff;border-radius:15px;">{% endif %}
    </body></html>"""
    if request.method=="POST" and 'img' in request.files:
        image = Image.open(request.files['img']).convert("RGB")
        neon = image.filter(ImageFilter.EDGE_ENHANCE_MORE)
        neon = ImageEnhance.Contrast(neon).enhance(2.5)
        neon = ImageEnhance.Color(neon).enhance(2)
        draw = ImageDraw.Draw(neon)
        draw.text((10, 10), f"NeonVision | {cid()}", fill=(0,255,255))
        buf = BytesIO(); neon.save(buf, "PNG"); buf.seek(0)
        return send_file(buf, mimetype="image/png")
    return render_template_string(html, img=None)

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000)
