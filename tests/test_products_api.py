
import requests
import pytest
from utils.logger import logger



from utils.api_helpers import (
    get_request,
    post_request,
    put_request,
    patch_request,
    delete_request
)
@pytest.fixture
def base_url():
    return "https://dummyjson.com"


def test_get_single_product(base_url):
    logger.info("Starting GET product test")

    url = f"{base_url}/products/1"

    
    print("\nSending GET request to backend...")

    response = get_request(url)

    print("Status Code:", response.status_code)
    print("Product Details:", response.json())

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert "title" in data
    assert data["title"] != ""
    assert data["price"] > 0
    assert data["stock"] >= 0
    assert data["category"] == "beauty"
    assert data["availabilityStatus"] == "In Stock"


def test_create_product(base_url):

    url = f"{base_url}/products/add"

    payload = {
        "title": "QA Automation Laptop",
        "price": 1200,
        "category": "electronics"
    }

    print("\nSending POST request to backend...")
    print("Request Body:", payload)

    response = post_request(url,payload)

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.json())

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["price"] == payload["price"]
    assert data["category"] == payload["category"]
    assert "id" in data


def test_update_product(base_url):

    url = f"{base_url}/products/1"

    payload = {
        "title": "Updated QA Laptop",
        "price": 1500,
        "category": "electronics"
    }

    print("\nSending PUT request...")
    print("Updated Product Details:", payload)

    response = put_request(url,payload)

    print("Status Code:", response.status_code)
    print("Response Body:", response.json())

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["price"] == payload["price"]
    assert data["category"] == payload["category"]


def test_update_product_price(base_url):

    url = f"{base_url}/products/1"

    payload = {
        "price": 25
    }

    print("\nSending PATCH request...")
    print("Updated Details:", payload)

    response = patch_request(url,payload)

    print("Status Code:", response.status_code)
    print("Response Body:", response.json())

    assert response.status_code == 200

    data = response.json()

    assert data["price"] == payload["price"]


def test_delete_product(base_url):

    url = f"{base_url}/products/1"

    print("\nSending DELETE request...")

    response = delete_request(url)

    print("Status Code:", response.status_code)
    print("Response Body:", response.json())

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["isDeleted"] == True

def test_get_non_existing_product(base_url):

    url = f"{base_url}/products/999999"

    response = get_request(url)

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.json())

    assert response.status_code == 404



def test_create_product_without_title(base_url):

    url = f"{base_url}/products/add"

    payload = {
        "price": 1200,
        "category": "electronics"
    }

    response = requests.post(url, json=payload, timeout=10)

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.json())

    assert response.status_code == 201
    assert "title" not in payload


def test_create_product_with_negative_price(base_url):

    url = f"{base_url}/products/add"

    payload = {
        "title": "QA Laptop",
        "price": -500,
        "category": "electronics"
    }

    response = requests.post(url, json=payload, timeout=10)

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.json())

    # Observe how DummyJSON handles a negative price
    assert response.status_code == 201
    assert response.json()["price"] == -500

def test_validate_product_response(base_url):

    url = f"{base_url}/products/1"

    response = get_request(url)

    assert response.status_code == 200

    data = response.json()

    # Validate required fields
    required_fields = ["id", "title", "price", "stock", "category"]

    for field in required_fields:
        assert field in data

    # Validate data types
    assert isinstance(data["id"], int)
    assert isinstance(data["title"], str)
    assert isinstance(data["price"], (int, float))
    assert isinstance(data["stock"], int)
    assert isinstance(data["category"], str)

def test_validate_response_headers(base_url):

    url = f"{base_url}/products/1"

    response = get_request(url)

    assert response.status_code == 200

    print("\nResponse Headers:", response.headers)

    assert "Content-Type" in response.headers
    assert "application/json" in response.headers["Content-Type"]


def test_user_login(base_url):

    url = f"{base_url}/user/login"

    payload = {
        "username": "emilys",
        "password": "emilyspass"
    }

    response = requests.post(url, json=payload, timeout=10)

    print("\nStatus Code:", response.status_code)
    print("\nLogin successful. Access token received.")

    assert response.status_code == 200

    data = response.json()

    assert "accessToken" in data
    assert data["accessToken"] != ""

def test_login_with_invalid_password(base_url):

    url = f"{base_url}/user/login"

    payload = {
        "username": "emilys",
        "password": "wrongpassword"
    }

    response = requests.post(url, json=payload, timeout=10)

    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.json())

    assert response.status_code == 400

@pytest.mark.parametrize("product_id", [1, 2, 3])
def test_get_multiple_products(base_url, product_id):

    url = f"{base_url}/products/{product_id}"

    response = get_request(url)

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == product_id