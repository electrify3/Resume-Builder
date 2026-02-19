from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/main", methods=["GET", "POST"])
def main():
    if request.method == "POST":
        selected_template = request.form.get("template")
        return f"<h3 style='font-family: Arial, sans-serif'>You selected {selected_template}</h3>"

    return render_template("main.html")



if __name__ == '__main__':
    app.run(port=8000, debug=True)