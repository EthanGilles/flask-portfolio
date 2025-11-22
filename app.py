from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/resume')
def resume():
    resume_data = {
        'name': 'Ethan Gilles',
        'title': 'Associate Solutions Designer and Network Engineering Student',
        'email': 'ehgilles01@gmail.com',
        'phone': '(207) 530-2580',
        'location': 'Longmont, Colorado',
        'summary': 'Passionate Solutions Designer with expertise in Agentic AI and network engineering.',
        'experience': [
            {
                'company': 'Visa',
                'position': 'Associate Solutions Designer',
                'duration': '2025 - Present | Denver, CO',
                'description': 'Developing Agentic AI solutions to assist with integrating various Value Added Services into Visa Net.',
            },
            {
                'company': 'Seagate',
                'position': 'NAS Systems Firmware DevOps Intern',
                'duration': 'Summer 2025 | Longmont, CO',
                'description': 'Transitioned build CI containers from Apache Mesos to Kubernetes and implemented monitoring using Prometheus.',
            }
        ],
        'education': [
            {
                'school': 'University of Southern Maine',
                'degree': 'Bachelor of Science in Computer Science',
                'year': '2021-2025'
            },
            {
                'school': 'University of Colorado Boulder',
                'degree': 'Masters in Network Engineering',
                'year': 'Expected 2027'
            },
        ],
        'skills': ['Python', 'Flask', 'Kubernetes', 'Docker', 'Jenkins', 'Git', 'Network Architecture', 'AWS']
    }
    return render_template('resume.html', resume=resume_data)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)
