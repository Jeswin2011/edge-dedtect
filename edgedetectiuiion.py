import cv2
import matplotlib.pyplot as plt
import numpy as np

def display(title,image):
    plt.figure(figsize=(8,8))
    if len(image.shape)==2:
        plt.imshow(image,cmap="gray")
    else:
        plt.imshow(image,cv2.cvtColor(image,cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.axis("off")
    plt.show()

def interactive_edge_detect(path):
    image=cv2.imread(path)
    if image is None:
        print("Image not found")
        return
    else:
        gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
        display("gray image",gray_image)


    print("Select the options. 1. Sobel 2. Canny 3. Laplacian 4. Gaussian 5. Median 6. Exit")

    while True:
        choice=input("1,2,3,4,5,6")
        if choice=="1":
            sobelx=cv2.Sobel(gray_image,cv2.CV_64F,1,0,ksize=3)
            sobely=cv2.Sobel(gray_image,cv2.CV_64F,0,1,ksize=3)
            combine=cv2.bitwise_or(sobelx.astype(np.uint8),sobely.astype(np.uint8))
            display("Sobel",combine)

        elif choice=="2":
            lower=int(input("Enter lower treshold: "))
            higher=int(input("Enter higher treshold: "))
            edges=cv2.Canny(gray_image,lower,higher)
            display("Canny",edges)

        elif choice=="3":
            laplacian=cv2.Laplacian(gray_image,cv2.CV_64F)
            display("Laplacian",laplacian)

        elif choice=="4":
            ksize=int(input("Enter odd number: "))
            blur=cv2.GaussianBlur(image,(ksize,ksize),0)
            display("Gaussian",blur)

        elif choice=="5":
            Ksize=int(input("Enter a odd number: "))
            median=cv2.medianBlur(image,Ksize)
            display("Median",median)

        elif choice=="6":
            break

        else:
            print("invalid choice, chose something from 1-6")

interactive_edge_detect("hiffpy.jpg")