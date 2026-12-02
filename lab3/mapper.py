import pickle
import string
import sys
import time
import zlib

import zmq

import constPipe

PUNCTUATION = str.maketrans('', '', string.punctuation)


def normalize(word):
    return word.translate(PUNCTUATION).lower()


def reducer_index(word):
    return zlib.crc32(word.encode()) % len(constPipe.REDUCER_ENDPOINTS)


me = sys.argv[1]
context = zmq.Context()

pull_socket = context.socket(zmq.PULL)
pull_socket.connect(constPipe.SPLIT_ENDPOINT)

reducer_sockets = []
for endpoint in constPipe.REDUCER_ENDPOINTS:
    push_socket = context.socket(zmq.PUSH)
    push_socket.connect(endpoint)
    reducer_sockets.append(push_socket)

time.sleep(1)
print("Mapper {} started".format(me))

while True:
    sentence = pickle.loads(pull_socket.recv())
    print("Mapper {} received: {}".format(me, sentence))
    for word in map(normalize, sentence.split()):
        if word:
            reducer_sockets[reducer_index(word)].send(pickle.dumps((me, word)))
    time.sleep(1)
