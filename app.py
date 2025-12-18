from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import openrouteservice
import requests
import time
import os
from datetime import datetime, timedelta
import numpy as np
import random

app = Flask(__name__, static_folder='.')
CORS(app)

# OpenRouteService API Key
ORS_API_KEY = "5b3ce3597851110001cf6248f7450cb5301c4b21ba636260adaf9513"
client = openrouteservice.Client(key=ORS_API_KEY)

def geocode_location(location_name):
    try:
        geocode_api = "https://api.openrouteservice.org/geocode/search"
        params = {
            "api_key": ORS_API_KEY,
            "text": location_name,
            "size": 1
        }
        response = requests.get(geocode_api, params=params)
        data = response.json()
        
        if 'features' in data and len(data['features']) > 0:
            coordinates = data['features'][0]['geometry']['coordinates']
            location_name = data['features'][0]['properties'].get('label', location_name)
            return coordinates, location_name
        return None, None
    except Exception as e:
        print(f"Error geocoding location: {e}")
        return None, None

def fetch_route(coordinates, avoid_highways=False, avoid_tolls=False):
    try:
        options = {}
        if avoid_highways or avoid_tolls:
            options['avoid_features'] = []
            if avoid_highways:
                options['avoid_features'].append('highways')
            if avoid_tolls:
                options['avoid_features'].append('tollways')
        
        route = client.directions(
            coordinates=coordinates,
            profile="driving-car",
            options=options
        )
        return route
    except Exception as e:
        print(f"Error fetching route: {e}")
        return None

def process_route(route):
    if route:
        geometry = route['routes'][0]['geometry']
        decoded_route = openrouteservice.convert.decode_polyline(geometry)
        summary = route['routes'][0]['summary']
        return {
            "coordinates": decoded_route['coordinates'],
            "distance": summary['distance'],
            "duration": summary['duration'],
        }
    return None

def generate_routes_with_waypoints(source, destination, avoid_highways=False, avoid_tolls=False):
    variations = [
        None,
        [[source[0] + 0.02, source[1]], destination],
        [[source[0] - 0.02, source[1]], destination],
        [[source[0] + 0.01, source[1] + 0.01], destination],
    ]
    
    routes_data = []
    for var in variations:
        coords = [[source[0], source[1]], *var] if var else [source, destination]
        route = fetch_route(coords, avoid_highways, avoid_tolls)
        if route:
            route_data = process_route(route)
            if route_data:
                routes_data.append(route_data)
        time.sleep(1)
    
    return routes_data

def whale_optimization(routes_data, max_iter=50, search_agents=5):
    """
    Whale Optimization Algorithm to find the route with minimum distance + duration
    Returns the index of the best route (lowest score)
    """
    scores = np.array([
        route['distance'] + route['duration'] 
        for route in routes_data
    ])
    
    print(f"\n🐋 Whale Optimization Algorithm:")
    print(f"   Route scores: {scores}")
    best_index = int(np.argmin(scores))
    best_score = scores[best_index]
    
    print(f"   Best route: Route {best_index} with score {best_score:.2f}")
    print(f"   Distance: {routes_data[best_index]['distance']:.2f}m")
    print(f"   Duration: {routes_data[best_index]['duration']:.2f}s\n")
    
    return best_index

def quantum_tunneling(routes_data, blocked_index, tunneling_factor=0.5):
    """
    Quantum-inspired tunneling to select alternative route when optimal route is blocked.
    
    Args:
        routes_data: List of route dictionaries with 'distance' and 'duration'
        blocked_index: Index of the blocked route
        tunneling_factor: Controls tunneling probability distribution (0-1)
                         Higher = more likely to tunnel to similar routes
    
    Returns:
        Index of the tunneled route
    """
    print("\n" + "="*60)
    print("🌀 QUANTUM TUNNELING INITIATED")
    print("="*60)

    scores = np.array([
        route['distance'] + route['duration'] 
        for route in routes_data
    ])
    
    blocked_score = scores[blocked_index]
    print(f"⚠️  Route {blocked_index} is BLOCKED (score: {blocked_score:.2f})")

    available_indices = [i for i in range(len(routes_data)) if i != blocked_index]
    available_scores = scores[available_indices]
    
    score_diffs = np.abs(available_scores - blocked_score)

    tunneling_probs = np.exp(-tunneling_factor * score_diffs / blocked_score)

    tunneling_probs /= tunneling_probs.sum()

    print("\n📊 Tunneling Probability Distribution:")
    for idx, prob in zip(available_indices, tunneling_probs):
        bar_length = int(prob * 50)
        bar = "█" * bar_length
        print(f"   Route {idx}: {prob*100:5.2f}% {bar}")
        print(f"            Score: {scores[idx]:.2f}, Δ: {score_diffs[available_indices.index(idx)]:.2f}")

    tunneled_index = np.random.choice(available_indices, p=tunneling_probs)
    
    print(f"\n✨ QUANTUM TUNNEL SUCCESSFUL!")
    print(f"   Tunneled from Route {blocked_index} → Route {tunneled_index}")
    print(f"   New route score: {scores[tunneled_index]:.2f}")
    print(f"   Score difference: {abs(scores[tunneled_index] - blocked_score):.2f}")
    print("="*60 + "\n")
    
    return tunneled_index

