#!/usr/bin/env python3

import queue
from sounddevice import RawInputStream
import json
from vosk import Model, KaldiRecognizer
from queue import SimpleQueue

class Listener:
    def __init__(self, local_model_path : str, out_queue : SimpleQueue):
        self.model = Model(local_model_path)
        self.rec = KaldiRecognizer(self.model, 16000)
        self.out_queue = out_queue
        self.q = queue.Queue()
        self.stream = RawInputStream(samplerate=16000, blocksize = 8000, dtype="int16", channels=1, callback=self.callback)


#LOCAL_MODEL_PATH = r'C:\Users\slava\AppData\Local\Programs\Python\Python313\Scripts\vosk-model-small-ru-0.22'

    def callback(self, indata, frames, time, status):
        self.q.put(bytes(indata))

    def listen(self):
        self.stream.start()
        #with RawInputStream(samplerate=16000, blocksize = 8000, dtype="int16", channels=1, callback=self.callback):
        while True:
            data = self.q.get()
            if self.rec.AcceptWaveform(data):
                text_result = json.loads(self.rec.Result())["text"]
                self.out_queue.put(text_result)
            #else:
                #partial_result = json.loads(rec.PartialResult())["partial"] + " "
    
    def pause(self):
        self.stream.stop()