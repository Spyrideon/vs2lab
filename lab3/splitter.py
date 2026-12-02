import pickle
import re
import time

import zmq

import constPipe

SENTENCE_BOUNDARY = re.compile(r'(?<=[.!?])\s+')

context = zmq.Context()
push_socket = context.socket(zmq.PUSH)
push_socket.bind(constPipe.SPLIT_ENDPOINT)

time.sleep(1)

with open("example.txt", "r") as file:
    for line in file:
        for sentence in SENTENCE_BOUNDARY.split(line):
            sentence = sentence.strip()
            if sentence:
                print("Splitter sent: {}".format(sentence))
                push_socket.send(pickle.dumps(sentence))