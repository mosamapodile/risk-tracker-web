from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Simple in-memory storage
risks = []

@app.route('/')
def index():
    # Sort risks: highest score (Impact * Likelihood) first
    sorted_risks = sorted(risks, key=lambda x: x['impact'] * x['likelihood'], reverse=True)
    return render_template('index.html', risks=sorted_risks)

@app.route('/add', methods=['POST'])
def add_risk():
    title = request.form.get('title')
    impact = int(request.form.get('impact', 1))
    likelihood = int(request.form.get('likelihood', 1))
    
    if title:
        risks.append({
            'title': title,
            'impact': impact,
            'likelihood': likelihood,
            'score': impact * likelihood
        })
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)