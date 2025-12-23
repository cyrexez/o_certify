from flask import Flask, render_template, Response
import pandas as pd
from xhtml2pdf import pisa
from io import BytesIO

app = Flask(__name__)

# Load your CSV data
df = pd.read_csv('people_list.csv')

def html_to_pdf(html_string):
    """Convert HTML string to PDF"""
    pdf_file = BytesIO()
    pisa.CreatePDF(BytesIO(html_string.encode('utf-8')), pdf_file)
    pdf_file.seek(0)
    return pdf_file.read()

@app.route('/')
def home():
    return render_template('certificate.html', data=df.to_dict('records'))

@app.route('/certificate/<int:id>')
def certificate(id):
    person = df.iloc[id].to_dict()
    return render_template('single_certificate.html', person=person)

@app.route('/certificate/<int:id>/pdf')
def certificate_pdf(id):
    person = df.iloc[id].to_dict()
    html_string = render_template('single_certificate.html', person=person)
    
    # Convert HTML to PDF
    pdf = html_to_pdf(html_string)
    
    filename = f"certificate_{person.get('First Name', 'user')}_{person.get('Last Name', '')}.pdf"
    return Response(
        pdf,
        mimetype='application/pdf',
        headers={'Content-Disposition': f'attachment; filename={filename}'}
    )

@app.route('/certificates/all/pdf')
def all_certificates_pdf():
    html_string = render_template('all_certificates.html', data=df.to_dict('records'))
    pdf = html_to_pdf(html_string)
    
    return Response(
        pdf,
        mimetype='application/pdf',
        headers={'Content-Disposition': 'attachment; filename=all_certificates.pdf'}
    )

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False, host='0.0.0.0', port=5001)