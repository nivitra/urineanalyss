def generate_pdf(patient_id, reading_id, data):
    # Dummy WeasyPrint generation logic
    pdf_path = f"/tmp/{reading_id}.pdf"
    with open(pdf_path, "w") as f:
        f.write("DUMMY PDF CONTENT")

    # Upload to S3
    s3_url = f"s3://mybucket/reports/{reading_id}.pdf"

    return s3_url
