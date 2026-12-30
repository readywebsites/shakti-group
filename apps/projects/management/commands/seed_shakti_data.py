from django.core.management.base import BaseCommand
from django.utils.text import slugify
from company.models import CompanyMilestone, CompanyProfile, LeadershipProfile
from projects.models import Project
from seo.models import PageSEO


class Command(BaseCommand):
    help = "Seed initial Shakti Corporation company profile, leadership, milestones, projects, and SEO."

    def handle(self, *args, **options):
        CompanyProfile.objects.get_or_create(
            company_name="Shakti Corporation",
            defaults={
                "tagline": "We Make Land Matter",
                "about_us": (
                    "Since 2007, Shakti Corporation has transformed land across Surat and Gujarat into "
                    "enduring residential, commercial, industrial, and hospitality landmarks."
                ),
                "phone": "74349 10000",
                "email": "info@shaktigroups.net",
                "address": "Block No. 215, NH-8, Opp. DGVCL, Moje Palsana, Choryasi, Surat, 394315.",
            },
        )

        leaders = [
            ("Bipinbhai Laljibhai Gadhiya", "Chairman", "/assets/leadership/bipinbhai-gadhiya.webp", 1),
            ("Arunbhai Laljibhai Gadhiya", "Director", "/assets/leadership/arunbhai-gadhiya.webp", 2),
        ]
        for name, role, img, order in leaders:
            LeadershipProfile.objects.get_or_create(
                name=name,
                defaults={"role": role, "image_url": img, "display_order": order},
            )

        milestones = [
            ("15+", "Projects Delivered", 1),
            ("12+", "Ongoing Projects", 2),
            ("1.52 Million+", "Sq. Ft. Developed", 3),
            ("1.65 Million+", "Sq. Ft. Under Development", 4),
            ("1500+", "Plots Sold", 5),
            ("1300+", "Plots Available", 6),
        ]
        for val, label, order in milestones:
            CompanyMilestone.objects.get_or_create(
                label=label,
                defaults={"value": val, "display_order": order},
            )

        sample_projects = [
            ("Axiaa Avenue", "Vesu, Surat", "Surat", "Commercial Development", "Upcoming", "Upcoming", "/assets/projects/upcoming/axiaa-avenue.webp", "2,67,000 Sq. Ft. • 20 Units", True, 1),
            ("Al-Noor Residency", "Rander, Surat", "Surat", "Residential Development", "Completed", "2007", "/assets/projects/completed/al-noor-residency.webp", "324 Residential Units • 5,00,000 Sq. Ft.", True, 2),
            ("The Capital", "Bhavnagar, Gujarat", "Bhavnagar", "Commercial Development", "Completed", "2015", "/assets/projects/completed/the-capital.webp", "70,000 Sq. Ft.", True, 3),
            ("Lacasa Club & Resort", "Ghaluda, Palsana, Surat", "Surat", "Resort Development", "Completed", "2020", "/assets/projects/completed/lacasa-club-resort.webp", "16 Acres • 150 Rooms", True, 4),
            ("Crystal Icon", "Surat, Gujarat", "Surat", "Residential + Commercial", "Ongoing", "Ongoing", "/assets/projects/ongoing/crystal-icon.webp", "Ongoing Landmark", True, 5),
        ]
        for name, loc, reg, cat, status, yr, img, specs, feat, order in sample_projects:
            Project.objects.get_or_create(
                slug=slugify(name),
                defaults={
                    "name": name,
                    "location": loc,
                    "region": reg,
                    "category": cat,
                    "status": status,
                    "year": yr,
                    "featured_image_url": img,
                    "specifications": specs,
                    "is_featured": feat,
                    "display_order": order,
                },
            )

        PageSEO.objects.get_or_create(
            page_slug="home",
            defaults={
                "meta_title": "Shakti Corporation | We Make Land Matter",
                "meta_description": "Shakti Corporation — Premier real estate developer in Surat & Gujarat.",
                "keywords": "Shakti Corporation, Axiaa Avenue, Surat Real Estate, Vesu Commercial",
            },
        )

        self.stdout.write(self.style.SUCCESS("Successfully seeded Shakti Corporation data."))
