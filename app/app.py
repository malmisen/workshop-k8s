from flask import Flask, request, render_template_string
import subprocess

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Vulnerable Web</title>
</head>
<body>

<h1>Vulnerable Web</h1>

<p>Execute command:</p>

<form method="POST">
    <input type="text" name="cmd" style="width:500px;">
    <button type="submit">Execute</button>
</form>

<pre>{{ output }}</pre>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():

    output = ""

    if request.method == "POST":
        cmd = request.form.get("cmd", "")

        try:
            output = subprocess.check_output(
                cmd,
                shell=True,
                stderr=subprocess.STDOUT,
                text=True
            )
        except Exception as e:
            output = str(e)

    return render_template_string(
        HTML,
        output=output
    )

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8080
    )
