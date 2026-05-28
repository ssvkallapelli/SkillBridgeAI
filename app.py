from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():

    user_message = request.json['message']

    reply = f"""
SkillBridge AI Career Suggestion:

You asked: {user_message}

Recommended Skills:
- Python
- AI Basics
- Communication
- Projects
- Resume Building

Suggested Roadmap:
1. Learn fundamentals
2. Build projects
3. Practice interviews
4. Apply for internships
"""

    return jsonify({
        "reply": reply
    })

if __name__ == '__main__':
    app.run(debug=True)