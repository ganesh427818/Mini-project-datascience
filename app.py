from flask import Flask, request, render_template

app = Flask(__name__)

def calculate_bill_amount(units):
    if units <= 100:
        bill_amount = units * 1.50
    elif units <= 500:
        bill_amount = (100 * 1.50) + ((units - 100) * 4.00)
    else:
        bill_amount = (100 * 1.50) + (400 * 4.00) + ((units - 500) * 7.00)
    bill_amount += 50  # Fixed charge
    return bill_amount

def predict_consumption(appliances, people, prev_units):
    return (appliances * 0.5) + (people * 20) + (prev_units * 0.8)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction_units = None
    bill_amount = None
    appliances_input = 0
    people_input = 0
    error = None

    if request.method == "POST":
        try:
            year = int(request.form["Year"])
            month = int(request.form["Month"])
            appliances_val = float(request.form["appliances"])
            people_val = float(request.form["people"])
            prev_units_val = float(request.form["prev_units"])

            if not 1 <= month <= 12:
                raise ValueError("Month must be between 1 and 12.")
            if appliances_val < 0 or people_val < 1 or prev_units_val < 0:
                raise ValueError("Enter valid positive values.")

            appliances_input = appliances_val
            people_input = people_val

            predicted_units = predict_consumption(
                appliances_val, people_val, prev_units_val
            )
            calculated_bill = calculate_bill_amount(predicted_units)

            prediction_units = f"{predicted_units:.2f} Units"
            bill_amount = f"₹{calculated_bill:.2f}"

        except (ValueError, KeyError) as e:
            error = str(e) or "Please enter valid values."

    return render_template(
        "index.html",
        prediction=prediction_units,
        bill=bill_amount,
        appliance_val=appliances_input,
        people_val=people_input,
        error=error
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
