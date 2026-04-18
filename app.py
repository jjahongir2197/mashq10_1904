from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        ism = request.form.get('ism')
        return f"<h1>Salom, {ism}!</h1>"
    return render_template('form.html')

if __name__ == '__main__':
    app.run(debug=True)
