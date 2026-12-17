from django.test import TestCase
from .models import Branch, Member, User


class SlugGenerationTests(TestCase):
    def test_branch_slug_is_generated_from_name(self):
        branch = Branch.objects.create(name='North Branch')

        self.assertEqual(branch.slug, 'north-branch')

    def test_duplicate_branch_names_get_unique_slugs(self):
        first = Branch.objects.create(name='North Branch')
        second = Branch.objects.create(name='North Branch')

        self.assertEqual(first.slug, 'north-branch')
        self.assertEqual(second.slug, 'north-branch-2')

    def test_member_slug_is_generated_from_member_name_not_website_user(self):
        branch = Branch.objects.create(name='North Branch')
        user = User.objects.create_user(
            username='website-account',
            password='test-password',
            first_name='Website',
            last_name='Account',
        )
        member = Member.objects.create(
            name='Jane Doe',
            user=user,
            branch=branch,
            BirthYear=1980,
        )

        self.assertEqual(member.slug, 'jane-doe')
        self.assertEqual(member.user.username, 'website-account')
