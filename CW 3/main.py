
import cv2
import numpy

img = cv2.imread("CW 3\image.png")
cv2.imshow("image", img)

img2 = cv2.imread("CW 3\image2.png")

# - Adding Borders

borderedImg = cv2.copyMakeBorder(img, 10, 10, 10, 10, cv2.BORDER_CONSTANT, value = 1)
# - number order: top, bottom, left, right
cv2.imshow("bordered image", borderedImg)

borderedImg2 = cv2.copyMakeBorder(img, 25, 20, 15, 10, cv2.BORDER_CONSTANT, value = 1)
cv2.imshow("bordered image 2", borderedImg2)

cv2.waitKey(0)

# - Reflect Border

borderedImg3 = cv2.copyMakeBorder(img2, 200, 5, 5, 5, cv2.BORDER_REFLECT, value = 1)
cv2.imshow("bordered image 3", borderedImg3)

# - Canny

canny = cv2.Canny(img2, 125, 100)
cv2.imshow("Canny Img", canny)

# - Crop

cv2.waitKey(0)

croppedImg = img2[50:150, 20:170]
cv2.imshow("OG Image", img2)
cv2.imshow("Cropped", croppedImg)

cv2.waitKey(0)
cv2.destroyAllWindows()