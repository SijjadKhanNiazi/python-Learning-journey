import cv2
import pywt
import matplotlib.pyplot as plt

# Read grayscale image
img = cv2.imread("image.jpg", 0)

# Wavelet transform
LL, (LH, HL, HH) = pywt.dwt2(img, 'haar')

# Show result
for i, data in enumerate([LL, LH, HL, HH]):
    plt.subplot(1, 4, i+1)
    plt.imshow(data, cmap='gray')
    plt.axis('off')
plt.show()
