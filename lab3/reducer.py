import pickle
import sys
import time

import zmq

import constPipe

me = int(sys.argv[1])
context = zmq.Context()

pull_socket = context.socket(zmq.PULL)
pull_socket.bind(constPipe.REDUCER_ENDPOINTS[me - 1])

print("Reducer {} started".format(me))

counts = {}
while True:
    mapper, word = pickle.loads(pull_socket.recv())
    counts[word] = counts.get(word, 0) + 1
    print("Reducer {}: {} = {} (from mapper {})".format(me, word, counts[word], mapper))
    time.sleep(1)
