from EmotionDetection.emotion_detection import emotion_detector
import unittest

class TestEmotion(unittest.TestCase):
    def test_emotion_detector(self):
        test_str1 = emotion_detector('I am glad this happened')
        self.assertEqual(test_str1['dominant_emotion'], 'joy')

        test_str2 = emotion_detector('I am really mad about this')
        self.assertEqual(test_str2['dominant_emotion'], 'anger')

        test_str3 = emotion_detector('I feel disgusted just hearing about this')
        self.assertEqual(test_str3['dominant_emotion'], 'disgust')

        test_str4 = emotion_detector('I am so sad about this')
        self.assertEqual(test_str4['dominant_emotion'], 'sadness')

        test_str5 = emotion_detector('I am really afraid that this will happen')
        self.assertEqual(test_str5['dominant_emotion'], 'fear')

unittest.main()