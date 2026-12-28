# PICOCTF 


# CHALLENGE : TIMELINE0 

## PROBLEM 


 In this challenge i found a  **disk image** , file is with .gz extension , so the challenge is telling us to find the flag in disk image . 


![**Challenge description**](Screenshot_2026-04-08_22_25_26.png)


## APPROACH 


We have a disk image file with **.gz** extension ,so firstly we are going to gunzip or decompress this image file ,
from the name of this challenge and given disk image i think that i use **sleuthkit** tool on the disk image file and create a MAC timeline on this disk image ,and analyze this timeline file.     



![alt text](Screenshot_2026-04-08_23_01_43.png)
 


 From analyzing this timeline i found a suspicious thing in this timeline ,the **1985** timestamp 
 
 
 
 ![alt text](Screenshot_2026-04-09_15-37-08.png) 
 
 
 
 So i extract this file and read this file so i found a Base64 like data ,when i decode this data i found my flag . 



 ## STEPS  

 1. Download the disk file image from the challenge page . the file name is **partition4.img.gz**
  ___

 2. I decompress this file using  **gunzip** tool 
    
    `COMMAND : gunzip partition4.img.gz`

    `OUTPUT : partition4.img`
    
    ___


 3. To check the file type of this disk image i use the command **file** :
    
    `COMMAND** : **file partition4.img` 

    `OUTPUT : DISK IMAGE FILE` 

    ___

 4. Then i use **Sleuthkit** tool to create a **MAC** time line
     so first i create a file that contains all record of disk  the name of the file is `bodyfile.txt` .

    ` COMMAND :fls -r -m partition4.img > bodyfile.txt `
     
    Then i create timeline stamp by using this command. 

     `COMMAND : mactime -b bodyfile.txt > timeline.txt `

   ___

 5. When i analyse this MAC timeline i see a unusual thing that a very old timeline stamp of **1985**
    so i extract this data .

    `**COMMAND : icat partition4.img 4945  > flag.txt**`

     ___

 6. When i open flag.txt by using **cat** command i found this type of data :
 
     ![alt text](Screenshot_2026-04-08_23-06-54.png)
  ___
 7. I try **base64** decoding on this data 
   
  ![alt text](Screenshot_2026-04-08_23-07-19.png)
 
 ___

 8. So the final flag is 
 
 ## FLAG : 
 `picoCTF{71m311n3_0u7113r_h3r_43a2e7af}  `             

___

     