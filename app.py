from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = []

@app.route('/')
def index():
    return render_template('index.html', students=students)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        course = request.form['course']
        students.append((name, age, course))
        return redirect('/')
    return render_template('add.html')

@app.route('/delete/<int:index>')
def delete(index):
    students.pop(index)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
