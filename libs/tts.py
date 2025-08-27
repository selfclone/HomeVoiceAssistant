from gtts import gTTS
import uuid

class TTS:
    def __init__(self, path_to_temp : str):
            self.path_to_temp = path_to_temp
    
    def get_sound_by_text(self, text : str):
        gt = gTTS(text, lang="ru")
        path = self.path_to_temp + str(uuid.uuid1()) + ".mp3"
        gt.save(path)
        return path
    

#gt = gTTS("хотите узнать больше?", lang="ru")
#gt.save('say_more.mp3')