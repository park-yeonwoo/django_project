from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Post

User = get_user_model()

class PostModelTest(TestCase):
    def setUp(self):
        # 테스트용 유저 생성
        self.user = User.objects.create_user(username="tester")

    def test_create_post(self):
        # Post 생성 시 author 필드도 지정
        post = Post.objects.create(title="테스트", content="내용", author=self.user)
        self.assertEqual(post.title, "테스트")
        self.assertEqual(post.content, "내용")
        self.assertEqual(post.author, self.user)
