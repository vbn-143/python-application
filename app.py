from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Bhavana Online Training Center</title>
        <style>
            body {
                font-family: Arial;
                margin: 0;
                background: #f4f6f9;
            }
            header {
                background: #2c3e50;
                color: white;
                padding: 20px;
                text-align: center;
            }
            .tagline {
                font-size: 14px;
                color: #ddd;
            }
            .container {
                padding: 20px;
                text-align: center;
            }
            .courses {
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
            }
            .card {
                background: white;
                margin: 15px;
                padding: 20px;
                width: 250px;
                border-radius: 10px;
                box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            }
            .card h3 {
                margin: 10px 0;
            }
            .price {
                color: green;
                font-weight: bold;
            }
            form {
                margin-top: 30px;
                background: white;
                padding: 20px;
                display: inline-block;
                border-radius: 10px;
                box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            }
            input {
                padding: 10px;
                margin: 10px;
                width: 200px;
            }
            button {
                background: #27ae60;
                color: white;
                border: none;
                padding: 10px 20px;
                cursor: pointer;
                border-radius: 5px;
            }
            button:hover {
                background: #219150;
            }
        </style>
    </head>
    <body>

        <header>
            <h1>Bhavana Online Training Center</h1>
            <p class="tagline">Where hardwork and talent creates success.</p>
        </header>

        <div class="container">
            <h2>Our Courses</h2>

            <div class="courses">
                <div class="card">
                    <h3>DevOps Mastery</h3>
                    <p class="price">₹4999</p>
                </div>

                <div class="card">
                    <h3>Python Full Stack</h3>
                    <p class="price">₹3999</p>
                </div>

                <div class="card">
                    <h3>Cloud (AWS & Azure)</h3>
                    <p class="price">₹5999</p>
                </div>
            </div>

            <h2>Enroll Now</h2>

            <form action="/enroll" method="post">
                <input type="text" name="name" placeholder="Enter your name" required><br>
                <input type="text" name="course" placeholder="Enter course name" required><br>
                <button type="submit">Enroll</button>
            </form>
        </div>

    </body>
    </html>
    """

@app.route('/enroll', methods=['POST'])
def enroll():
    name = request.form.get('name')
    course = request.form.get('course')

    return f"""
    <html>
    <head>
        <style>
            body {{
                font-family: Arial;
                text-align: center;
                background: #f4f6f9;
                padding-top: 50px;
            }}
            .box {{
                background: white;
                padding: 30px;
                display: inline-block;
                border-radius: 10px;
                box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            }}
            a {{
                display: inline-block;
                margin-top: 20px;
                text-decoration: none;
                background: #3498db;
                color: white;
                padding: 10px 20px;
                border-radius: 5px;
            }}
        </style>
    </head>
    <body>
        <div class="box">
            <h2>🎉 Enrollment Successful!</h2>
            <p>Thank you <b>{name}</b> for enrolling in <b>{course}</b></p>
            <a href="/">Go Back Home</a>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
