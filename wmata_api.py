import json
import requests
from flask import Flask

# API endpoint URL and access key
WMATA_API_KEY = "f4021b4c61ed4270943eb0157a11ed19"
INCIDENTS_URL = "https://api.wmata.com/Incidents.svc/json/ElevatorIncidents"
headers = {"api_key": WMATA_API_KEY, "Accept": "*/*"}

app = Flask(__name__)

# get incidents by machine type (elevators/escalators)
# field is called "UnitType" in WMATA API response
@app.route("/incidents/<unit_type>", methods=["GET"])
def get_incidents(unit_type):

    # create an empty list called 'incidents'
    incidents = []

    # use 'requests' to do a GET request to the WMATA Incidents API
    response = requests.get(INCIDENTS_URL, headers=headers)
    all_incidents = response.json().get("ElevatorIncidents", [])

    # iterate through the JSON response and retrieve all incidents matching 'unit_type'
    for incident in all_incidents:
        if incident.get("UnitType", "").upper() == unit_type.upper():
            machine_object = {
                "StationCode": incident.get("StationCode"),
                "StationName": incident.get("StationName"),
                "UnitName": incident.get("UnitName"),
                "UnitType": incident.get("UnitType"),
            }
            incidents.append(machine_object)

    # return the list of incident dictionaries using json.dumps()
    return json.dumps(incidents)


if __name__ == '__main__':
    app.run(debug=True)

