import unittest

from transform import transform_weather

class TestTransform(unittest.TestCase):

    def test_weather_transformation(self):

        raw_data = {
            "current": {
                "temperature_2m": 27.6,
                "relative_humidity_2m":37,
                "wind_speed_10m": 7.8,
                "time":"2026-12-10T13:00"
            }
        }

        result = transform_weather(
            raw_data, "Hyderabad"
        )

        self.assertEqual(result["city"],"Hyderabad")
        self.assertEqual(result["temperature"],27.6)
        self.assertEqual(result["humidity"],37)
        self.assertEqual(result["wind_speed"],7.8)

        self.assertEqual(
            result["recorded_at"],
            "2026-12-10T13:00Z"
        )

if __name__ == "__main__":
    unittest.main()       