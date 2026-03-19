# 🌐 Fun IP Lookup Tool

A simple and interactive web-based IP lookup tool that displays detailed information about any IP address, including location, ISP, timezone, and a live map view.

## ✨ Features

* 🔍 Lookup any IPv4/IPv6 address
* 🌍 Displays country, region, and city
* 🏢 Shows ISP and organization details
* 🕒 Timezone information
* 🛡️ Detects VPN / proxy usage
* 🗺️ Interactive map using Leaflet.js
* 🎌 Country flag emoji display
* ⚡ Fast and clean UI

## 📸 Preview

```
User enters IP → Click Search → View detailed info + map
```

## 🛠️ Technologies Used

* HTML5
* CSS3
* JavaScript (Vanilla)
* Leaflet.js (for maps)
* OpenStreetMap tiles

## 🚀 How It Works

1. User enters an IP address
2. Form sends a `POST` request to `/ip_lookup`
3. Backend processes the IP and returns JSON data
4. Frontend dynamically displays:

   * IP details
   * Location info
   * Map with marker

## 📦 Project Structure

```
project/
│── index.html
│── README.md
```

## 🔌 API Response Format (Expected)

Your backend should return a JSON like:

```json
{
  "success": true,
  "ip": "8.8.8.8",
  "type": "IPv4",
  "country": "United States",
  "country_code": "US",
  "region": "California",
  "city": "Mountain View",
  "postal": "94035",
  "latitude": 37.386,
  "longitude": -122.0838,
  "flag": { "emoji": "🇺🇸" },
  "connection": {
    "isp": "Google LLC",
    "org": "Google Public DNS"
  },
  "timezone": {
    "abbr": "PDT",
    "id": "America/Los_Angeles"
  },
  "security": {
    "vpn": false
  }
}
```

## ⚙️ Setup Instructions

1. Clone or download this project
2. Open `index.html` in a browser
3. Make sure you have a backend endpoint:

```
POST /ip_lookup
```

4. The backend must return JSON in the expected format

## 🧠 Backend Ideas

You can implement the backend using:

* Node.js (Express)
* Python (Flask / FastAPI)
* PHP
* Any language that can call an IP geolocation API

Popular APIs:

* ipapi
* ipgeolocation
* ipstack

## 📍 Map Integration

* Uses Leaflet.js
* Powered by OpenStreetMap
* Automatically updates marker based on IP coordinates

## ⚠️ Notes

* Requires internet connection for map tiles
* Backend is required (this is frontend-only UI)
* Accuracy depends on IP geolocation provider

## 💡 Future Improvements

* Save search history
* Dark mode 🌙
* Auto-detect user's IP
* Copy/share results
* Mobile UI improvements

## 📄 License

This project is free to use and modify.
