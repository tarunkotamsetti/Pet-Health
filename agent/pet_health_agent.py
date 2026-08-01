"""
Agentic AI orchestrator for pet health disease prediction.

Multi-step autonomous agent that:
  1. Analyzes & extracts symptoms from natural language
  2. Assesses vital signs and risk level
  3. Runs XGBoost ML disease prediction
  4. Generates treatment recommendations
  5. Produces a structured clinical report
"""

import numpy as np
import pandas as pd

from .treatment_kb import get_treatment

SYMPTOM_MAP = {
    "fever": "Fever",
    "cough": "Coughing",
    "coughing": "Coughing",
    "sneezing": "Sneezing",
    "vomiting": "Vomiting",
    "diarrhea": "Diarrhea",
    "lethargy": "Lethargy",
    "weight loss": "Weight Loss",
    "nasal discharge": "Nasal Discharge",
    "eye discharge": "Eye Discharge",
    "loss of appetite": "Loss of Appetite",
    "appetite loss": "Loss of Appetite",
    "labored breathing": "Labored Breathing",
    "difficulty breathing": "Labored Breathing",
    "lameness": "Lameness",
    "skin lesions": "Skin Lesions",
    "swollen joints": "Swollen Joints",
    "reduced wool growth": "Reduced Wool Growth",
    "decreased milk yield": "Decreased Milk Yield",
}


