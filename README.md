## For testing from CURL - > AWS LAMBDA - > HIVEMQ -> ARDUINO BOARD


## Python code running on local machine is at dev-streamlit
Assuming root directly for entire project is root
Got to root/dev-streamlit

### Create virtual python env
pythom3 -m venv venv
source ./venv/bin/activate
Set the Gemini API KEY - Get this from Google Gemini AI Studio Dashboard
On the line 18 of agent.py, replace
api_key = "[ADD KEY HERE]"

### Run
streamlit run agent.py

It will open a broser with chat or go to http://localhost:8501

## AWS Elastic beanstalk
root/aws
This is code to be deployed to AWS beanstalk or you can deploy to any other VM.
Once the code is deployed to AWS. Take a note of the end point
For example if the end point is http://app.eba-zm4ayxbu.us-east-1.elasticbeanstalk.com/publish
then make as change in Line 43 of agent.py add following
AWS_ENDPOINT = "http://app.eba-zm4ayxbu.us-east-1.elasticbeanstalk.com/publish"
This is to ensure Python chat calls the AWS End point to send message for ARDUINO Device

## HIVEMQ
Create an account on https://www.hivemq.com/
Create a broker for MQTT, take a note of USERID and PASSWORD when you create a MQTT broker
Also, create Topic with name "test1" where AWS service deployed will publish the message.
The User and password should be updated in application.py in root/aws/mqtt_eb_app/application.py

## ARDUINO CODE
root/arduino/HiveMQ-Pub-Sub.ino
Upload HiveMQ-Pub-Sub.ino to arduino Board.
Before uploading make sure to 
Put your wifi user and password
Put HIVE credentials in HiveMQ-Pub-Sub.ino
Connect a LED to Digital PIN 6 via Register.

