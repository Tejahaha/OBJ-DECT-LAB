import cv2

# Read the input image from disk into a NumPy array (BGR format).
img = cv2.imread('img.png')

# Display the original image in a window titled "img".
cv2.imshow('img', img)

# Resize the image to 640x480 pixels and display it in a window titled "resized".
resized = cv2.resize(img, (640, 480))  # Uses default interpolation (INTER_LINEAR). [web:3][web:4]
cv2.imshow('resized', resized)

# Save the resized image to disk as "resized.png".
cv2.imwrite('resized.png', resized)  # Writes image data to a file on disk. [web:5]

# Rotate the original image 90 degrees clockwise and display it in a window titled "rotated".
rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)  # rotateCode defines rotation direction. [web:6][web:8]
cv2.imshow('rotated', rotated)

# Save the rotated image to disk as "rotated.png".
cv2.imwrite('rotated.png', rotated)

# Flip the image vertically (around the X-axis) and display it in a window titled "flipped".
flipped_vertical = cv2.flip(img, 0)  # flipCode=0 flips around the X-axis. [web:10]
cv2.imshow("flipped", flipped_vertical)

# Save the vertically flipped image as "flipped0.png".
cv2.imwrite('flipped0.png', flipped_vertical)

# Flip the image horizontally (around the Y-axis) and display it in a window titled "flipped1".
flipped_horizontal = cv2.flip(img, 1)  # flipCode=1 flips around the Y-axis. [web:10]
cv2.imshow("flipped1", flipped_horizontal)

# Save the horizontally flipped image as "flipped1.png".
cv2.imwrite('flipped1.png', flipped_horizontal)

# Let the user interactively select a rectangular region of interest (ROI) on the original image.
# The function returns (x, y, w, h) where (x, y) is the top-left corner and (w, h) are width and height. [web:9]
roi = cv2.selectROI('img', img, showCrosshair=True)
x, y, w, h = roi

# Crop the selected ROI from the original image using array slicing.
crop = img[y:y + h, x:x + w]

# Display the cropped region in a window titled "cropped".
cv2.imshow('cropped', crop)

# Save the cropped region as "cropped.png".
cv2.imwrite('cropped.png', crop)

# Convert the cropped region from BGR to grayscale and display it in a window titled "gray".
gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)  # cvtColor performs color space conversion. [web:9]
cv2.imshow('gray', gray)

# Save the grayscale version of the cropped region as "gray.png".
cv2.imwrite('gray.png', gray)

# Convert the cropped region from BGR to HSV color space and display it in a window titled "hsv".
hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)  # HSV is useful for color-based processing. [web:9]
cv2.imshow('hsv', hsv)

# Save the HSV version of the cropped region as "hsv.png".
cv2.imwrite('hsv.png', hsv)

# Wait indefinitely until a key is pressed, so the displayed windows stay open.
cv2.waitKey(0)

# Close all OpenCV windows that were opened in this script.
cv2.destroyAllWindows()
