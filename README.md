### step 1
python3 -m venv venv

## step 2

- Mac

source venv/bin/activate

- Windows
venv\Scripts\activate

### step 3

pip install -r requirements.txt

pip install openai --upgrade

### step 4

uv run main.py

## To run the API

uvicorn client:app --host 0.0.0.0 --port 8000 --reload


## To run Kafka + Zookeeper

### Step 1:

cd kafka
### step 2

docker-compose up -d
### step 3 
docker ps

### step 4
test kafka 

docker exec -it kafka kafka-console-producer --broker-list localhost:9092 --topic test-topic

### Step 5

python kafka/subscriber.py


### to convert audio from video software require

## install command
brew install ffmpeg

## check version 
ffmpeg -version






