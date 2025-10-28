from flask import Flask, render_template, request 

app = Flask(__name__)

listings = [
                {"title": "Lively SF Apt.", "price": 137, "location": "San Francisco"},
                {"title": "Rustic Farmhouse", "price": 89, "location": "Madera"}
]

@app.route('/')
def home():
	return render_template('home.html')

@app.route('/listings')
def show_listings():
	return render_template('listings.html', listings=listings)

@app.route('/login', methods=['GET', 'POST'])
def login():
	if request.method == 'POST':
		username = request.form.get('username')
		return f"Welcome, {username}!"
	return render_template('login.html')

if __name__ == '__main__':
        app.run(debug=True)
