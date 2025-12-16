import os
import time
import redis
import socket
from flask import Flask

app = Flask(__name__)
DB_HOST = os.getenv('REDIS_HOST', 'redis')
MY_ENV = os.getenv('ENV', 'unknown')
cache = redis.Redis(host=DB_HOST, port=6379)

def get_hit_count():
	return cache.incr('hits')

@app.route('/')
def hello():
	count = get_hit_count()
	return 'Hello World! I have been seen {} times. NAME: {} ENV: {}'.format(count, socket.gethostname(), MY_ENV)
