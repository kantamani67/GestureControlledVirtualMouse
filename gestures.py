"""Pure gesture interpretation. No camera or desktop access."""
from math import dist


def clamp(v):
    return max(0.0, min(1.0, v))


def measure(points, width, height):
    """Return a normalized pointer and three pinch distances in palm widths."""
    if points is None:
        return None
    scale = dist(points[5], points[17])
    if scale < 0.045 * width:
        return None
    x, y = points[9]
    return (clamp((x / width - .18) / .64), clamp((y / height - .18) / .64),
            tuple(dist(points[4], points[i]) / scale for i in (8, 12, 16)))


class Controller:
    """Require a neutral hand after tracking loss and before switching gestures."""
    def __init__(self):
        self.cursor = None
        self.reset()

    def reset(self):
        events = [('up',)] if getattr(self, 'dragging', False) else []
        self.dragging = False
        self.mode = 'open hand'
        self.gesture = None
        self.cursor = None
        return events

    def step(self, frame, now):
        if frame is None:
            return self.reset()
        x, y, gaps = frame
        if self.mode == 'open hand':
            if min(gaps) <= .48:
                return []
            self.mode = 'move'
        if self.gesture is None and min(gaps) < .30:
            self.gesture = gaps.index(min(gaps))
            self.started = now
            self.origin = y
            self.mode = ('pinch', 'right', 'scroll')[self.gesture]
        if self.gesture is None:
            return [self.move(x, y)]
        duration = now - self.started
        if gaps[self.gesture] > .48:
            if self.dragging:
                events = [('up',)]
            elif self.gesture in (0, 1) and .075 <= duration < .45:
                events = [('click', 'left' if self.gesture == 0 else 'right')]
            else:
                events = []
            self.mode = 'open hand'
            self.gesture = None
            self.dragging = False
            return events
        if self.gesture == 0 and duration >= .45:
            events = [] if self.dragging else [('down',)]
            self.mode = 'drag'
            self.dragging = True
            return events + [self.move(x, y)]
        if self.gesture == 2:
            ticks = int(round((self.origin - y) / .055, 8))
            if ticks:
                self.origin -= ticks * .055
                return [('scroll', max(-4, min(4, ticks)))]
        return []

    def move(self, x, y):
        if self.cursor is None:
            self.cursor = (x, y)
        else:
            self.cursor = tuple(old + .32 * (new - old)
                                for old, new in zip(self.cursor, (x, y)))
        return ('move', *self.cursor)
