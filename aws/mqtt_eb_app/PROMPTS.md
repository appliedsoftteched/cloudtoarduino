Generate Presentation slides for technical tutorial for system which has software, cloud and hardware components togather. The presentation is about
  a. Application where users can chat with smart home board buit using arduino board. 
  
  b. User interface has chat box and voice box similar to Gemini and interaction is in natural language.
  
  c. The system can be integrated with mobile apps or into your own websites and everage the 
  Gemini Model/llm

  d. This project combines cloud, software and hardware working togather in harmony and leveraging latest cutting edge tech stacks to address real life use case.

The slides should cover three main areas of development for this.
  a. Using Gemini Pro model to build user interface which uses Gemini flash 2.0 modal and uses function calling.
  
  b. A middleware system like AWS Elatsic bean to host API. This service takes ReST API request and publishes message/command to arduino boards over MQTT Protocol. MQTT Broker from HIVE is used

  c. Programming Arduino board from Arduino Cloud IDE.

## Prompt for image1

Generate a image which show technical design of a system.
Voice or Chat Command is started from Gemini Agent which is acceesed from web browser over internet

The voice or Chat text is sent to a python server based application.

The chat message from python application is sent to Gemini Flash 2.0 LLM Model
Gemini Flash 2.0 LLM makes a function call to a function in python application.

From python application a ReST Call is made to AWS Elastic beanstalk service.
AWS Beanstalk service publishes a message to MQTT broker which is hosted on HiveMQTT SaaS.

Arduino R4 board subscribes to the topic on HiveMQTT SaaS and gets the message published from AWS Beanstalk. Based on Message content Arduino Switches on Lights or Switches off Lights.


## Prompt for Notebooklm

This is application or system which has software, cloud and hardware components togather. 

  a. Application where users can chat with smart home board buit using arduino board. 
  
  b. User interface has chat box and voice box similar to Gemini and interaction is in natural language.
  
  c. The system can be integrated with mobile apps or into your own websites and everage the 
  Gemini Model/llm

  d. This project combines cloud, software and hardware working togather in harmony and leveraging latest cutting edge tech stacks to address real life use case.

The application works as follows

  a. Using Gemini Pro model to build user interface which uses Gemini flash 2.0 modal and uses function calling.
  
  b. A middleware system like AWS Elatsic bean to host API. This service takes ReST API request and publishes message/command to arduino boards over MQTT Protocol. MQTT Broker from HIVE is used

  c. Programming Arduino board from Arduino Cloud IDE.



The slides should cover three main areas of development for this.
  a. Using Gemini Pro model to build user interface which uses Gemini flash 2.0 modal and uses function calling.
  
  b. A middleware system like AWS Elatsic bean to host API. This service takes ReST API request and publishes message/command to arduino boards over MQTT Protocol. MQTT Broker from HIVE is used

  c. Programming Arduino board from Arduino Cloud IDE.

# PROMPT TO GENERATE CODE FROM CHATGPT
Give me version of above code which I can deploy in AWS Lambda and access it via ReST API. The ReST endpoint should receive "deviceId" , "state" and "message" as input string and then publish this to the broker. Give me complete steps to deploy this to AWS in python.