class PetHealthAgent:
    """Autonomous multi-tool agent for veterinary disease prediction."""

    AGENT_NAME = "PetHealthAI Agent"
    AGENT_VERSION = "1.0"

    def __init__(self, model, label_encoder):
        self.model = model
        self.label_encoder = label_encoder
        self.steps = []

    def _log_step(self, tool, status, message, detail=None):
        self.steps.append({
            "tool": tool,
            "status": status,
            "message": message,
            "detail": detail or "",
        })

    # ── Tool 1: Symptom Extraction ──────────────────────────────
    def _extract_symptoms(self, symptoms_text):
        detected = []
        text = symptoms_text.lower()

        for key, value in SYMPTOM_MAP.items():
            if key in text:
                detected.append(value)

        detected = list(set(detected))

        if not detected:
            self._log_step(
                "SymptomAnalyzer",
                "error",
                "No valid symptoms detected in the input text.",
                "Ask the user to describe symptoms like fever, coughing, vomiting.",
            )
            return None

        while len(detected) < 4:
            detected.append("Fever")
        detected = detected[:4]

        self._log_step(
            "SymptomAnalyzer",
            "success",
            f"Extracted {len(detected)} clinical symptoms from natural language.",
            f"Detected: {', '.join(detected)}",
        )
        return detected

    # ── Tool 2: Vital Signs Risk Assessment ─────────────────────
    def _assess_vitals(self, body_temp, heart_rate, symptoms_text):
        risk_flags = []
        risk_score = 0

        if body_temp >= 39.5:
            risk_flags.append(f"Elevated body temperature ({body_temp}°C)")
            risk_score += 2
        elif body_temp <= 37.5:
            risk_flags.append(f"Low body temperature ({body_temp}°C)")
            risk_score += 2

        if heart_rate > 120:
            risk_flags.append(f"Tachycardia detected ({heart_rate} bpm)")
            risk_score += 1
        elif heart_rate < 60:
            risk_flags.append(f"Bradycardia detected ({heart_rate} bpm)")
            risk_score += 1

        critical_keywords = [
            "difficulty breathing", "labored breathing",
            "vomiting", "diarrhea", "lethargy",
        ]
        for kw in critical_keywords:
            if kw in symptoms_text.lower():
                risk_score += 1

        if risk_score >= 5:
            risk_level = "Critical"
        elif risk_score >= 3:
            risk_level = "High"
        elif risk_score >= 1:
            risk_level = "Medium"
        else:
            risk_level = "Low"

        detail = "; ".join(risk_flags) if risk_flags else "All vitals within normal range."
        self._log_step(
            "VitalSignsMonitor",
            "success",
            f"Risk assessment complete — level: {risk_level}.",
            detail,
        )
        return risk_level, risk_flags

    # ── Tool 3: ML Disease Prediction ─────────────────────────
    def _predict_disease(self, patient_data, detected_symptoms):
        symptoms_text = patient_data["symptoms_text"].lower()

        input_df = pd.DataFrame([{
            "Age": patient_data["age"],
            "Gender": patient_data["gender"],
            "Weight": patient_data["weight"],
            "Symptom_1": detected_symptoms[0],
            "Symptom_2": detected_symptoms[1],
            "Symptom_3": detected_symptoms[2],
            "Symptom_4": detected_symptoms[3],
            "Duration": patient_data["duration"],
            "Appetite_Loss": "Yes" if "appetite" in symptoms_text else "No",
            "Vomiting": "Yes" if "vomiting" in symptoms_text else "No",
            "Diarrhea": "Yes" if "diarrhea" in symptoms_text else "No",
            "Coughing": "Yes" if "cough" in symptoms_text else "No",
            "Labored_Breathing": (
                "Yes" if "difficulty breathing" in symptoms_text
                or "labored breathing" in symptoms_text else "No"
            ),
            "Lameness": "Yes" if "lameness" in symptoms_text else "No",
            "Skin_Lesions": "Yes" if "skin lesions" in symptoms_text else "No",
            "Nasal_Discharge": "Yes" if "nasal discharge" in symptoms_text else "No",
            "Eye_Discharge": "Yes" if "eye discharge" in symptoms_text else "No",
            "Body_Temperature": patient_data["body_temp"],
            "Heart_Rate": patient_data["heart_rate"],
        }])

        pred = self.model.predict(input_df)[0]
        prediction = self.label_encoder.inverse_transform([pred])[0]
        probabilities = self.model.predict_proba(input_df)[0]
        top3_idx = np.argsort(probabilities)[-3:][::-1]

        top_predictions = []
        for idx in top3_idx:
            top_predictions.append({
                "disease": self.label_encoder.inverse_transform([idx])[0],
                "probability": round(probabilities[idx] * 100, 2),
            })

        confidence = top_predictions[0]["probability"]
        self._log_step(
            "MLPredictor",
            "success",
            f"XGBoost model prediction: {prediction} ({confidence}% confidence).",
            f"Top 3: {', '.join(p['disease'] + ' ' + str(p['probability']) + '%' for p in top_predictions)}",
        )
        return prediction, top_predictions

    # ── Tool 4: Treatment Recommendation ────────────────────────
    def _recommend_treatment(self, disease, risk_level):
        treatment = get_treatment(disease)

        urgency_order = {"Low": 0, "Medium": 1, "High": 2, "Critical": 3}
        disease_urgency = treatment.get("urgency", "Medium")
        final_urgency_val = max(
            urgency_order.get(risk_level, 1),
            urgency_order.get(disease_urgency, 1),
        )
        urgency_labels = {0: "Low", 1: "Medium", 2: "High", 3: "Critical"}
        combined_urgency = urgency_labels[final_urgency_val]

        treatment["combined_urgency"] = combined_urgency

        self._log_step(
            "TreatmentAdvisor",
            "success",
            f"Treatment plan generated for {disease}.",
            f"Urgency: {combined_urgency} | Species: {treatment.get('species', 'N/A')}",
        )
        return treatment

    # ── Tool 5: Report Generator ────────────────────────────────
    def _generate_report(self, prediction, treatment, risk_level, confidence):
        urgency = treatment.get("combined_urgency", risk_level)

        if urgency == "Critical":
            action = "Seek emergency veterinary care immediately."
        elif urgency == "High":
            action = "Schedule a veterinary appointment within 24 hours."
        elif urgency == "Medium":
            action = "Monitor closely and consult a vet within 2–3 days."
        else:
            action = "Continue monitoring; routine vet check if symptoms persist."

        summary = (
            f"Agent analysis complete. Primary diagnosis: {prediction} "
            f"({confidence}% confidence). Risk level: {urgency}. "
            f"Recommended action: {action}"
        )

        self._log_step(
            "ReportGenerator",
            "success",
            "Clinical decision-support report generated.",
            action,
        )
        return summary, action

    # ── Main Agent Loop ─────────────────────────────────────────
    def run(self, patient_data):
        """
        Execute the full agentic pipeline.

        patient_data keys:
            symptoms_text, age, gender, weight, duration,
            body_temp, heart_rate
        """
        self.steps = []

        self._log_step(
            "AgentOrchestrator",
            "running",
            f"{self.AGENT_NAME} v{self.AGENT_VERSION} activated.",
            "Initiating multi-step clinical analysis pipeline…",
        )

        # Step 1 — Symptom extraction
        detected_symptoms = self._extract_symptoms(patient_data["symptoms_text"])
        if detected_symptoms is None:
            return {"success": False, "error": "No valid symptoms detected.", "agent_steps": self.steps}

        # Step 2 — Vital signs
        risk_level, risk_flags = self._assess_vitals(
            patient_data["body_temp"],
            patient_data["heart_rate"],
            patient_data["symptoms_text"],
        )

        # Step 3 — ML prediction
        prediction, top_predictions = self._predict_disease(patient_data, detected_symptoms)
        confidence = top_predictions[0]["probability"]

        # Step 4 — Treatment recommendations
        treatment = self._recommend_treatment(prediction, risk_level)

        # Step 5 — Final report
        agent_summary, recommended_action = self._generate_report(
            prediction, treatment, risk_level, confidence,
        )

        self._log_step(
            "AgentOrchestrator",
            "success",
            "Agent pipeline completed successfully.",
            f"{len(self.steps)} steps executed.",
        )

        return {
            "success": True,
            "prediction": prediction,
            "top_predictions": top_predictions,
            "symptoms": detected_symptoms,
            "treatment": treatment,
            "risk_level": risk_level,
            "risk_flags": risk_flags,
            "agent_steps": self.steps,
            "agent_summary": agent_summary,
            "recommended_action": recommended_action,
            "confidence": confidence,
        }
