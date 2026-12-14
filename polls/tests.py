
import datetime

from django.test import TestCase
from django.utils import timezone

from polls.models import Question


class QuestionTest(TestCase):

    def test_was_published_recently_with_recent_question(self):
        time = timezone.now() - datetime.timedelta(hours=1)
        question = Question.objects.create(
            question_text="Pregunta reciente",
            pub_date=time
        )
        self.assertIs(question.was_published_recently(), True)

    def test_was_published_recently_with_old_question(self):
        time = timezone.now() - datetime.timedelta(days=2)
        question = Question.objects.create(
            question_text="Pregunta antigua",
            pub_date=time
        )
        self.assertIs(question.was_published_recently(), False)

    def test_was_published_recently_with_future_question(self):
        time = timezone.now() + datetime.timedelta(days=30)
        question = Question.objects.create(
            question_text="Pregunta futura",
            pub_date=time
        )
        self.assertIs(question.was_published_recently(), False)
