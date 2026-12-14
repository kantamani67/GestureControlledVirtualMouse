"""Gesture Controlled Virtual Mouse: local webcam pointer with a practice-first interface."""
import argparse
from queue import Queue, Empty
from time import monotonic
from gestures import Controller, measure


def command_events(word):
    return {'click': [('click', 'left')], 'right click': [('click', 'right')],
            'double click': [('double',)], 'scroll up': [('scroll', 3)],
            'scroll down': [('scroll', -3)]}.get(word, [])


class Desktop:
    def __init__(self, enabled):
        self.mouse = None
        self.held = False
        if enabled:
            import pyautogui
            self.mouse = pyautogui
            self.width, self.height = pyautogui.size()
            pyautogui.PAUSE = .01

    def send(self, event):
        mouse = self.mouse
        if mouse is None:
            return
        action, *args = event
        if action == 'move':
            x, y = args
            mouse.moveTo(round(2 + x * (self.width - 5)), round(2 + y * (self.height - 5)))
        elif action == 'down':
            mouse.mouseDown()
            self.held = True
        elif action == 'up':
            self.release()
        elif action == 'click':
            mouse.click(button=args[0])
        elif action == 'double':
            mouse.doubleClick(interval=.09)
        elif action == 'scroll':
            mouse.scroll(args[0])

    def release(self):
        if self.held:
            # Even a corner fail-safe must allow release of our own held button.
            old = self.mouse.FAILSAFE
            try:
                self.mouse.FAILSAFE = False
                self.mouse.mouseUp()
                self.held = False
            finally:
                self.mouse.FAILSAFE = old


def run(args):
    import cv2
    import mediapipe as mp

    desktop = Desktop(args.live)
    state = Controller()
    cap = cv2.VideoCapture(args.camera)
    queue = Queue()
    stop_voice = None
    paused = args.live
    last, until = '', 0
    window = 'Gesture Controlled Virtual Mouse'
    try:
        if not cap.isOpened():
            raise RuntimeError('Camera unavailable. Check permissions or try --camera 1.')
        if args.voice:
            from voice import listen
            stop_voice = listen(args.voice, queue)
        cv2.namedWindow(window)
        with mp.solutions.hands.Hands(max_num_hands=1, min_detection_confidence=.7,
                                     min_tracking_confidence=.65) as tracker:
            while True:
                ok, frame = cap.read()
                if not ok:
                    raise RuntimeError('Camera feed stopped.')
                frame = cv2.flip(frame, 1)
                h, w = frame.shape[:2]
                found = tracker.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                points = None
                if found.multi_hand_landmarks:
                    hand = found.multi_hand_landmarks[0]
                    points = [(int(p.x*w), int(p.y*h)) for p in hand.landmark]
                    mp.solutions.drawing_utils.draw_landmarks(
                        frame, hand, mp.solutions.hands.HAND_CONNECTIONS)
                sample = measure(points, w, h)
                now = monotonic()
                key = cv2.waitKey(1) & 255
                if key in (27, ord('q')) or cv2.getWindowProperty(window, cv2.WND_PROP_VISIBLE) < 1:
                    break
                try:
                    timestamp, word = queue.get_nowait()
                    if now - timestamp > 1:
                        word = ''
                except Empty:
                    word = ''
                if word == 'stop':
                    break
                if key == 32 or word in ('pause', 'resume'):
                    paused = not paused if key == 32 else word == 'pause'
                    desktop.release()
                    state.reset()
                    word = ''
                events = state.step(None if paused else sample, now)
                if state.mode == 'move':
                    events += command_events(word)
                for event in events:
                    desktop.send(event)
                    if event[0] != 'move':
                        last, until = ' '.join(map(str, event)), now + .65
                cv2.rectangle(frame, (int(.18*w), int(.18*h)), (int(.82*w), int(.82*h)),
                              (208, 174, 90), 1)
                if state.cursor:
                    x, y = state.cursor
                    cv2.circle(frame, (int((.18+.64*x)*w), int((.18+.64*y)*h)), 10,
                               (60, 232, 220), 3)
                label = 'LIVE' if args.live else 'PRACTICE'
                mode = 'PAUSED' if paused else state.mode.upper()
                hint = last if now < until and not paused else ''
                cv2.rectangle(frame, (0, 0), (w, 66), (38, 27, 24), -1)
                for text, line, size in [(f'{label}   /   {mode}   {hint}', 26, .63),
                                         ('SPACE pause / resume     Q quit', 52, .48)]:
                    cv2.putText(frame, text, (14, line), cv2.FONT_HERSHEY_SIMPLEX,
                                size, (165, 237, 239), 1, cv2.LINE_AA)
                cv2.imshow(window, frame)
    finally:
        desktop.release()
        cap.release()
        cv2.destroyAllWindows()
        if stop_voice:
            stop_voice()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live', action='store_true', help='allow desktop actions, initially paused')
    parser.add_argument('--camera', type=int, default=0)
    parser.add_argument('--voice', metavar='MODEL_DIR', help='enable offline English commands')
    run(parser.parse_args())
