
from flask import Flask, render_template, request, send_file
import pymysql
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

app = Flask(__name__)

db = pymysql.connect(
    host='localhost',
    user='root',
    password='',
    database='buspass_db'
)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/apply', methods=['POST'])
def apply():
    name=request.form['name']
    email=request.form['email']
    route=request.form['route']
    pass_type=request.form['pass_type']

    cur=db.cursor()
    cur.execute(
        'INSERT INTO passes(name,email,route,pass_type) VALUES(%s,%s,%s,%s)',
        (name,email,route,pass_type)
    )
    db.commit()

    pdf='bus_pass.pdf'
    doc=SimpleDocTemplate(pdf)
    styles=getSampleStyleSheet()
    data=[
        Paragraph('Cloud Bus Pass',styles['Title']),
        Paragraph(f'Name: {name}',styles['Normal']),
        Paragraph(f'Email: {email}',styles['Normal']),
        Paragraph(f'Route: {route}',styles['Normal']),
        Paragraph(f'Pass Type: {pass_type}',styles['Normal'])
    ]
    doc.build(data)

    return send_file(pdf, as_attachment=True)

@app.route('/admin')
def admin():
    cur=db.cursor()
    cur.execute('SELECT * FROM passes')
    rows=cur.fetchall()
    return {'records': [list(r) for r in rows]}

if __name__=='__main__':
    app.run(debug=True)
