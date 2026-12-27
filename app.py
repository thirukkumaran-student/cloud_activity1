import os

from flask import Flask, render_template, request

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024


@app.route('/', methods=['GET', 'POST'])
def home():
    name = ''
    error = ''
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        if not name:
            error = 'Please enter your name.'
        elif len(name) > 100:
            error = 'Please use a name with 100 characters or fewer.'
            name = ''
    return render_template('index.html', name=name, error=error)


@app.get('/health')
def health():
    return {'status': 'ok'}


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=int(os.environ.get('PORT', '5000')))
