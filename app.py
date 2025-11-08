# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
from models import init_db, add_result, get_all_results, get_results_by_roll, update_result, delete_result

app = Flask(__name__)
app.secret_key = 'dev-secret'  # for flash messages; change in real apps

# Initialize DB (this will create table if not present)
init_db()

@app.route('/')
def index():
    """
    Home page: show latest results (all rows).
    """
    rows = get_all_results()
    return render_template('index.html', rows=rows)

@app.route('/add', methods=['GET', 'POST'])
def add():
    """
    Add result form. On POST save to DB and redirect to home.
    """
    if request.method == 'POST':
        student_name = request.form['student_name']
        roll_no = request.form['roll_no']
        subject = request.form['subject']
        marks = int(request.form['marks'])
        max_marks = int(request.form.get('max_marks', 100))
        add_result(student_name, roll_no, subject, marks, max_marks)
        flash('Result added successfully.')
        return redirect(url_for('index'))
    return render_template('add_result.html')

@app.route('/student/<roll_no>')
def student(roll_no):
    """
    Show all subjects for a single student and simple analysis:
    total, percent, grade.
    """
    rows = get_results_by_roll(roll_no)
    if not rows:
        flash('No results found for roll number: ' + roll_no)
        return redirect(url_for('index'))

    # compute totals
    total_marks = sum(row['marks'] for row in rows)
    total_max = sum(row['max_marks'] for row in rows)
    percent = (total_marks / total_max) * 100 if total_max else 0

    # simple grade mapping
    if percent >= 75:
        grade = 'A'
    elif percent >= 60:
        grade = 'B'
    elif percent >= 40:
        grade = 'C'
    else:
        grade = 'F'

    return render_template('view_result.html', rows=rows, total_marks=total_marks,
                           total_max=total_max, percent=percent, grade=grade, roll_no=roll_no)

@app.route('/edit/<int:result_id>', methods=['GET', 'POST'])
def edit(result_id):
    """
    Edit marks for a single row.
    """
    # fetch the row (simple way: fetch all and filter)
    rows = get_all_results()
    row = next((r for r in rows if r['id'] == result_id), None)
    if not row:
        flash('Result not found.')
        return redirect(url_for('index'))

    if request.method == 'POST':
        marks = int(request.form['marks'])
        max_marks = int(request.form.get('max_marks', row['max_marks']))
        update_result(result_id, marks, max_marks)
        flash('Updated successfully.')
        return redirect(url_for('index'))

    return render_template('edit_result.html', row=row)

@app.route('/delete/<int:result_id>', methods=['POST'])
def delete(result_id):
    """
    Delete a result row (POST).
    """
    delete_result(result_id)
    flash('Deleted.')
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Run dev server. Use `python app.py` in cmd to start.
    app.run(debug=True, host='127.0.0.1', port=5000)
