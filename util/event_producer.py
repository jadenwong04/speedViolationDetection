from kafka3 import KafkaProducer
import pandas, json

class EventProducer():
    """
    This class is responsible for initializing a kafka producer and publishing camera batch event data to a specific topic.
    """
    def __init__(self, topic: str, host_ip: str, producer_id: str, camera_df: pandas.DataFrame):
        """
        Parameters:
        1) topic
        - a string representing a topic to publish messages to.
        2) host_ip
        - IP address of host that initialize the kafka producer.
        3) producer_id
        - metadata to be included when publishing a message.
        4) camera_df
        - camera event dataframe to acquire batch event data from.
        
        Description:
        Initializes a kafka producer and class attributes
        """
        self.topic = topic
        self.producer_id = producer_id
        self.camera_df = camera_df
        self.producer = self.connect_kafka_producer(host_ip)
        
    def connect_kafka_producer(self, host_ip) -> KafkaProducer:
        """
        Parameters:
        1) host_ip
        - IP address of host that initialize the kafka producer.
        
        Description:
        Connects to kafka broker and returns an instance of kafka producer
        """
        _producer = None
        try:
            _producer = KafkaProducer(bootstrap_servers=[f'{host_ip}:9092'],
                                      api_version=(0, 10))
        except Exception as ex:
            print('Exception while connecting Kafka.')
            print(str(ex))
        finally:
            return _producer
    
    def publish_message(self, batch_id):
        """
        Parameters:
        1) batch_id
        - integer representing the batch of data that needs published
        
        Description:
        Acquire batch data from camera_df with the specific batch_id and transform into binary format.
        Append metadata of producer such as producer_id and publish the message to the attribute topic.
        """
        try:
            batch_data = self.camera_df[self.camera_df['batch_id'] == batch_id]
            for _, row in batch_data.iterrows():
                row_data = row.to_dict()
                row_data['producer_id'] = self.producer_id
                data = json.dumps(row_data, default=str).encode('utf-8')
                self.producer.send(self.topic, value=data)
            self.producer.flush()
        except Exception as ex:
            print('Exception in publishing message.')
            print(str(ex))
            