# PROMPT TO GENERATE CODE FROM CHATGPT
Give me version of above code which I can deploy in AWS Lambda and access it via ReST API. The ReST endpoint should receive "deviceId" , "state" and "message" as input string and then publish this to the broker. Give me complete steps to deploy this to AWS in python.

# If awsebclie is not alrady installed, install with following
pip3 install awsebcli --upgrade
pip3 install awsebcli --upgrade --user

# Check if eb is installed
eb --version

# Make sure you have created a user in IAM with following permissions

AdministratorAccess-AWSElasticBeanstalk
AmazonEC2FullAccess
AmazonS3FullAccess
AWSCloudFormationFullAccess
IAMFullAccess

# Create secret Keys for user from AWS IAM

# In the following folder create credentials file
/.aws/credentials
Add follwing
[default]
aws_access_key_id = <COPIED FROM AWS ACCESS KEY>
aws_secret_access_key = <COPIED FROM AWS SECRET KEY>

# Get code from github
git clone
go to folder mqtt_eb_app
pip3 install -r requirements.txt

eb init -p "python-3.11" mqtt-mqtt-publisher --region us-east-1

eb setenv \
MQTT_HOST=0cd194dae4874e109f7b0fc0f2e67020.s1.eu.hivemq.cloud \
MQTT_PORT=8883 \
MQTT_USER=hivemq.webclient.1764481432117 \
MQTT_PASS="8@#L?4Xpi:5AB3woJNxy" \
MQTT_TOPIC_TEMPLATE="test1"

eb deploy mqtt-pub-env
eb printenv
eb logs --stream
eb logs
eb ssh
eb status
eb events --verbose --num 50
eb ssh --setup
mqtt-pub-env

curl -v http://mqtt-pub-env.eba-zm4ayxbu.us-east-1.elasticbeanstalk.com/health

curl -v http://mqtt-pub-env.eba-zm4ayxbu.us-east-1.elasticbeanstalk.com/publish \
  -H "Content-Type: application/json" \
  -d '{"deviceId":"device123","state":"ON","message":"turn on now"}'


