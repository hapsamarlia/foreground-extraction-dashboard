from flask import Flask, request, render_template_string
from rembg import remove
from PIL import Image

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>AI Background Remover</title>
    <style>
        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(to right, #6a11cb, #2575fc);
            margin: 0;
            color: white;
            text-align: center;
        }

        .container {
            background: white;
            color: black;
            width: 80%;
            margin: 50px auto;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0px 10px 30px rgba(0,0,0,0.2);
        }

        h1 {
            margin-bottom: 20px;
        }

        input[type="file"] {
            padding: 10px;
            margin: 10px 0;
        }

        button {
            background: #2575fc;
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 8px;
            cursor: pointer;
            font-size: 16px;
        }

        button:hover {
            background: #6a11cb;
        }

        .images {
            display: flex;
            justify-content: space-around;
            margin-top: 30px;
        }

        .card {
            background: #f4f4f4;
            padding: 15px;
            border-radius: 10px;
            width: 40%;
            box-shadow: 0px 5px 15px rgba(0,0,0,0.1);
        }

        img {
            width: 100%;
            border-radius: 10px;
        }

        h3 {
            margin-top: 20px;
        }
    </style>
</head>
<body>

    <div class="container">
        <h1>Background Extraction</h1>

        <form method="POST" enctype="multipart/form-data">
            <input type="file" name="file" required>
            <br>
            <button type="submit">Remove Background</button>
        </form>

        {% if input_image %}
            <h3>Result</h3>

            <div class="images">
                <div class="card">
                    <h4>Original Image</h4>
                    <img src="{{ input_image }}">
                </div>

                <div class="card">
                    <h4>Background Removed</h4>
                    <img src="{{ output_image }}">
                </div>
            </div>
        {% endif %}
    </div>

</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def home():
    input_image = None
    output_image = None

    if request.method == 'POST':
        file = request.files['file']
        
        input_path = "static/input.png"
        output_path = "static/output.png"

        file.save(input_path)

        input_img = Image.open(input_path)
        output_img = remove(input_img)
        output_img.save(output_path)

        input_image = input_path
        output_image = output_path

    return render_template_string(HTML, input_image=input_image, output_image=output_image)

if __name__ == '__main__':
    app.run(debug=True)