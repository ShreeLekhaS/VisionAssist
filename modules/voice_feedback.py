import queue
import threading
import pyttsx3


class VoiceFeedback:
    def __init__(self, rate=165):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", rate)
        self.speech_queue = queue.Queue()
        self.running = True
        self.worker = threading.Thread(target=self._process_queue, daemon=True)
        self.worker.start()

    def _process_queue(self):
        while self.running:
            try:
                text = self.speech_queue.get(timeout=0.5)
                if text:
                    self.engine.say(text)
                    self.engine.runAndWait()
                self.speech_queue.task_done()
            except queue.Empty:
                continue

    def speak(self, text, interrupt=False):
        if interrupt:
            with self.speech_queue.mutex:
                self.speech_queue.queue.clear()
        self.speech_queue.put(text)

    def stop(self):
        self.running = False
        self.worker.join(timeout=2)
