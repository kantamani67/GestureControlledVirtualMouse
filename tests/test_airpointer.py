import unittest
from unittest.mock import Mock
from airpointer import Desktop, command_events
from gestures import Controller, measure


def sample(gap=1, middle=1, ring=1, y=.5):
    return (.5, y, (gap, middle, ring))


class TestPointer(unittest.TestCase):
    def setUp(self):
        self.c = Controller()
        self.c.step(sample(), 0)

    def test_click_is_single(self):
        self.c.step(sample(.2), 1)
        self.assertEqual(self.c.step(sample(.38), 1.1), [])
        self.assertEqual(self.c.step(sample(), 1.2), [('click', 'left')])
        self.assertEqual(self.c.step(sample(), 1.3)[0][0], 'move')

    def test_short_noise(self):
        self.c.step(sample(.2), 1)
        self.assertEqual(self.c.step(sample(), 1.02), [])

    def test_right(self):
        self.c.step(sample(middle=.22), 1)
        self.assertEqual(self.c.step(sample(), 1.2), [('click', 'right')])

    def test_drag_releases_on_loss(self):
        self.c.step(sample(.1), 1)
        self.assertEqual(self.c.step(sample(.1), 1.5)[0], ('down',))
        self.assertEqual(self.c.step(sample(.1), 1.6)[0][0], 'move')
        self.assertEqual(self.c.step(None, 2), [('up',)])
        self.assertEqual(self.c.step(sample(.1), 3), [])
        self.assertEqual(self.c.step(sample(.1), 4), [])

    def test_scroll(self):
        self.c.step(sample(ring=.2), 1)
        self.assertEqual(self.c.step(sample(ring=.2, y=.38), 2), [('scroll', 2)])
        self.assertEqual(self.c.step(sample(ring=.2, y=.5), 3), [('scroll', -2)])

    def test_geometry(self):
        p = [(0, 0)] * 21
        self.assertIsNone(measure(p, 100, 100))
        p[17], p[9], p[8] = (50, 0), (5, 95), (10, 0)
        self.assertEqual(measure(p, 100, 100), (0, 1, (.2, 0, 0)))

    def test_practice(self):
        desk = Desktop(False)
        desk.send(('down',))
        self.assertFalse(desk.held)
        self.assertIsNone(desk.mouse)

    def test_cleanup(self):
        desk = Desktop(False)
        desk.mouse = Mock(FAILSAFE=True)
        desk.send(('down',))
        desk.release()
        desk.release()
        desk.mouse.mouseUp.assert_called_once()
        self.assertTrue(desk.mouse.FAILSAFE)

    def test_voice(self):
        self.assertEqual(command_events('double click'), [('double',)])
        self.assertEqual(command_events('unknown'), [])
