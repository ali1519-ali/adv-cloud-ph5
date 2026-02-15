import os
import sys
sys.path.insert(0, '.')

# Set environment variables to disable DAPR and Kafka
os.environ['USE_DAPR'] = 'false'
os.environ['KAFKA_BOOTSTRAP_SERVERS'] = ''

from api.main import dev

if __name__ == "__main__":
    print("Starting API server...")
    print(f"USE_DAPR={os.environ.get('USE_DAPR')}")
    print(f"KAFKA_BOOTSTRAP_SERVERS={os.environ.get('KAFKA_BOOTSTRAP_SERVERS')}")
    dev()