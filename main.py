import json, unittest, datetime

# Load the JSON data files
try:
    with open("./data-1.json","r") as f:
        jsonData1 = json.load(f)
    with open("./data-2.json","r") as f:
        jsonData2 = json.load(f)
    with open("./data-result.json","r") as f:
        jsonExpectedResult = json.load(f)
except FileNotFoundError:
    print("Error: JSON files missing. Make sure data-1.json, data-2.json, and data-result.json are uploaded.")

# --- Format 1 Conversion ---
def convertFromFormat1(jsonObject):
    # Split the location string into individual parts
    locationParts = jsonObject["location"].split("/")
    
    # Map Format 1 keys to the unified structure
    return {
        'deviceID': jsonObject['deviceID'],
        'deviceType': jsonObject['deviceType'],
        'timestamp': jsonObject['timestamp'],
        'location': {
            'country': locationParts[0],
            'city': locationParts[1],
            'area': locationParts[2],
            'factory': locationParts[3],
            'section': locationParts[4]
        },
        'data': {
            'status': jsonObject['operationStatus'],
            'temperature': jsonObject['temp']
        }
    }

# --- Format 2 Conversion ---
def convertFromFormat2(jsonObject):
    # Convert ISO 8601 timestamp string to milliseconds since epoch
    dt_str = jsonObject['timestamp'].replace('Z', '+00:00')
    dt_obj = datetime.datetime.fromisoformat(dt_str)
    timestamp_ms = int(dt_obj.timestamp() * 1000)

    # Map Format 2 nested keys to the unified structure
    return {
        'deviceID': jsonObject['device']['id'],
        'deviceType': jsonObject['device']['type'],
        'timestamp': timestamp_ms,
        'location': {
            'country': jsonObject['country'],
            'city': jsonObject['city'],
            'area': jsonObject['area'],
            'factory': jsonObject['factory'],
            'section': jsonObject['section']
        },
        'data': {
            'status': jsonObject['data']['status'],
            'temperature': jsonObject['data']['temperature']
        }
    }

def main(jsonObject):
    # Determine which conversion function to use based on the presence of the 'device' key
    if jsonObject.get('device') is None:
        return convertFromFormat1(jsonObject)
    else:
        return convertFromFormat2(jsonObject)

# --- Automated Unit Tests ---
class TestSolution(unittest.TestCase):
    def test_sanity(self):
        # Sanity check to ensure expected result loads correctly
        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(result, jsonExpectedResult)

    def test_dataType1(self):
        # Test conversion from Format 1
        result = main(jsonData1)
        self.assertEqual(result, jsonExpectedResult, 'Format 1 conversion failed')

    def test_dataType2(self):
        # Test conversion from Format 2
        result = main(jsonData2)
        self.assertEqual(result, jsonExpectedResult, 'Format 2 conversion failed')

if __name__ == '__main__':
    # Execute the unit tests
    unittest.main()