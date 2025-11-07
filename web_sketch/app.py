from flask import Flask, request, send_file, render_template_string
from io import BytesIO
from PIL import Image, ImageOps, ImageFilter, ImageDraw
import socket, time

app = Flask(__name__)

def cid(): return socket.gethostname()[:8]

@app.route("/", methods=["GET","POST"])
def index():
    html = """
    <html><body style="background:#fafafa;font-family:Poppins;text-align:center;">
    <h1 style="color:#555;">✏️ ArtifyX - Sketchify (v2)</h1>
    <form method="POST" enctype="multipart/form-data">
      <input type="file" name="img"><button>Upload</button>
    </form>
    {% if img %}<hr><img src="{{ img }}" style="max-width:80%;border-radius:10px;">{% endif %}
    </body></html>"""
    if request.method=="POST" and 'img' in request.files:
        image = Image.open(request.files['img']).convert("L")
        inverted = ImageOps.invert(image)
        blur = inverted.filter(ImageFilter.GaussianBlur(12))
        sketch = ImageOps.colorize(Image.blend(image, blur, 0.5), black="gray", white="white")
        buf = BytesIO(); sketch.save(buf, "PNG"); buf.seek(0)
        return send_file(buf, mimetype="image/png")
    return render_template_string(html, img=None)

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000)
