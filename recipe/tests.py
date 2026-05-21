from django.test import TestCase
from recipe.models import Category, Recipe


class CategoryModelTest(TestCase):

    def test_create_category(self):
        category = Category.objects.create(name='Desserts')

        self.assertEqual(category.name, 'Desserts')
        self.assertEqual(str(category), 'Desserts')


class RecipeModelTest(TestCase):

    def setUp(self):
        self.category = Category.objects.create(name='Main dishes')

    def test_create_recipe(self):
        recipe = Recipe.objects.create(
            title='Pasta',
            description='Italian pasta',
            instructions='Boil water and cook pasta',
            ingredients='Pasta, salt, water',
            category=self.category
        )

        self.assertEqual(recipe.title, 'Pasta')
        self.assertEqual(recipe.description, 'Italian pasta')
        self.assertEqual(recipe.category.name, 'Main dishes')
        self.assertEqual(str(recipe), 'Pasta')

    def test_recipe_timestamps(self):
        recipe = Recipe.objects.create(
            title='Soup',
            description='Hot soup',
            instructions='Cook ingredients',
            ingredients='Water, vegetables',
            category=self.category
        )

        self.assertIsNotNone(recipe.created_at)
        self.assertIsNotNone(recipe.updated_at)