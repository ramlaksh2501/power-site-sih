from flask import Flask, render_template

app = Flask(__name__)

# Expanded dummy dataset
power_data = [
    {"id": 1, "location": "Station A", "carriers": 4, "consumption": "1200 kWh", "status": "Active"},
    {"id": 2, "location": "Station B", "carriers": 2, "consumption": "800 kWh", "status": "Inactive"},
    {"id": 3, "location": "Station C", "carriers": 5, "consumption": "1600 kWh", "status": "Active"},
    {"id": 4, "location": "Station D", "carriers": 3, "consumption": "950 kWh", "status": "Active"},
    {"id": 5, "location": "Station E", "carriers": 6, "consumption": "2000 kWh", "status": "Inactive"},
    {"id": 6, "location": "Station F", "carriers": 4, "consumption": "1300 kWh", "status": "Active"},
    {"id": 7, "location": "Station G", "carriers": 2, "consumption": "700 kWh", "status": "Active"},
    {"id": 8, "location": "Station H", "carriers": 5, "consumption": "1750 kWh", "status": "Inactive"}
]

@app.route("/")
def home():
    total_stations = len(power_data)
    active_count = sum(1 for s in power_data if s["status"] == "Active")
    inactive_count = total_stations - active_count
    return render_template(
        "home.html",
        total_stations=total_stations,
        active_count=active_count,
        inactive_count=inactive_count
    )

@app.route("/data")
def data():
    return render_template("data.html", power_data=power_data)

if __name__ == "__main__":
    app.run(debug=True)
