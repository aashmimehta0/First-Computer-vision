import cv2

img = cv2.imread("photo.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
out = cv2.flip(img, 1)
edges = cv2.Canny(out,30,80)

cv2.imshow("Original", img)
cv2.imshow("out",out)
cv2.imshow("Edges", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()