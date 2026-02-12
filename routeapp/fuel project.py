import requests
import random
from rest_framework.decorators import api_view
from rest_framework.response import Response

API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6IjlmOWJkOTgzZDU1NjRjMmFiNjQ4MGQzZjBmNzY3Y2MyIiwiaCI6Im11cm11cjY0In0="


# ----------------------------
# Convert City Name to Coordinates
# ----------------------------
def get_coordinates(city_name):

    url = "https://api.openrouteservice.org/geocode/search"

    headers = {
        "Authorization": API_KEY
    }

    params = {
        "text": city_name + ", USA",
        "size": 1
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code != 200:
        return None

    data = response.json()

    try:
        return data["features"][0]["geometry"]["coordinates"]
    except:
        return None


# ----------------------------
# MAIN ROUTE API
# ----------------------------
@api_view(['GET'])
def route_api(request):

    start = request.GET.get('start')
    end = request.GET.get('end')

    if not start or not end:
        return Response({
            "error": "Please provide start and end location"
        })

    start_coords = get_coordinates(start)
    end_coords = get_coordinates(end)

    if not start_coords or not end_coords:
        return Response({
            "error": "Invalid start or end location"
        })

    route_url = "https://api.openrouteservice.org/v2/directions/driving-car"

    headers = {
        "Authorization": API_KEY,
        "Content-Type": "application/json"
    }

    body = {
        "coordinates": [start_coords, end_coords]
    }

    route_response = requests.post(route_url, json=body, headers=headers)

    if route_response.status_code != 200:
        return Response({
            "error": "Directions API failed",
            "details": route_response.text
        })

    route_data = route_response.json()

    if "routes" not in route_data:
        return Response({
            "error": "Directions API did not return routes",
            "details": route_data
        })

    distance_meters = route_data["routes"][0]["summary"]["distance"]
    geometry = route_data["routes"][0]["geometry"]

    distance_miles = distance_meters / 1609

    # ----------------------------
    # VEHICLE CONFIG
    # ----------------------------
    VEHICLE_RANGE = 500
    MILEAGE = 10

    remaining_distance = distance_miles
    current_mile = 0
    fuel_stations = []
    total_cost = 0

    # ----------------------------
    # OPTIMIZED FUEL STOP LOGIC
    # ----------------------------
    while remaining_distance > 0:

        price_per_gallon = round(random.uniform(3.2, 4.5), 2)

        travel_distance = min(VEHICLE_RANGE, remaining_distance)

        gallons_needed = travel_distance / MILEAGE
        segment_cost = gallons_needed * price_per_gallon

        fuel_stations.append({
            "mile_marker": round(current_mile, 2),
            "travel_distance": round(travel_distance, 2),
            "price_per_gallon": price_per_gallon,
            "gallons_filled": round(gallons_needed, 2),
            "segment_cost": round(segment_cost, 2)
        })

        total_cost += segment_cost
        remaining_distance -= travel_distance
        current_mile += travel_distance

    cheapest_station = min(
        fuel_stations,
        key=lambda x: x["price_per_gallon"]
    )

    # ----------------------------
    # FINAL RESPONSE
    # ----------------------------
    return Response({
        "start": start,
        "end": end,
        "total_distance_miles": round(distance_miles, 2),
        "vehicle_range_miles": VEHICLE_RANGE,
        "vehicle_mileage_mpg": MILEAGE,
        "total_fuel_cost_usd": round(total_cost, 2),
        "fuel_stations": fuel_stations,
        "cheapest_station": cheapest_station,
        "route_geometry": geometry
    })
