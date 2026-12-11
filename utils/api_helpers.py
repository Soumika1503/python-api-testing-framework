
import requests
from utils.logger import logger


def get_request(url):
    logger.info("Sending GET request: %s", url)
    response = requests.get(url, timeout=10)
    logger.info("GET response status: %s", response.status_code)
    return response


def post_request(url, payload):
    logger.info("Sending POST request: %s", url)
    response = requests.post(url, json=payload, timeout=10)
    logger.info("POST response status: %s", response.status_code)
    return response


def put_request(url, payload):
    logger.info("Sending PUT request: %s", url)
    response = requests.put(url, json=payload, timeout=10)
    logger.info("PUT response status: %s", response.status_code)
    return response


def patch_request(url, payload):
    logger.info("Sending PATCH request: %s", url)
    response = requests.patch(url, json=payload, timeout=10)
    logger.info("PATCH response status: %s", response.status_code)
    return response


def delete_request(url):
    logger.info("Sending DELETE request: %s", url)
    response = requests.delete(url, timeout=10)
    logger.info("DELETE response status: %s", response.status_code)
    return response
