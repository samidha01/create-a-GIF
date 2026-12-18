
import imageio.v3 as iio


filenames =['img_1.png' , 'img_2.png']
images= []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite ('flower.gif', images,duration=500, loop=0)
