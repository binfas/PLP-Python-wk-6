import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # URL
    url = input("Enter the image URL: ").strip()

    # Directory for saving 
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Request image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for bad status codes

        # extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename in URL, generate one
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Full path
        filepath = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f" Image saved successfully as {filepath}")

    except requests.exceptions.MissingSchema:
        print(" Invalid URL format. Please include http:// or https://")

    except requests.exceptions.HTTPError as http_err:
        print(f" HTTP error occurred: {http_err}")

    except requests.exceptions.ConnectionError:
        print(" Connection error. Please check your internet connection.")

    except requests.exceptions.Timeout:
        print(" The request timed out. Try again later.")

    except Exception as e:
        print(f" An unexpected error occurred: {e}")


if __name__ == "__main__":
    fetch_image()
