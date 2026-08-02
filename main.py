import cv2
import numpy as np

def generate_test_image(width=600, height=400) -> np.ndarray:
    """
    Generates a synthetic test image with various colors for inversion demonstration.
    """
    img = np.zeros((height, width, 3), dtype=np.uint8)

    # Top half red, bottom half green
    img[:height//2, :, 2] = 255  # Red channel for top half (BGR format)
    img[height//2:, :, 1] = 255  # Green channel for bottom half

    # Draw a blue rectangle in the center
    center_x, center_y = width // 2, height // 2
    rect_width, rect_height = width // 2, height // 2
    top_left_x = center_x - rect_width // 2
    top_left_y = center_y - rect_height // 2
    bottom_right_x = center_x + rect_width // 2
    bottom_right_y = center_y + rect_height // 2
    cv2.rectangle(img, (top_left_x, top_left_y), (bottom_right_x, bottom_right_y), (255, 0, 0), -1) # Blue, filled

    # Draw a white circle in the very center
    radius = min(width, height) // 8
    cv2.circle(img, (center_x, center_y), radius, (255, 255, 255), -1) # White, filled

    # Add some text to make it more distinct
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(img, 'Original', (10, 30), font, 1, (0, 0, 0), 2, cv2.LINE_AA)
    cv2.putText(img, 'Original', (10, 30), font, 1, (255, 255, 255), 1, cv2.LINE_AA) # White outline

    return img

def main():
    """
    Main function to generate, invert, and save images.
    """
    print("Starting color-negate project...")

    # 1. Generate a synthetic test image
    original_image = generate_test_image()
    print("Generated synthetic test image.")

    # 2. Apply full color inversion
    # For an 8-bit image (0-255), inversion is simply 255 - pixel_value
    inverted_image = 255 - original_image
    print("Applied color inversion.")

    # Add text to the inverted image for clarity
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(inverted_image, 'Inverted', (10, 30), font, 1, (0, 0, 0), 2, cv2.LINE_AA)
    cv2.putText(inverted_image, 'Inverted', (10, 30), font, 1, (255, 255, 255), 1, cv2.LINE_AA) # White outline

    # 3. Stack original and inverted images side-by-side
    # Using np.hstack for horizontal stacking
    combined_image = np.hstack((original_image, inverted_image))
    print("Stacked original and inverted images side-by-side.")

    # 4. Save the combined image to a file
    output_filename = "output_side_by_side.png"
    cv2.imwrite(output_filename, combined_image)
    print(f"Output saved successfully to '{output_filename}'")
    print("Project finished.")

if __name__ == "__main__":
    main()