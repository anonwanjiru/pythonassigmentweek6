import requests
import os
import hashlib
from urllib.parse import urlparse

def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    return filename if filename else "downloaded_image.jpg"

def is_image(headers):
    content_type = headers.get("Content-Type", "")
    return content_type.startswith("image/")

def get_image_hash(content):
    return hashlib.md5(content).hexdigest()

def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web")
    print("‘A person is a person through other persons.’\n")

    # Get multiple URLs from user
    urls_input = input("Enter image URLs separated by commas:\n> ")
    urls = [url.strip() for url in urls_input.split(",") if url.strip()]

    if not urls:
        print("⚠️ No valid URLs provided. Exiting.")
        return

    # Create the directory if it doesn't exist
    directory = "Fetched_Images"
    os.makedirs(directory, exist_ok=True)

    # Track hashes to avoid duplicates
    downloaded_hashes = set()

    for url in urls:
        print(f"\n🔗 Attempting to fetch: {url}")
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            # Check for valid image content
            if not is_image(response.headers):
                print("❌ Skipped: Content is not an image.")
                continue

            content = response.content
            content_hash = get_image_hash(content)

            if content_hash in downloaded_hashes:
                print("⚠️ Duplicate image detected. Skipping download.")
                continue

            # Extract or generate filename
            filename = get_filename_from_url(url)
            filepath = os.path.join(directory, filename)

            # Prevent filename collisions (if different image, same name)
            if os.path.exists(filepath):
                name, ext = os.path.splitext(filename)
                filepath = os.path.join(directory, f"{name}_{content_hash[:6]}{ext}")

            # Save the image in binary mode
            with open(filepath, "wb") as f:
                f.write(content)

            downloaded_hashes.add(content_hash)

            print(f"✅ Image saved to: {filepath}")
            print("🤝 Connection strengthened. Community enriched.")

        except requests.exceptions.RequestException as e:
            print(f"❌ Request failed: {e}")
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
