
from flask import Flask, render_template, request, redirect, url_for
from vote_database import create_db, add_vote, get_results

app = Flask(__name__) #initialize our app
create_db()  # initialize DB


CANDIDATES = ["Alice", "White Rabbit", "Caterpillar", "Queen of Hearts"]

@app.route('/')
def index():
    vote_counts = get_results()
    return render_template( 'index.html', candidates=CANDIDATES, votes=vote_counts)

@app.route('/vote', methods=['POST']) # submits a  vote
def vote():
    candidate = request.form.get("candidate")
    if candidate in CANDIDATES: 
        add_vote(candidate)
    return redirect(url_for('results'))

@app.route('/results')
def results():
    vote_counts = get_results() #retrieves votes from the database
    return render_template('results.html', votes=vote_counts)
    #The number of votes each candidate has received so far — up to the most recent submission

if __name__ == "__main__":
    app.run(debug=True)

