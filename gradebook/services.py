import logging
import requests
from requests.exceptions import HTTPError, ConnectionError, Timeout, RequestException


def fetch(trainee_id: int) -> dict | None:

    url = f"https://jsonplaceholder.typicode.com/users/{trainee_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        return data

    except Timeout:
        logging.warning("API request timed out")

    except ConnectionError:
        logging.warning("Unable to connect to the API")

    except HTTPError as error:
        logging.warning("API returned an HTTP error: %s", error)

    except RequestException as error:
        logging.warning("API request failed: %s", error)

    return None
