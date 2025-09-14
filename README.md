# Ubuntu Image Fetcher

---

## Usage

1. Clone or download this repository.
2. Run the script:

```bash
python fetch_images.py
```

3. When prompted, enter one or more image URLs separated by commas:

```
Enter image URLs separated by commas:
https://example.com/image1.jpg, https://another.com/image2.png
```

4. The program will process each URL, download valid images, skip duplicates, and provide feedback on each operation.

---

## Code Overview

The script performs the following steps:

- Prompts user for multiple URLs.
- Creates a directory `Fetched_Images` if it doesn't exist.
- Validates each URL's response headers to ensure it's an image.
- Checks content size limits (default max size: 5MB).
- Computes MD5 hashes to detect and avoid duplicate images.
- Downloads and saves valid, unique images.
- Handles network errors gracefully.

---

## Notes & Precautions

- The program only downloads images with MIME types starting with `image/`.
- Files larger than 5MB are skipped to conserve resources.
- Duplicate images are detected via hash comparison.
- Requests include a `User-Agent` header to identify the client.
- Always ensure you have permission to download images from websites.

---

## License

This project is for educational and community-minded purposes, inspired by Ubuntu principles of community and respect.

---

## Contact

For questions or feedback, please contact [Your Name or Contact Info].

```

Feel free to customize the contact info or any other sections to suit your needs!
```
