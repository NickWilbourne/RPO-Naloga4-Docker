from typing import AsyncGenerator

from flask import Flask, request, render_template, flash, redirect
from PIL import Image, ImageFont, ImageDraw, ImageOps
import os

UPLOAD_FOLDER = '/var/flasksite/imgs'
ALLOWED_EXTENSIONS = {'jpg', 'png'}

app = Flask(__name__)
app.secret_key = b'_5#y2L"F4Q8z\n\xec]/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

romanFontLarge = ImageFont.truetype("/var/flasksite/RomanNormal.ttf", 72)
romanFontSmall = ImageFont.truetype("/var/flasksite/RomanNormal.ttf", 24)

imgWidth = 500
imgMargin = 40
textMargin = 110
rectDist = 3
rectWidth = 2

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":
        if 'fileUpload' not in request.files:
            return "No file part"
        file = request.files["fileUpload"]
        if file.filename == '':
            return "No selected file"
        upper_text = request.form.get("utext")
        lower_text = request.form.get("ltext")
        if file and allowed_file(file.filename) and upper_text and lower_text:
            filename = "curr_img.jpg"
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            im = Image.open("/var/flasksite/imgs/curr_img.jpg")
            imgHeight = (int)(im.height*imgWidth/im.width)
            meme = Image.new("RGB", (imgWidth+imgMargin*2, imgHeight+imgMargin+textMargin), "black")
            d = ImageDraw.Draw(meme)
            meme.paste(ImageOps.fit(im,(imgWidth, imgHeight)), (imgMargin, imgMargin, imgWidth+imgMargin, imgMargin+imgHeight))
            d.rectangle([(imgMargin-rectDist,imgMargin-rectDist),(imgWidth+imgMargin+rectDist, imgMargin+imgHeight+rectDist)], outline="white",width=rectWidth)
            d.text((imgWidth/2+imgMargin,imgMargin+imgHeight+rectDist+rectWidth+4),upper_text,fill="white",anchor="ma",font=romanFontLarge)
            d.text((imgWidth/2+imgMargin,imgMargin+imgHeight+rectDist+rectWidth+62),lower_text,fill="white",anchor="ma",font=romanFontSmall)
            meme.save("/var/flasksite/static/gen_img.jpg")

        return render_template("img.html")
    return render_template("form.html")

app.run(host='0.0.0.0', port=5000)
