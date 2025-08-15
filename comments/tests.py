from django.test import TestCase
from django.contrib.auth import get_user_model
from posts.models import Post
from .models import Comment

User = get_user_model()

class CommentModelTest(TestCase):
    def setUp(self):
        # 테스트용 유저와 Post 생성
        self.user = User.objects.create_user(username="tester")
        self.post = Post.objects.create(title="테스트", content="내용", author=self.user)

    def test_create_comment(self):
        # Comment 생성 시 author와 post 필드 지정
        comment = Comment.objects.create(content="댓글 내용", author=self.user, post=self.post)
        self.assertEqual(comment.content, "댓글 내용")
        self.assertEqual(comment.author, self.user)
        self.assertEqual(comment.post, self.post)
