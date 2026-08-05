import os
from gtts import gTTS

text = input('masukan text yg diingikan (dalam bentuk bahasa inggris ): ')

script_dr = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(script_dr,'voice.mp3')

try :
    tts = gTTS(text=text,lang='en')
    tts.save(output_path)
    print('audio created successfully')
except ValueError:
    print('maaf kak bahasa tidak diketahui , ataupun dikenali')