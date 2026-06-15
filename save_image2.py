import cv2
import os

save_folder= "C:/Users/PETER/Documents/open_cv"
image1= cv2.imread('lesson2/images (1).jpg',1)
image2= cv2.imread('lesson2/images (1).jpg',0)

cv2.imshow('flower',image1)
#wait and show output on screen till you press a key
cv2.waitKey(0)
cv2.imshow('flower',image2)
cv2.waitKey(0)
cv2.destroyAllWindows()
#change current location to the save folder
os.chdir(save_folder)
cv2.imwrite('flower.jpg',image2)
print('the image is succesfully saved')