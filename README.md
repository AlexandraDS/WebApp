# WebApp
Flask Python Voting System
 The website I created is 
called “Exit Poll Wonderland 2025,” and its main focus is the presidential election 
in Wonderland. 
“Presidential Elections in Wonderland” is a web-based voting application built 
using the Flask framework in Python. It offers a user-friendly interface where visitors 
can vote for their favorite candidates by simply clicking a candidate’s button. The 
application provides live updates of vote counts, delivering exit poll results in real 
time.

The Project Layout – directory structure is: 
My_web_project/                    
─ app.py                                  
─ flaskr/                                  
└- __init__.py                      
─ templates/                        
└- index.html                    
─ requirements.txt            
─ votes.db                             
─ static/                                 
└-css/ 
→ the root 
→ the main Python script used to run your Flask app 
→ the Python package 
→ app factory function / builds and configures Flask app instance 
→ contains HTML templates rendered using Flask’s render_template() 
→ HTML file shown when a specific route is visited 
→ list of dependencies our app needs 
→ stores our database(dynamic) 
→ stores stylesheets (static)

app.run(debug=True) starts the Flask development web server while  
app = Flask(__name__) creates an instance of the Flask app and locates resources like 
templates. 
Next, we connected the URL route "/" to the home() function by decorating it 
with @app.route("/") 
introduce HTML templates an then style formatting to the HTML structure using CSS 
create a database for our voting system (file votes.db) is necessary to build a voting 
table default and insert our 4 candidates "Alice", "White Rabbit", "Caterpillar", "Queen of 
Hearts" (text – names) with a vote count set to 0 ( count integer ) by using the sqlite3 

Further we use connect() function to perform 
database operations. The database connection will be no longer in use by calling close() 
method. 
Once the voting system was initialized calling the add_vote(candidate) will connect directly 
the the database and runs an update query to increase the count by 1 for the accessed 
(voted) candidate. Then saves the changes by commit() and close the connection by 
close(). This is how the vote is updated. 
The mechanism for get_results()  fetches all candidate names and their current vote 
counts from the votes table and returns a list of tuples. 

The vot submission form redirects the user to the result page using url_for(‘results’) 
after the valid candidate was selected request.form.get("candidate"). 
Current votes count shows updated vote result by calling the latest vote count 
get_results() and passes the results.html template. 
