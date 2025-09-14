import requests
import os
import hashlib
from urllib.parse import urlparse

def get_user_input():
    """
    Prompt user to input multiple URLs separated by commas.
    Returns a list of URLs.
    """
    urls = input("Enter image URLs separated by commas:\n").split(',')
    return [url.strip() for url in urls if url.strip()]

def is_valid_image_response(response):
    """
    Check if the response has a valid image content type and acceptable size.
    """
    content_type = response.headers.get('Content-Type', '')
    content_length = response.headers.get('Content-Length')
    
    # Basic check for image MIME types
    if not content_type.startswith('image/'):
        print("Warning: The URL does not point to an image.")
        return False
    
    # Optional: set a maximum size limit (e.g., 5MB)
    max_size = 5 * 1024 * 1024  # 5MB
    if content_length:
        size = int(content_length)
        if size > max_size:
            print(f"Warning: Image size ({size} bytes) exceeds the limit.")
            return False
    return True

def get_filename(parsed_url):
    """
    Generate a filename from URL or fallback.
    """
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def get_image_hash(content):
    """
    Generate an MD5 hash of the image content for duplicate detection.
    """
    hasher = hashlib.md5()
    hasher.update(content)
    return hasher.hexdigest()

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Create directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)
    
    # Store hashes to prevent duplicates
    hashes = set()
    
    urls = get_user_input()
    for url in urls:
        print(f"\nProcessing URL: {url}")
        try:
            response = requests.get(url, timeout=10, headers={'User-Agent': 'UbuntuImageFetcher/1.0'})
            response.raise_for_status()
            
            # Check headers to validate content
            if not is_valid_image_response(response):
                print("Skipping this URL due to invalid content type or size.")
                continue
            
            parsed_url = urlparse(url)
            filename = get_filename(parsed_url)
            filepath = os.path.join(save_dir, filename)
            
            # Check for duplicates
            image_hash = get_image_hash(response.content)
            if image_hash in hashes:
                print("Duplicate image detected. Skipping download.")
                continue
            hashes.add(image_hash)
            
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(response.content)
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
            print("Connection strengthened. Community enriched.")
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error: {e}")
        except Exception as e:
            print(f"✗ An error occurred: {e}")

if __name__ == "__main__":
    main()