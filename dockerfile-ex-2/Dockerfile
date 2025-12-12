FROM ubuntu:latest
 
RUN apt-get update && apt-get install -y openjdk-17-jdk && apt-get clean
 
WORKDIR /app
 
COPY HelloWorld.java .
 
RUN javac HelloWorld.java
 
CMD ["java", "HelloWorld"]
