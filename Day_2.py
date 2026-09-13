#All About Croping
# import cv2
# img = cv2.imread("C:\\Users\\Officer Danyal\\Pictures\\Screenshots\\Screenshot (403).png")
# cr = img[100:200,300:400]
# cv2.imshow("window",cr)
# cv2.waitKey(0)

# Image Saving 


# import cv2
# img = cv2.imread("C:\\Users\\Officer Danyal\\Pictures\\Screenshots\\Screenshot (403).png")
# cr = img[0:300,0:400]
# cv2.imwrite("Dany.png",cr)
# cv2.imshow("window",cr)
# cv2.waitKey(0)


# Creation of own image 
# import cv2
# import numpy as np
# x = np.zeros((512,512,3))
# # Drawing red Color Rectangle
# cv2.rectangle(x,pt1=(100,100),pt2=(300,300),color=(0,0,255),thickness=-1)

# # Drawing Circle .
# cv2.circle(x,center=(300,400),radius=100,color=(255,0,0),thickness=-1)

# #Drawing Line
# cv2.line(x,pt1=(0,0),pt2=(512,512),thickness=3,color=(0,255,0))
# cv2.imshow("window", x)

# cv2.waitKey(0)