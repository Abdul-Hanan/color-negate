# color-negate

Generates a test image, inverts its colors, and saves both side-by-side.

## How to Run

1.  **Install dependencies:**
    Ensure you have `pip` installed. Then run:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Execute the script:**
    ```bash
    python main.py
    ```

This will perform the following actions:
*   Generate a full-color synthetic image internally.
*   Apply a full color inversion (negative effect) to the generated image.
*   Combine both the original and the inverted image side-by-side.
*   Save the final combined image to a file named `output_side_by_side.png` in the same directory.

The script is designed to run non-interactively without any graphical display or user input, making it suitable for headless environments.