import sys
print(sys.executable)
from flask import Flask, render_template, request
from parser import analyze_logs

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None

    if request.method == 'POST':
        file = request.files['logfile']
        if file:
            log_lines = file.read().decode('utf-8').splitlines()
            result = analyze_logs(log_lines)

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)