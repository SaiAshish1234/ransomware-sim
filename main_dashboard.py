from flask import Flask, render_template, jsonify
import os
import re

app = Flask(__name__)
LOG_FILE = os.path.join(os.path.dirname(__file__), 'detector.log')

def parse_logs():
    alerts = []
    if not os.path.exists(LOG_FILE):
        return alerts
    with open(LOG_FILE, 'r') as f:
        for line in f.readlines():
            level = 'info'
            if 'CRITICAL' in line:  level = 'critical'
            elif 'WARNING'  in line: level = 'warning'

            alerts.append({
                'raw':   line.strip(),
                'level': level
            })
    return list(reversed(alerts))  # newest first

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/logs')
def logs():
    return jsonify(parse_logs())

@app.route('/api/stats')
def stats():
    alerts = parse_logs()
    return jsonify({
        'total':    len(alerts),
        'critical': sum(1 for a in alerts if a['level'] == 'critical'),
        'warnings': sum(1 for a in alerts if a['level'] == 'warning'),
        'info':     sum(1 for a in alerts if a['level'] == 'info'),
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)