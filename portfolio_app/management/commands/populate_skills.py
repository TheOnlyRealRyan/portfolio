from django.core.management.base import BaseCommand
from portfolio_app.models import Skill

class Command(BaseCommand):
    help = 'Populate skills database with consolidated skills list'

    def handle(self, *args, **options):
        # Clear existing skills
        Skill.objects.all().delete()
        self.stdout.write('Cleared existing skills...')

        # Consolidated skills based on your LinkedIn profile
        skills_data = [
            {
                'name': 'Cloud Computing',
                'category': 'Cloud',
                'icon': 'fas fa-cloud'
            },
            {
                'name': 'AWS Services',
                'category': 'Cloud',
                'icon': 'fab fa-aws'
            },
            {
                'name': 'Google Cloud Platform',
                'category': 'Cloud',
                'icon': 'fab fa-google'
            },
            {
                'name': 'Python Development',
                'category': 'Programming',
                'icon': 'fab fa-python'
            },
            {
                'name': 'Java Development',
                'category': 'Programming',
                'icon': 'fab fa-java'
            },
            {
                'name': 'Data Engineering',
                'category': 'Data',
                'icon': 'fas fa-database'
            },
            {
                'name': 'SQL & Data Analysis',
                'category': 'Data',
                'icon': 'fas fa-chart-line'
            },
            {
                'name': 'Cybersecurity',
                'category': 'Security',
                'icon': 'fas fa-shield-alt'
            },
            {
                'name': 'Network Security',
                'category': 'Security',
                'icon': 'fas fa-network-wired'
            },
            {
                'name': 'Solution Architecture',
                'category': 'Architecture',
                'icon': 'fas fa-sitemap'
            }
        ]

        # Create skills
        created_skills = []
        for skill_data in skills_data:
            skill = Skill.objects.create(
                name=skill_data['name'],
                category=skill_data['category'],
                icon=skill_data['icon']
            )
            created_skills.append(skill)
            self.stdout.write(f'Created skill: {skill.name} ({skill.category})')

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created {len(created_skills)} skills!'
            )
        )
