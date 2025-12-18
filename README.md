# 🌀 Quantum Route Optimizer with Tunneling

A sophisticated route optimization application that combines the **Whale Optimization Algorithm** with **Quantum Tunneling** concepts to find optimal routes between locations. This project features a modern web interface built with React and Leaflet maps, powered by a Flask backend.

## 📋 Features

- **Whale Optimization Algorithm**: Advanced metaheuristic algorithm for finding optimal routes
- **Quantum Tunneling**: Simulates quantum tunneling to bypass blocked routes and find alternative solutions
- **Interactive Maps**: Real-time visualization of routes using Leaflet.js
- **Route Preferences**: 
  - Avoid highways option
  - Avoid toll roads option
- **Quantum Tunneling Factor**: Adjustable parameter to control route exploration behavior
- **Multiple Route Suggestions**: Get several alternative routes with different characteristics
- **Route Blocking**: Simulate blocked routes and trigger quantum tunneling to find alternatives
- **Debug Console**: Real-time logging of all operations for troubleshooting

## 🛠️ Tech Stack

### Backend
- **Flask**: Python web framework
- **OpenRouteService**: Open-source routing API
- **NumPy**: Numerical computing for optimization algorithms
- **Flask-CORS**: Cross-Origin Resource Sharing support

### Frontend
- **React 18**: UI library
- **Babel**: JavaScript transpiler
- **Leaflet.js**: Interactive map library
- **OpenStreetMap**: Map tile provider

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- npm (optional, for local development)

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/QAEWO.git
   cd QAEWO
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Running the Application

1. **Start the Flask server**
   ```bash
   python app.py
   ```
   The server will run on `http://localhost:5000`

2. **Open your browser**
   Navigate to `http://localhost:5000` to access the web interface

3. **Test the server health**
   Check `http://localhost:5000/health` to verify the server is running

## 💡 How It Works

### Whale Optimization Algorithm
The Whale Optimization Algorithm (WOA) is inspired by the hunting behavior of humpback whales. It uses a population-based search strategy to find the optimal route by:
- Exploring different route variations
- Evaluating each route based on distance and duration
- Iteratively improving the solution

### Quantum Tunneling
When a route is blocked, the quantum tunneling feature:
- Calculates tunneling probability distributions
- Explores alternative routes that would otherwise be missed by classical algorithms
- Uses the tunneling factor to control exploration vs. exploitation trade-off

## 🎯 Usage

1. **Enter Source and Destination**
   - Type location names (e.g., "Pondicherry", "Auroville")
   - The app will geocode these locations automatically

2. **Configure Route Preferences**
   - Check "Avoid Highways" to exclude highway routes
   - Check "Avoid Toll Roads" to exclude toll roads

3. **Adjust Quantum Tunneling Factor**
   - Lower values (0.1): Explore more diverse alternatives
   - Higher values (1.0): Prefer routes similar to previously found ones

4. **Find Routes**
   - Click "Find Optimized Route" to start the optimization
   - View results on the interactive map

5. **Block Routes and Tunnel**
   - Click "Block Route" on any route to simulate a blockage
   - The system will use quantum tunneling to find alternative routes

## 📊 Results Display

- **Route Information**: Source and destination coordinates
- **Available Routes**: Detailed table showing distance, duration, and algorithm status
- **Interactive Map**: Visualization of all routes with color coding:
  - 🔵 Blue: Alternative routes
  - 🟢 Green: Alternative routes
  - 🟣 Purple: Alternative routes
  - 🟠 Orange: Alternative routes
  - 🔴 Red: Optimized route (before tunneling)
  - 🔵 Blue: Optimized route (after tunneling)
  - ⚫ Gray: Blocked routes

## 🔧 API Endpoints

### POST `/api/find-route`
Find optimized routes between two locations

**Request Body:**
```json
{
  "source": "Pondicherry",
  "destination": "Auroville",
  "avoidHighways": false,
  "avoidTolls": false,
  "tunnelingFactor": 0.5,
  "routeBlocked": false,
  "blockedRouteIndex": -1
}
```

**Response:**
```json
{
  "source": {
    "name": "Pondicherry",
    "coordinates": [79.8355, 12.0047]
  },
  "destination": {
    "name": "Auroville",
    "coordinates": [79.8073, 12.0246]
  },
  "routes": [
    {
      "coordinates": [[79.8355, 12.0047], ...],
      "distance": 12500,
      "duration": 750,
      "isOptimized": false
    }
  ],
  "optimizedRoute": {
    "index": 0,
    "score": 13250
  }
}
```

### GET `/health`
Check if the server is running

**Response:**
```json
{
  "status": "healthy"
}
```

## 📝 Requirements

See [requirements.txt](requirements.txt) for complete dependencies:
- Flask 3.0.0
- flask-cors
- openrouteservice 2.3.3
- requests 2.31.0
- numpy 1.26.2

## 🔑 API Keys

This project uses the OpenRouteService API. The API key is embedded in the code:
```
5b3ce3597851110001cf6248f7450cb5301c4b21ba636260adaf9513
```

For production use, consider:
- Using environment variables for the API key
- Registering your own API key at [openrouteservice.org](https://openrouteservice.org)

## 🐛 Troubleshooting

### Server not responding
- Ensure Flask is running: `python app.py`
- Check that port 5000 is not in use
- Verify no firewall is blocking localhost connections

### "Unable to connect to server" error
- Check Flask console for error messages
- Verify the server is listening on `http://localhost:5000`
- Try the health check endpoint: `http://localhost:5000/health`

### Routes not loading
- Verify internet connection for map tiles and geocoding
- Check OpenRouteService API availability
- Review debug console for error messages

### CORS errors
- Ensure Flask-CORS is installed: `pip install flask-cors`
- Check that Flask app has CORS enabled

## 📚 Project Structure

```
QAEWO/
├── app.py                 # Flask backend application
├── index.html            # React frontend application
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🌟 Algorithm References

- **Whale Optimization Algorithm**: Mirjalili, S., & Lewis, A. (2016). The Whale Optimization Algorithm. Advances in Engineering Software, 95, 51-67.
- **Quantum Tunneling**: Inspired by quantum mechanics concepts applied to route optimization

## 👨‍💻 Author

Created as a demonstration of advanced optimization algorithms combined with quantum computing concepts applied to real-world routing problems.

## 📞 Support

For issues and questions, please open an issue on GitHub or contact the maintainers.

---

**Note**: This application requires internet connectivity for:
- OpenStreetMap tiles (maps visualization)
- OpenRouteService API (route calculation)
- Geocoding services (location lookup)
