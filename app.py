from flask import Flask, render_template, request

app = Flask(__name__)
app.secret_key = "my_secret_key"

users = {'username': "chanchan", 'password': "posa"}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/logincheck", methods=['POST'])
def logincheck():
    username = request.form['username']
    password = request.form['password']
    print(username, password)

    if username == users['username'] and password == users['password']:
        return render_template("admin.html", username=username)
    else:
        return render_template ("invalid.html", username=username)
    
 
if __name__ == "__main__":
    app.run(debug=True)
