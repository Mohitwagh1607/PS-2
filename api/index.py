from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/index', methods=['GET'])
def analyze_tone():
    text = request.args.get('text', '').lower()
    
    if not text:
        return jsonify({"feedback": "Please say something so I can analyze your tone!"})
        
    # Simple, crash-proof keyword logic
    if any(word in text for word in ['stupid', 'hate', 'dumb', 'angry', 'idiot', 'never']):
        tone = "🔴 Aggressive/Negative"
        coach = "Try using 'I feel' statements instead of harsh words. Take a deep breath!"
    elif any(word in text for word in ['sorry', 'maybe', 'just', 'idk', 'guess', 'sorry but']):
        tone = "🟡 Passive/Unconfident"
        coach = "Be more assertive! You don't need to apologize for sharing your thoughts. Stand tall."
    elif any(word in text for word in ['happy', 'excited', 'good', 'great', 'love', 'thanks']):
        tone = "🟢 Positive/Enthusiastic"
        coach = "Great energy! Your tone is welcoming and friendly."
    else:
        tone = "🔵 Neutral"
        coach = "Your tone is balanced and professional. Keep maintaining good eye contact!"
        
    return jsonify({
        "tone": tone,
        "coach": coach
    })
if __name__ == '__main__':
    app.run(debug=True, port=5000)