from flask import Flask, render_template, request
import joblib

from agent import PetHealthAgent

app = Flask(__name__)

# ==================================================
# LOAD MODEL
# ==================================================

model = joblib.load('pet_health_research_model.pkl')
label_encoder = joblib.load('label_encoder.pkl')

# ==================================================
# AGENTIC AI
# ==================================================

pet_agent = PetHealthAgent(model, label_encoder)


# ==================================================
# HOME PAGE
# ==================================================

@app.route('/')
def home():
    return render_template('home.html')


# ==================================================
# ABOUT PAGE
# ==================================================

@app.route('/about')
def about():
    return render_template('about.html')


# ==================================================
# PREDICTION PAGE (Agentic AI)
# ==================================================

@app.route('/prediction', methods=['GET', 'POST'])
def prediction():
    result = None

    if request.method == 'POST':
        patient_data = {
            'symptoms_text': request.form['symptoms'],
            'age': int(request.form['age']),
            'gender': request.form['gender'],
            'weight': float(request.form['weight']),
            'duration': request.form['duration'],
            'body_temp': float(request.form['body_temp']),
            'heart_rate': int(request.form['heart_rate']),
        }

        result = pet_agent.run(patient_data)

        if not result['success']:
            return render_template(
                'prediction.html',
                error=result.get('error', 'Prediction failed.'),
                agent_steps=result.get('agent_steps'),
            )

    return render_template(
        'prediction.html',
        prediction=result['prediction'] if result else None,
        top_predictions=result['top_predictions'] if result else None,
        symptoms=result['symptoms'] if result else None,
        treatment=result['treatment'] if result else None,
        risk_level=result['risk_level'] if result else None,
        risk_flags=result['risk_flags'] if result else None,
        agent_steps=result['agent_steps'] if result else None,
        agent_summary=result['agent_summary'] if result else None,
        recommended_action=result['recommended_action'] if result else None,
        confidence=result['confidence'] if result else None,
    )


# ==================================================
# RUN APP
# ==================================================

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
