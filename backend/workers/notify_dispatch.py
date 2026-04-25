def send_whatsapp(patient_phone, pdf_url, patient_name):
    # Dummy WhatsApp HSM API dispatch
    payload = {
        "to": patient_phone,
        "template": "result_notification",
        "parameters": [
            {"type": "text", "text": patient_name},
            {"type": "text", "text": "Your urine analysis results are ready."},
            {"type": "text", "text": pdf_url},
            {"type": "text", "text": "https://calendly.com/doctor-followup"},
            {"type": "text", "text": "Consent provided"}
        ]
    }
    return {"status": "dispatched", "payload": payload}
