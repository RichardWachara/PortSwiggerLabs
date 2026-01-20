# Path Traversal Practice [PortSwigger Academy Labs]

In the first lab we are give some information that the path traversal vulnerability is in the display of product
images. Our task is to retrieve the file contents in /etc/passwd.

Our First step is to map the application. Since this is a partially known environment we are going straight to 
evaluating the product image requests.

The first thing we note is that there is a GET request that retrieves a file and it has a filename parameter.
The request is as follows:

![Get Request](./img/request.png)

Now with the request we can move to the hypothesis testing phase. The first hypothesis is that the filename is 
not being sanitized or validated at all and we can pass any value in the parameter. To confirm this we will send
the request to repeater in burp and try sending the value ../ in the parameter.

![Get Request](./img/requestresponse.png)

An we have a bad request saying **No such file exists**. With this we can confirm that the parameter is not being
sanitized and we can now craft a payload to retrive the /etc/passwd file. The first payload we will send is the
*../etc/passwd* and iterate until we have a **200 OK** response.

After 2 iterations we have our payload as *../../../etc/passwd* meaning we are moving up 3 directories i.e 
*/var/www/img/*.

![Get Request](./img/payload.png)

## Bonus Exercise
From the exercise we can do two things:
1. Collect information about the users in the system
2. Create a script that does this manual for us.

### 1. Collecting Information
* From the results of the payload we can see there are several users of the system. But the most interesting once
are those with the access to a bin/bash and they include: 
     - root
     - peter
     - carlos
     - elmer 
     - academy

### 1. Create a script
* In this case we will use python to create a script that can automate our process of finding the payload.

* We need the script to:

     - send a get request to the vulnerable URL with a simple payload,
     - iterate through the payload until we get the file content of /etc/passwd
     - Display both the payload and the content of /etc/passwd
     - The URL should be dynamic as it is passed through the command prompt

We used the script to solve the lab

lab solved
![Get Request](./img/solved.png)

The scripts output is as follows:
![Get Request](./img/script.png)
