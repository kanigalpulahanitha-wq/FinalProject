"""Unit tests for emotion detection application."""
import unittest
from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Test cases for emotion_detector function."""

    def test_joy(self):
        """Test that joy is detected correctly."""
        result = emotion_detector("I am glad this worked")
        self.assertEqual(result['dominant_emotion'], 'joy')

    def test_anger(self):
        """Test that anger is detected correctly."""
        result = emotion_detector("I am really angry at this")
        self.assertEqual(result['dominant_emotion'], 'anger')

    def test_disgust(self):
        """Test that disgust is detected correctly."""
        result = emotion_detector(
            "I feel disgusted just hearing about this")
        self.assertEqual(result['dominant_emotion'], 'disgust')

    def test_sadness(self):
        """Test that sadness is detected correctly."""
        result = emotion_detector("I am sad about this")
        self.assertEqual(result['dominant_emotion'], 'sadness')

    def test_fear(self):
        """Test that fear is detected correctly."""
        result = emotion_detector(
            "I am really scared about this")
        self.assertEqual(result['dominant_emotion'], 'fear')


if __name__ == '__main__':
    unittest.main()