import cv2

img = cv2.imread('child.jpg')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray_inverted = 255 - gray

blurred = cv2.GaussianBlur(gray_inverted, (21, 21), 0)
result = cv2.divide(gray, 200 - blurred, scale=256)
##proper sketch show

result = cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)


cv2.imwrite('child_copy.jpg', img)
cv2.imwrite('child_gray.jpg', gray)
cv2.imwrite('child_gray_inverted.jpg', gray_inverted)
cv2.imwrite('child_blurred.jpg', blurred)
cv2.imwrite('child_result.jpg', result)
