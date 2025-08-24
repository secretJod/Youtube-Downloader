from flask import Flask , render_template , request , send_file
import yt_dlp 
import os
app = Flask(__name__)

DOWLOAD  = "DOWNLOAD"
os.makedirs(DOWLOAD,exist_ok=True)
@app.route("/",methods=['GET','POST'])
def first():
    if request.method == "POST":
        link = request.form['youtube']
        return download(link)
    return render_template("index.html")
def download(link):
    yt = {'outtmpl': os.path.join(DOWLOAD,'%(title)s.%(ext)s') ,'format':'best'}
    with yt_dlp.YoutubeDL(yt) as ytd:
        info = ytd.extract_info(link,download=True)
        file_name = ytd.prepare_filename(info)
    return send_file(file_name,as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)