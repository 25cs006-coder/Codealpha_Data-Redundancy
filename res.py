from flask import Flask, render_template, request, redirect

app = Flask(__name__)
data_storage = []  # Temporary in-memory data

@app.route('/')
def index():
    return render_template('index.html', data=data_storage, message="Enter some data")

@app.route('/submit', methods=['POST'])
def submit_data():
    data_input = request.form['data_input']
    if data_input not in data_storage:
        data_storage.append(data_input)
        message = "Data submitted successfully!"
    else:
        message = "Duplicate data detected!"
    return render_template('index.html', data=data_storage, message=message)

# 👇 Add this route to clear data when refresh button is clicked
@app.route('/clear', methods=['POST'])
def clear_data():
    data_storage.clear()
    return redirect('/')  # Redirect back to the main page

if __name__ == '__main__':
    app.run(debug=True)
