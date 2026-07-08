
**Unstructured prompt**
Simulate a weather API response for Paris today.

**Output**
```json id="p4r1sWeather"
{
  "location": {
    "city": "Paris",
    "country": "France",
    "latitude": 48.8566,
    "longitude": 2.3522
  },
  "current": {
    "datetime": "2026-02-25T12:00:00+01:00",
    "temperature_c": 9,
    "temperature_f": 48.2,
    "humidity": 72,
    "pressure_hpa": 1015,
    "wind": {
      "speed_kmh": 18,
      "direction": "NE"
    },
    "conditions": "Partly cloudy",
    "icon": "partly_cloudy"
  },
  "forecast": {
    "today": {
      "high_c": 12,
      "low_c": 5,
      "conditions": "Partly cloudy",
      "precipitation_mm": 0.5
    }
  },
  "alerts": []
}
```
**Structured prompt**
Simulate a weather API response for Paris today. Return the following in JSON format [{location: string, temperature: string, condition: string}]

**Output**
```json
[
  {
    "location": "Paris",
    "temperature": "9°C",
    "condition": "Partly cloudy"
  }
]
```

**Unstructured prompt**
Simulate a weather API response for Abuja today.

**Output**
```json
{
  "location": {
    "city": "Abuja",
    "country": "Nigeria",
    "coordinates": {
      "latitude": 9.0765,
      "longitude": 7.3986
    },
    "timezone": "Africa/Lagos"
  },
  "current": {
    "datetime": "2026-02-25T14:00:00+01:00",
    "temperature_c": 31,
    "feels_like_c": 34,
    "humidity": 45,
    "pressure_hpa": 1010,
    "visibility_km": 10,
    "uv_index": 7,
    "wind": {
      "speed_kmh": 12,
      "direction": "SE",
      "gust_kmh": 20
    },
    "condition": {
      "main": "Sunny",
      "description": "Clear sky with sunshine",
      "icon": "01d"
    }
  },
  "forecast": {
    "today": {
      "high_c": 33,
      "low_c": 24,
      "precipitation_chance_percent": 5,
      "precipitation_mm": 0,
      "sunrise": "06:48",
      "sunset": "18:25"
    }
  },
  "air_quality": {
    "aqi": 38,
    "category": "Good"
  },
  "alerts": []
}
```

**Structured prompt**
Simulate a weather API response for Abuja today. Return the following in JSON format [{location: string, temperature: string, condition: string}]

**Output**
```json
[
  {
    "location": "Abuja",
    "temperature": "31°C",
    "condition": "Sunny"
  }
]
```

**Unstructured prompt**
Simulate a weather API response for dubai today.

**Output**
```json id="dxbweather"
{
  "location": {
    "city": "Dubai",
    "country": "United Arab Emirates",
    "coordinates": {
      "latitude": 25.2048,
      "longitude": 55.2708
    },
    "timezone": "Asia/Dubai"
  },
  "current": {
    "datetime": "2026-02-25T14:00:00+04:00",
    "temperature_c": 28,
    "feels_like_c": 30,
    "humidity": 40,
    "pressure_hpa": 1009,
    "visibility_km": 10,
    "uv_index": 8,
    "wind": {
      "speed_kmh": 18,
      "direction": "NW",
      "gust_kmh": 25
    },
    "condition": {
      "main": "Sunny",
      "description": "Clear sky with bright sunshine",
      "icon": "01d"
    }
  },
  "forecast": {
    "today": {
      "high_c": 30,
      "low_c": 21,
      "precipitation_chance_percent": 0,
      "precipitation_mm": 0,
      "sunrise": "06:54",
      "sunset": "18:15"
    }
  },
  "air_quality": {
    "aqi": 45,
    "category": "Good"
  },
  "alerts": []
}
```
**Structured prompt**
Simulate a weather API response for dubai today. Return the following in JSON format [{location: string, temperature: string, condition: string}]

**Output**
```json
[
  {
    "location": "Dubai",
    "temperature": "28°C",
    "condition": "Sunny"
  }
]
```

**Comparison**
- Unstructured prompt result in the full information on the weather of the city, while structured prompts result in just the desired information needed