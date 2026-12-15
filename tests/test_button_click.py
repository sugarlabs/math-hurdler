"""Regression tests for button click coordinate handling."""

import sys
import types
import unittest
from types import SimpleNamespace

try:
    import pygame  # noqa: F401
except ImportError:
    # Button only needs pygame at runtime; these tests exercise its hit test
    # without initializing SDL or requiring a display.
    sys.modules["pygame"] = types.ModuleType("pygame")

from objects.button import Button


class FakeRect:
    def __init__(self, left, top, width, height):
        self.left = left
        self.top = top
        self.right = left + width
        self.bottom = top + height
        self.last_point = None

    def collidepoint(self, point):
        self.last_point = point
        x, y = point
        return self.left <= x < self.right and self.top <= y < self.bottom


class ButtonMouseClickTests(unittest.TestCase):
    def setUp(self):
        self.button = Button.__new__(Button)
        self.button.rect = FakeRect(10, 20, 30, 40)

    def test_click_uses_position_from_event(self):
        calls = []
        event = SimpleNamespace(pos=(15, 25))

        self.button.mouse_click(event, lambda: calls.append("started"))

        self.assertEqual(self.button.rect.last_point, (15, 25))
        self.assertEqual(calls, ["started"])

    def test_click_outside_button_does_not_invoke_action(self):
        calls = []
        event = SimpleNamespace(pos=(100, 100))

        self.button.mouse_click(event, lambda: calls.append("started"))

        self.assertEqual(self.button.rect.last_point, (100, 100))
        self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