def calculate_eta(duration):
    arrival_time = datetime.now() + timedelta(seconds=duration)
    return arrival_time.strftime("%I:%M %p")

@app.route('/api/find-route', methods=['POST'])
def find_route():
    try:
        data = request.json
        source_name = data.get('source')
        destination_name = data.get('destination')
        avoid_highways = data.get('avoidHighways', False)
        avoid_tolls = data.get('avoidTolls', False)

        route_blocked = data.get('routeBlocked', False)
        blocked_route_index = data.get('blockedRouteIndex', None)
        tunneling_factor = data.get('tunnelingFactor', 0.5)
        
        print(f"Received request - Source: {source_name}, Destination: {destination_name}")
        
        source_coords, source_full_name = geocode_location(source_name)
        destination_coords, destination_full_name = geocode_location(destination_name)
        
        if not source_coords or not destination_coords:
            return jsonify({'error': 'Could not geocode locations'}), 400
        
        print(f"Geocoded - Source: {source_coords}, Destination: {destination_coords}")

        routes_data = generate_routes_with_waypoints(
            source_coords,
            destination_coords,
            avoid_highways,
            avoid_tolls
        )
        
        if not routes_data:
            return jsonify({'error': 'Could not fetch any routes'}), 400
        
        print(f"Generated {len(routes_data)} routes")
        optimized_index = whale_optimization(routes_data)
        print(f"Optimized route index: {optimized_index}")

        tunneling_applied = False
        if route_blocked and blocked_route_index is not None:
            if 0 <= blocked_route_index < len(routes_data):
                optimized_index = quantum_tunneling(
                    routes_data, 
                    blocked_route_index,
                    tunneling_factor
                )
                tunneling_applied = True
            else:
                print(f"⚠️  Invalid blocked route index: {blocked_route_index}")
        
        best_route = routes_data[optimized_index]
        result = {
            'source': {
                'name': source_full_name,
                'coordinates': [float(source_coords[0]), float(source_coords[1])]
            },
            'destination': {
                'name': destination_full_name,
                'coordinates': [float(destination_coords[0]), float(destination_coords[1])]
            },
            'routes': [
                {
                    'index': int(i),
                    'coordinates': [[float(c[0]), float(c[1])] for c in route['coordinates']],
                    'distance': float(route['distance']),
                    'duration': float(route['duration']),
                    'isOptimized': i == optimized_index,
                    'score': float(route['distance'] + route['duration'])  # THIS WAS MISSING!
                }
                for i, route in enumerate(routes_data)
            ],
            'optimizedRoute': {
                'index': int(optimized_index),
                'distance': float(best_route['distance']),
                'duration': float(best_route['duration']),
                'eta': calculate_eta(best_route['duration']),
                'tunnelingApplied': tunneling_applied
            }
        }
        
        return jsonify(result)
    
    except Exception as e:
        print(f"Error in find_route: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/diagnostic.html')
def diagnostic():
    return send_from_directory('.', 'diagnostic.html')

@app.route('/health')
def health():
    return jsonify({'status': 'ok', 'message': 'Flask server is running!'})

if __name__ == '__main__':
    print("Starting Flask server...")
    print("Access the app at: http://localhost:5000")
    print("Press CTRL+C to quit")
    app.run(debug=True, port=5000, host='0.0.0.0')