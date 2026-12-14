from django.test import TestCase
from polls.models import Question


class QuestionTest(TestCase):

    def test_question_model_exists(self):
        self.assertEqual(Question.objects.count(), 0)
