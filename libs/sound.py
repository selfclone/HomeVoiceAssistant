from pygame import mixer
import threading, time
from queue import SimpleQueue

class Sound:

    def __init__(self, path_to_sounds : str):
        mixer.init()
        self._path_to_sounds = path_to_sounds;
        self._say_more_sound = mixer.Sound(self._path_to_sounds + 'say_more.mp3')
        self._say_request = mixer.Sound(self._path_to_sounds + 'say_request.mp3')
        self._say_p_answer_sound = mixer.Sound(self._path_to_sounds + 'say_request.mp3')
        self.interrupt = False

    def await_signal(self, q : SimpleQueue):
        while True:
            signal = q.get()
            print('signal=', signal)
            if signal[0] == 'play':
                self.play(signal[1])
            if signal[0] == 'say_system':
                if signal[1] == 'request':
                    self.play_system_message(self._say_request)
                elif signal[1] == 'more':
                    self.play_system_message(self._say_more_sound)
                elif signal[1] == 'p_answer':
                    self.play_system_message(self._say_p_answer_sound)
            elif signal[0] == 'resume':
                self.resume()
            
    def play(self, fp : str):
        s = mixer.Sound(fp)
        mixer.Channel(0).play(s)
        threading.Timer(5, self.pause).start()

        while mixer.Channel(0).get_busy() == True and self.interrupt == False:
            continue

    def pause(self):
        mixer.Channel(0).pause()
        self.interrupt = True

    def resume(self):
        self.interrupt = False
        mixer.Channel(0).unpause()
        while mixer.Channel(0).get_busy() == True:
            continue
    
    def play_system_message(self, message : mixer.Sound):
        time.sleep(1)
        mixer.Channel(1).play(message)
        while mixer.Channel(1).get_busy() == True:
            continue
        time.sleep(1)