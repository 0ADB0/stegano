## Description

This tool is a Python script that performs "Least Significant Bit" (LSB) steganography. It demonstrates a core concept in digital forensics and data hiding by embedding a secret text message directly into the pixel data of a `.png` image, making it invisible to the naked eye.

This project is not about *encryption* (scrambling a message). It is about **steganography** (hiding the *existence* of a message). This technique is used in cybersecurity for both covert communication and by malware to hide payloads or configuration data within seemingly harmless files.

The script can both **hide** a message (creating a new image) and **extract** a message from a modified image.

## Features

* **LSB (Least Significant Bit) Encoding:** Hides data by modifying only the *last bit* of a pixel's color value (e.g., changing Red `50` (`0011001**0**`) to `51` (`0011001**1**`)). This change is visually imperceptible.
* **Text-to-Binary Conversion:** Includes helper functions to convert `ASCII` text to `0101` binary strings and back.
* **Pillow (PIL) Integration:** Uses the powerful `Pillow` (Python Imaging Library) to open images, manipulate individual pixels (`.load()`), and save the new image.
* **Stop Signal:** Embeds a `STOP` signal at the end of the message. This tells the extraction function when to stop reading, preventing it from reading "garbage" data from the rest of the image.
* **Dual-Function:** A simple menu allows the user to either Hide (`H`) or Extract (`E`).

## How to Use

1.  **Prerequisites:** This tool requires the `Pillow` library.
    ```bash
    pip install Pillow
    ```

2.  **Get an Image:** You need a **`.png`** image to serve as the "carrier" file. (LSB works best on lossless formats like PNG. It will *not* work reliably on lossy formats like JPEG).

3.  **Run the Script (Hiding):**
    ```bash
    python stegano.py
    ```
    * Select `H` (Hide).
    * Enter the path to your original image (e.g., `my_image.png`).
    * Enter your secret message (e.g., `This is a secret`).
    * The script will create a new file (e.g., `hidden_my_image.png`).

4.  **Run the Script (Extracting):**
    ```bash
    python stegano.py
    ```
    * Select `E` (Extract).
    * Enter the path to the *modified* image (e.g., `hidden_my_image.png`).
    * The script will read the LSBs, find the `STOP` signal, and print the hidden message.

## Example Usage

**Hiding:**
--- Image Steganography Tool (LSB) --- Do you want to (H)ide or (E)xtract a message? [H/E]: H Enter the path to the input PNG image: logo.png Enter the secret message to hide: My M5 Vision

[SUCCESS] Message hidden successfully! New image saved as: hidden_logo.png

--- Program Finished ---


**Extracting:**
--- Image Steganography Tool (LSB) --- Do you want to (H)ide or (E)xtract a message? [H/E]: E Enter the path to the image to scan: hidden_logo.png

[!!!] HIDDEN MESSAGE FOUND [!!!] Message: My M5 Vision

--- Program Finished ---