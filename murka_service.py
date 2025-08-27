from libs.tts import TTS 
from libs.sound import Sound
from libs.gpt import GPT
from libs.words import ACTIVATION_WORDS, NO_WORDS, YES_WORDS
from libs.listener import Listener
import threading
from queue import SimpleQueue
from dotenv import load_dotenv
from random import randrange
import datetime
import os

load_dotenv()

tts = TTS('C:\\PrPorn\\Murka\\.venv\\tmp\\')
#path_to_mp3 = tts.get_sound_by_text('привет, привет малыш, как твои дела? Давай поговорим с тобой о самом важном на свете. Как же горит наше Солнце? Почему оно горит? На все эти вопросы я постараюсь ответить тебе.')
gpt = GPT(os.getenv('CHATGPT_MODEL'),os.getenv('API_KEY'))

def start_sound_service(queue : SimpleQueue):
    s = Sound('C:\\PrPorn\\Murka\\.venv\\sounds\\')
    s.await_signal(queue)

def start_listener():
    l.listen()

sound_q = SimpleQueue()
listener_out_q = SimpleQueue()

MP = os.getenv('LOCAL_MODEL_PATH')

l = Listener(MP, listener_out_q)
t = threading.Thread(target = start_sound_service, daemon=True, args=(sound_q,)).start()
t_l = threading.Thread(target= start_listener, daemon=True).start()

#start_listener()

def search_raise_word(text : str, stop_words):
        end = len(text)

        for act in stop_words:
            ind = text.find(act, 0, end)
            if ind >= 0:
                return text[ind:][len(act):]
        return ''

def choose(stop_words, stop_words_2):
    l.listen()

    startTime = datetime.datetime.now()

    while True:
        if (datetime.datetime.now() - startTime).seconds > 60:
            l.pause()
            return 1

        text = listener_out_q.get()
        if search_raise_word(text, stop_words) != '':
            l.pause()
            return 0
        if search_raise_word(text, stop_words_2) != '':
            l.pause()
            return 1

def listen(stop_words):
    while True:
        text = listener_out_q.get()
        if search_raise_word(text, stop_words) != '':
            l.pause()
            return text
        
def reset():
    while True:
        text = listen(ACTIVATION_WORDS)
        sound_q.put(('say_system', 'request'))
        res = gpt.send_to_chat(text)
        path_to_mp3 = tts.get_sound_by_text(res)
        sound_q.put(('play', path_to_mp3))
        sound_q.put(('say_system', 'more'))

        res = choose(YES_WORDS, NO_WORDS)
        
        if res == 0:
            sound_q.put(('resume', ''))
        elif res == 1:
            if randrange(100) == 1:
                sound_q.put('say_system', 'p_answer')
        continue

try:
    reset()
except KeyboardInterrupt:
    print("\ndone")