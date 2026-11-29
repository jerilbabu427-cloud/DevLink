
from django.core.management.base import BaseCommand
from django.db import transaction

from profiles.models import Skill, DeveloperRole


class Command(BaseCommand):
    help = 'Add initial skills and developer roles for DevLink'

    SKILLS = [
        'Python',
        'Java',
        'JavaScript',
        'TypeScript',
        'C',
        'C++',
        'C#',
        'PHP',
        'HTML',
        'CSS',
        'React',
        'Angular',
        'Vue.js',
        'Node.js',
        'Django',
        'Django REST Framework',
        'Express.js',
        'Spring Boot',
        'Flask',
        'FastAPI',
        'MySQL',
        'PostgreSQL',
        'SQLite',
        'MongoDB',
        'Redis',
        'Git',
        'GitHub',
        'Docker',
        'Kubernetes',
        'REST API',
        'GraphQL',
        'AWS',
        'Machine Learning',
        'Artificial Intelligence',
        'Data Analysis',
        'Figma',
        'UI/UX Design',
        'Selenium',
        'Postman',
    ]

    ROLES = [
        'Frontend Developer',
        'Backend Developer',
        'Full Stack Developer',
        'Python Developer',
        'Java Developer',
        'Mobile App Developer',
        'UI/UX Designer',
        'Database Developer',
        'DevOps Engineer',
        'AI/ML Engineer',
        'Data Analyst',
        'QA Engineer',
        'Software Tester',
        'Cybersecurity Engineer',
        'Cloud Engineer',
        'Project Manager',
    ]

    @transaction.atomic
    def handle(self, *args, **options):
        skills_created = 0
        roles_created = 0

        for name in self.SKILLS:
            _, created = Skill.objects.get_or_create(name=name)
            if created:
                skills_created += 1

        for name in self.ROLES:
            _, created = DeveloperRole.objects.get_or_create(name=name)
            if created:
                roles_created += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Seed completed: {skills_created} skills and '
                f'{roles_created} roles created.'
            )
        )
