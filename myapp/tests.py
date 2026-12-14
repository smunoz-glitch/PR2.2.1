
from django.test import TestCase
from django.contrib.auth.models import User
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium.webdriver.firefox.webdriver import WebDriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By


class MySeleniumTests(StaticLiveServerTestCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        opts = Options()
        opts.add_argument("--headless")
        cls.selenium = WebDriver(options=opts)
        cls.selenium.implicitly_wait(5)

        user = User.objects.create_user("isard", "isard@isardvdi.com", "pirineus")
        user.is_superuser = True
        user.is_staff = True
        user.save()

    @classmethod
    def tearDownClass(cls):
        cls.selenium.quit()
        super().tearDownClass()

    def test_login(self):
        self.selenium.get('%s%s' % (self.live_server_url, '/admin/login/'))

        self.assertEqual(self.selenium.title, "Log in | Django site admin")

        username_input = self.selenium.find_element(By.NAME, "username")
        username_input.send_keys('isard')

        password_input = self.selenium.find_element(By.NAME, "password")
        password_input.send_keys('pirineus')

        self.selenium.find_element(By.XPATH, '//input[@value="Log in"]').click()

        self.assertEqual(self.selenium.title, "Site administration | Django site admin")

    def test_login_error(self):
        self.selenium.get('%s%s' % (self.live_server_url, '/admin/login/'))

        self.assertEqual(self.selenium.title, "Log in | Django site admin")

        username_input = self.selenium.find_element(By.NAME, "username")
        username_input.send_keys('usuari_no_existent')

        password_input = self.selenium.find_element(By.NAME, "password")
        password_input.send_keys('contrasenya_incorrecta')

        self.selenium.find_element(By.XPATH, '//input[@value="Log in"]').click()

        self.assertNotEqual(self.selenium.title, "Site administration | Django site admin")
