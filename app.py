from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Bhavana Online Training Center</h1>
    <p><i>Where hardwork and talent creates success.</i></p>
    <h2>Available Courses</h2>
    <ul>
        <li>DevOps Mastery - ₹4999</li>
        <li>Python Full Stack - ₹3999</li>
        <li>Cloud (AWS & Azure) - ₹5999</li>
    </ul>
    
    <h2>Enroll Now</h2>
    <form action="/enroll" method="post">
        Name: <input type="text" name="name"><br><br>
        Course: <input type="text" name="course"><br><br>
        <input type="submit" value="Enroll">
    </form>
    """

@app.route('/enroll', methods=['POST'])
def enroll():
    name = request.form.get('name')
    course = request.form.get('course')
    return f"<h2>🎉 Thank you {name} for enrolling in {course}!</h2><a href='/'>Go Back</a>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)