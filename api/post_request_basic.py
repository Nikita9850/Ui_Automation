import requests

def test_create_and_get_booking():

    # -------------------------------
    # ✅ PART 1: POST REQUEST
    # -------------------------------
    url = "https://restful-booker.herokuapp.com/booking"

    payload = {
        "firstname": "Nikita",
        "lastname": "kadu",
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2024-01-01",
            "checkout": "2024-01-05"
        },
        "additionalneeds": "Breakfast"
    }

    response = requests.post(url, json=payload)

    print("Status Code:", response.status_code)
    print("Response JSON:", response.json())
    print("Response Time:", response.elapsed.total_seconds(), "seconds")

    # -------------------------------
    # 🔍 Your existing POST assertions
    # -------------------------------
    assert response.status_code == 200, "Status code not match"

    data = response.json()
    assert "bookingid" in data, "Booking id not found"

    # API speed test
    assert response.elapsed.total_seconds() < 2, "❌ API is too slow"

    booking = data["booking"]

    expected_keys = [
        "firstname", "lastname", "totalprice",
        "depositpaid", "bookingdates", "additionalneeds"
    ]

    print("\nChecking expected keys in booking:")

    for key in expected_keys:
        assert key in booking, f"{key} missing in booking"
        print(f"✔ Key found and assertion passed: {key}")

    # Validate firstname
    assert booking["firstname"] == payload["firstname"], \
        f" firstname mismatch: expected {payload['firstname']}"
    print(f"✔ firstname assertion passed → {booking['firstname']}")

    # Validate lastname
    assert booking["lastname"] == payload["lastname"], \
        f" lastname mismatch: expected {payload['lastname']}"
    print(f"✔ lastname assertion passed → {booking['lastname']}")

    # Store booking ID for GET test
    bookingid = data["bookingid"]
    print(f"\nCreated Booking ID → {bookingid}")

    # -------------------------------
    # ✅ PART 2: GET REQUEST
    # -------------------------------
    get_url = f"https://restful-booker.herokuapp.com/booking/{bookingid}"
    get_response = requests.get(get_url)

    print("\nGET Response Code:", get_response.status_code)
    print("GET Response JSON:", get_response.json())

    # -------------------------------
    # 🔍 GET Assertions
    # -------------------------------
    assert get_response.status_code == 200, "GET booking failed"

    get_data = get_response.json()

    # Validate GET values match POST
    assert get_data["firstname"] == payload["firstname"], "Firstname mismatch in GET"
    assert get_data["lastname"] == payload["lastname"], "Lastname mismatch in GET"
    assert get_data["totalprice"] == payload["totalprice"], "Total price mismatch in GET"
    assert get_data["depositpaid"] == payload["depositpaid"], "Depositp aid mismatch in GET"

    # Validate nested dates
    assert get_data["bookingdates"]["checkin"] == payload["bookingdates"]["checkin"], "Checkin mismatch"
    assert get_data["bookingdates"]["checkout"] == payload["bookingdates"]["checkout"], "Checkout mismatch"

    print("\n✔ All GET request assertions passed successfully!")
    print("\n ALL POST + GET ASSERTIONS PASSED ✔")

# Validate Nagative test case
def test_negative_missing_totalprice():
        url = "https://restful-booker.herokuapp.com/booking"

        payload = {
            "firstname": "Nikita",
            "lastname": "",
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2024-01-01",
                "checkout": "2024-01-02"
            }
        }

        response = requests.post(url, json=payload)

        print("Status Code:", response.status_code)
        print("Response Text:", response.text)

        # API returns 500 for invalid payload (expected behavior)
        assert response.status_code == 500, "❌ Expected 500 error for invalid payload"

        print("✔ Negative scenario passed (server returned 500 for bad payload)")

