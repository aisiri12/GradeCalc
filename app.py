
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None

    if request.method == "POST":
        try:
            marks = [
                int(request.form[f"subject{i}"])
                for i in range(1, 6)
            ]

            if any(mark < 0 or mark > 100 for mark in marks):
                error = "Marks should be between 0 and 100."
            else:
                total = sum(marks)
                percentage = total / 5

                if percentage >= 90:
                    grade = "A+"
                elif percentage >= 80:
                    grade = "A"
                elif percentage >= 70:
                    grade = "B"
                elif percentage >= 60:
                    grade = "C"
                elif percentage >= 40:
                    grade = "D"
                else:
                    grade = "F"

                status = "PASS" if percentage >= 40 else "FAIL"

                result = {
                    "total": total,
                    "percentage": percentage,
                    "grade": grade,
                    "status": status
                }

        except (ValueError, KeyError):
            error = "Please enter valid marks for all subjects."

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)