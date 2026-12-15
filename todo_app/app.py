import os, random, string, datetime
import logging
from flask import Flask, render_template, redirect, url_for, request, jsonify, make_response
import sys
from pathlib import Path
from shutil import copyfileobj
from urllib.request import urlopen
import requests

cli = sys.modules['flask.cli']
cli.show_server_banner = lambda *x: None
print(os.environ)
if 'GET_TODO_LIST_URL' not in os.environ:
    os.environ['GET_TODO_LIST_URL'] = 'http://localhost:8000/get-todo-list'
if 'POST_TODO_ITEM_URL' not in os.environ:
    os.environ['POST_TODO_ITEM_URL'] = 'http://localhost:8000/post-todo-item'
if 'PICSUM_URL' not in os.environ:
    os.environ['PICSUM_URL'] = "https://picsum.photos/1200"
if 'PORT' not in os.environ:
    os.environ['PORT'] = "8001"
def download_image(url, destination):
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with urlopen(url, timeout=30) as response, destination.open("wb") as image_file:
        copyfileobj(response, image_file)

app = Flask(__name__)
log = logging.getLogger('werkzeug')
log.disabled = True
download_image(os.environ.get('PICSUM_URL'), os.path.join(app.static_folder, "image.jpg"))
image_time = datetime.datetime.now()
todo_list = ["make bed", "buy more coffee", "feed the cat"]

@app.route("/", methods=['GET'])
def index():
    global image_time, todo_list
    if (image_time + datetime.timedelta(minutes=10)) < datetime.datetime.now():
        image_time = datetime.datetime.now()
        download_image(os.environ.get('PICSUM_URL'), os.path.join(app.static_folder, "image.jpg"))
    backend_response = requests.get(os.environ.get("GET_TODO_LIST_URL"))
    todo_list = backend_response.json()
    print(todo_list)
    for item in todo_list:
        print(item)
    return render_template("index.html", image=url_for("static", filename="image.jpg"), todo_list = todo_list)

@app.route('/', methods=['POST'])
def index_post():
    print(f"request: {request}")
    print(f"request.form: {request.form}")
    if request.form.get('method') is not None:
        print(f"PUT URL: {os.environ.get('PUT_TODO_URL')}{request.form['id']}")
        requests.put(os.environ.get('PUT_TODO_URL') + request.form['id'])
        return redirect(url_for('index'))
    if 'closeApp' in request.form:
        print(f"{request.form['closeApp']}")
        os._exit(0)
    print('Got past if no closeApp')
    text = request.form['text']
    print(text)
    requests.post(os.environ.get('POST_TODO_ITEM_URL'), data={'text':text})
    return redirect(url_for('index'))
    #return render_template("index.html", image=url_for("static", filename="image.jpg"), todo_list = todo_list)

@app.route('/healthz')
def healthz():
    try:
        backend_response = requests.get(os.environ.get("GET_TODO_LIST_URL"))
        if backend_response is not None:
            return jsonify(sucess=True)    
        return make_response('no connection to backend', 500)
    except:
        return make_response('no connection to backend', 500)
   
#is run by PORT=1234 python app.py to open on port 1234
if __name__ == '__main__':
    if os.environ.get('PORT') is not None:
        print("Started server from env var PORT")
        print("Server started in port " + str(os.environ['PORT']))
        app.run(host="0.0.0.0", port=os.environ['PORT'])
    else:
        print("Server started in port 8000")
        app.run(host="0.0.0.0", port=8000)
    