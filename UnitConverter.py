from flask import Flask, request, redirect, session, render_template, url_for
import pint     #Library to convert units   

ureg = pint.UnitRegistry()

# ---------------------------------------------------------------------------
#               TEMPERATURE CONVERT FUNCTIONS
# Function convert Celsius degree to Farhenherit degree
def Temp_converter(temperature: float, unit_from, unit_to):
    # Check measure unit correctly
    temperature_unit = ["°C", "°F", "K", "degC", "degF", "kelvin"]
    if unit_from not in temperature_unit and unit_to not in temperature_unit:
        print(f"Error: Temperature unit not right. Please choose in: {', '.join(temperature_unit)}")
        return

    # Correct unit received
    unit_from = "degC" if unit_from in ("°C", "degC") else ("degF" if unit_from in ("°F", "degF") else "kelvin")
    unit_to = "degC" if unit_to in ("°C", "degC") else ("degF" if unit_to in ("°F", "degF") else "kelvin")

    temp = ureg.Quantity(temperature, unit_from)
    return round(temp.to(unit_to).magnitude, 2)

# ---------------------------------------------------------------------------
#               LENGTH CONVERT FUNCTIONS
# Function convert millimeter, centimeter, meter, kilometer, inch, foot, yard, mile
def lengthConverter(measure: float, source, dest):
    length_measure = ["mm", "cm", "dm", "m", "km", "inch", "foot", "yard", "mile"]
    metric_system = ["mm", "cm", "dm", "m", "km"]
    imperial_system = ["inch", "foot", "yard", "mile"]

    #Check source and destination measurment
    if source not in length_measure or dest not in length_measure:
        print(f"Error: measurment not right. Please choose in: {', '.join(length_measure)}")
        return
    temp = ureg.Quantity(measure, source)
    return round(temp.to(dest).magnitude, 2)

# ---------------------------------------------------------------------------
#               WEIGHT CONVERT FUNCTIONS
# Function convert milligram, gram, kilogram, tone, ounce, pound
def weightConverter(weight: float, unit_from, unit_to):
    weight_unit = ["tonne", "tone", "kg", "g", "mg", "lb", "oz", "milligram", "gram", "kilogram", "tone", "ounce", "pound"]

    # Correct unit
    if unit_from == "tone":
        unit_from = "tonne"

    if unit_to == "tone":
            unit_to = "tonne"

    # Check error condition
    if unit_from not in weight_unit or unit_to not in weight_unit:
        print(f"Error: Weight unit not right. Please choose in: {', '.join(weight_unit)}")
        return

    temp = ureg.Quantity(weight, unit_from)
    return round(temp.to(unit_to).magnitude, 2)


# ---------------------------------------------------------------------------
#               WEB PROCESSING FUNCTIONS
# Function to process root web

app = Flask(__name__)
app.secret_key = "JQKA!"

@app.route("/", methods=["POST", "GET"])
def home():
    category= "home" 
    if request.method == "POST":
        length = request.form.get("length")
        unit_from = request.form.get("unit_from")
        unit_to = request.form.get("unit_to")
        
        try:
            if length != None and unit_from != unit_to:

                # Correct unit
                if unit_from == "ft":
                    unit_from = "foot"
                if unit_to == "ft":
                    unit_to = "foot"

                converted_unit = lengthConverter(float(length), unit_from, unit_to)

                # Chang unit to display
                if unit_from == "foot":
                    unit_from = "ft"
                if unit_to == "foot":
                    unit_to = "ft"

                session['response'] = {
                    "value_to": length,
                    "converted_unit": converted_unit,
                    "unit_from": unit_from,
                    "unit_to": unit_to,
                    "category": category,
                    "msg": "Success"
                }
               
            else:
                session['response'] = {
                    "value_to": None,
                    "converted_unit": None,
                    "unit_from": None,
                    "unit_to": None,
                    "category": category,
                    "msg": "Fail! Length input is emty!"
                }

        except ValueError: 
            session['response'] = {
                "value_to": None,
                "converted_unit": None,
                "unit_from": None,
                "unit_to": None,
                "category": category,
                "msg": "Error: Section fail! Please try again!"
            }
        
        return redirect(url_for("result_display"))
    return render_template("index.jinja2", active="home")

# Proccessing for route weight
@app.route("/weight", methods=["POST", "GET"])
def weight():
    category= "weight"

    # Get data from client
    if request.method == "POST":
        weight = request.form.get('weight')
        unit_from = request.form.get('unit_from')
        unit_to = request.form.get('unit_to')

        try:
            if weight != None and unit_from != unit_to:
                converted_unit = weightConverter(weight, unit_from, unit_to)
                session['response'] = {
                        "value_to": weight,
                        "converted_unit": converted_unit,
                        "unit_from": unit_from,
                        "unit_to": unit_to,
                        "category": category,
                        "msg": "Success"
                    }
            else:
                session['response'] = {
                        "value_to": None,
                        "converted_unit": None,
                        "unit_from": None,
                        "unit_to": None,
                        "category": category,
                        "msg": "Fail! Weight input is emty!"
                    }

        except ValueError: 
                session['response'] = {
                    "value_to": None,
                    "converted_unit": None,
                    "unit_from": None,
                    "unit_to": None,
                    "category": category,
                    "msg": "Error: Section fail! Please try again!"
                }

        return redirect(url_for("result_display"))
    return render_template("weigth.jinja2", active="weight")

@app.route("/temperature", methods=["POST", "GET"])
def temperature():
    category = "temperature"

    if request.method == "POST":

        # Get data from client
        temperature = request.form.get("temperature")
        unit_from = request.form.get("unit_from")
        unit_to = request.form.get("unit_to")

        try:
            if temperature != None and unit_from != unit_to:
                converted_unit = Temp_converter(temperature, unit_from, unit_to)

                session['response'] = {
                        "value_to": temperature,
                        "converted_unit": converted_unit,
                        "unit_from": unit_from,
                        "unit_to": unit_to,
                        "category": category,
                        "msg": "Success"
                    }
            else:
                session['response'] = {
                        "value_to": None,
                        "converted_unit": None,
                        "unit_from": None,
                        "unit_to": None,
                        "category": category,
                        "msg": "Fail! Length is emty!"
                    }
            

        except ValueError:
                session['response'] = {
                        "value_to": None,
                        "converted_unit": None,
                        "unit_from": None,
                        "unit_to": None,
                        "category": category,
                        "msg": "Error: Section fail! Please try again!"
                    }

        return redirect(url_for("result_display"))
    return render_template("temperature.jinja2", active="temperature")

@app.route("/result", methods=["GET"])
def result_display():
    res = session.get("response")
    active_tab = res.get("category") if res else None
    return render_template("result_display.jinja2", result=res, active=active_tab)

def main():
    app.run(debug=True)



if __name__ == '__main__':
    main()