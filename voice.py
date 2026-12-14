"""Optional offline recognition with a small command vocabulary."""
import json
from queue import Queue, Full
from threading import Event, Thread
from time import monotonic

COMMANDS = {'pause', 'resume', 'click', 'right click', 'double click',
            'scroll up', 'scroll down', 'stop'}


def listen(model_path, commands):
    import sounddevice as sd
    from vosk import Model, KaldiRecognizer

    recognizer = KaldiRecognizer(Model(model_path), 16000,
                                 json.dumps(sorted(COMMANDS) + ['[unk]']))
    audio = Queue(maxsize=12)
    done = Event()

    def feed(data, frames, timing, status):
        try:
            audio.put_nowait(bytes(data))
        except Full:
            pass

    def decode():
        while not done.is_set():
            data = audio.get()
            if data is None:
                break
            if recognizer.AcceptWaveform(data):
                word = json.loads(recognizer.Result()).get('text', '')
                if word in COMMANDS:
                    commands.put((monotonic(), word))

    stream = sd.RawInputStream(samplerate=16000, channels=1, dtype='int16',
                               blocksize=1600, callback=feed)
    thread = Thread(target=decode, daemon=True)
    thread.start()
    stream.start()

    def close():
        stream.close()
        done.set()
        try:
            audio.put_nowait(None)
        except Full:
            pass
        thread.join(timeout=2)
    return close
