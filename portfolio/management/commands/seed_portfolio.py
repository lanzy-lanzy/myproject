from django.core.management.base import BaseCommand
from django.utils.text import slugify

from portfolio.models import Project


PROJECTS = [
    {
        "title": "Municipality of Dumingag — eGov",
        "short": "A public portal for municipal services, announcements and transparency reports in Dumingag, Zamboanga del Sur.",
        "description": "Residents can find online services, read advisories, check public records and report local concerns directly from the municipal homepage.",
        "tech": ["Web", "Local government", "Online services"],
        "status": "maintained",
        "image": "projects/dumingag.webp",
        "live_url": "https://dumingag.com/",
    },
    {
        "title": "Dacstar Trucking",
        "short": "A trucking management system with a fleet overview and a staff sign-in for daily operations.",
        "description": "The public sign-in screen shows a snapshot of fleet activity over a road map. Staff sign in to access the trucking management tools.",
        "tech": ["Web", "Fleet management", "Logistics"],
        "status": "maintained",
        "image": "projects/dacstar.webp",
        "live_url": "https://dacstartrucking.com/",
    },
    {
        "title": "MineSafe AI — Mine Monitoring",
        "short": "A dashboard prototype for monitoring sensor trends, device connectivity and alerts with simulated data.",
        "description": "MineSafe AI flags stale readings and lets reviewers check camera detections for protective equipment. This proof of concept uses simulated telemetry and has not been tested in a working mine.",
        "tech": ["Django", "IoT", "Computer vision", "Analytics"],
        "status": "in_progress",
        "image": "projects/minesafe.webp",
    },
    {
        "title": "TomatoScan — AI Tomato Leaf Disease Detection",
        "short": "Offline-first Android app using a custom-trained YOLOv11s TFLite model (99.83% mAP) and Gemini AI for real-time tomato leaf disease diagnosis, treatment guidance, and scan analytics.",
        "description": (
            "Built with Kotlin, Jetpack Compose, CameraX, LiteRT (TensorFlow Lite), and Room DB. "
            "Detects 6 tomato leaf classes (Bacterial Spot, Early Blight, Late Blight, Septoria Leaf Spot, "
            "Tomato Mosaic Virus, and Healthy) completely offline with 99.83% mAP@50-95 accuracy, "
            "paired with a liquid-glass UI, live viewfinder torch/focus controls, and structured treatment plans."
        ),
        "tech": ["Kotlin", "Jetpack Compose", "YOLOv11s TFLite", "CameraX", "Gemini AI", "Room DB"],
        "status": "maintained",
        "image": "projects/tomatoscan-real.png",
        "live_url": "",
        "repo_url": "https://github.com/lanzy-lanzy/TomatoScan",
        "is_featured": True,
    },
    {
        "title": "FarmTrack — Farm Operations & Livestock Platform",
        "short": "Live farm record-keeping platform for tracking livestock health, feeding schedules, and daily farm operations across web and Kotlin Multiplatform mobile.",
        "description": (
            "A clean, calm workspace for farm operators to manage animals, feed logs, health events, "
            "and operational records. Deployed live on Vercel with a companion Kotlin Multiplatform mobile app."
        ),
        "tech": ["Django", "Kotlin Multiplatform", "Tailwind CSS", "PostgreSQL", "Vercel"],
        "status": "maintained",
        "image": "projects/farmtrack-real.png",
        "live_url": "https://farmtrack-three.vercel.app",
        "repo_url": "https://github.com/lanzy-lanzy/farmTrack",
        "is_featured": True,
    },
    {
        "title": "IskolarLink — JHCSC Scholarship Management System (SMIS)",
        "short": "End-to-end scholarship portal streamlining student applications, document verification, approval queues, and merit/need-based scholarship tracking.",
        "description": (
            "Built for J.H. Cerilles State College to digitize scholarship intake, eligibility screening, "
            "multi-stage admin approvals, and applicant status tracking in a clean, responsive Django web portal."
        ),
        "tech": ["Django", "Python", "Tailwind CSS", "Workflow", "SQLite"],
        "status": "completed",
        "image": "projects/smis-real.png",
        "live_url": "",
        "repo_url": "https://github.com/lanzy-lanzy/SMIS",
        "is_featured": True,
    },
    {
        "title": "Fleet Monitor — Real-Time Mobile Fleet Management",
        "short": "Live transport operations dashboard tracking terminals, active drivers, passenger counts, QR-verified trips, and real-time route sync across Zamboanga del Sur.",
        "description": (
            "Monitors terminal-to-terminal trips (e.g., Dumingag, Pagadian, Molave) with real-time Firebase sync, "
            "live trip toast notifications, driver registries, passenger tallies, and operational analytics."
        ),
        "tech": ["Django", "QR Tracking", "Firebase Sync", "Analytics", "Tailwind CSS"],
        "status": "completed",
        "image": "projects/mobile-fleet-real.png",
        "live_url": "",
        "repo_url": "https://github.com/lanzy-lanzy/qr",
        "is_featured": True,
    },
    {
        "title": "FuelTrack — Dumingag MDRRMO Fuel Liquidation System",
        "short": "Government fuel consumption and liquidation tracker for emergency vehicles with automatic 5%/1% WHT/VAT computation, gas slip printing, and per-driver usage analytics.",
        "description": (
            "Purpose-built for Dumingag MDRRMO ambulance and rescue fleets. Tracks liters consumed, "
            "monthly fuel spend in PHP, printable gas slips, editable liquidation tables, and per-driver usage bars."
        ),
        "tech": ["Django", "Python", "Reports", "Accounting", "SQLite"],
        "status": "completed",
        "image": "projects/fuel-liquidation-real.png",
        "live_url": "",
        "repo_url": "https://github.com/lanzy-lanzy/fuel-60912-liquidation",
        "is_featured": True,
    },
    {
        "title": "Lumber Pro — Lumber Yard Inventory & Sales System",
        "short": "Inventory, sales, and delivery management platform tailored for lumber yards and construction supply businesses with real-time stock analytics.",
        "description": (
            "Manages board-foot calculations, timber and plywood stock levels, supplier orders, "
            "delivery tracking, and revenue dashboards in a modern dark-themed Django application."
        ),
        "tech": ["Django", "Inventory", "Sales Analytics", "Tailwind CSS"],
        "status": "completed",
        "image": "projects/lumber-real.png",
        "live_url": "",
        "repo_url": "https://github.com/lanzy-lanzy/lumberv2",
        "is_featured": True,
    },
    {
        "title": "JHCSC Student Services — Unified Academic Portal",
        "short": "Centralized student services platform for booking department appointments, tracking academic requests, and accessing campus offices from one dashboard.",
        "description": (
            "Connects 8+ college departments and student services into a single appointment and request-tracking "
            "workflow, reducing queues and paper forms across campus offices."
        ),
        "tech": ["Django", "Python", "Appointments", "Tailwind CSS"],
        "status": "completed",
        "image": "projects/lgu-supply-real.png",
        "live_url": "",
        "repo_url": "https://github.com/lanzy-lanzy/campus_engagement_system",
        "is_featured": False,
    },
    {
        "title": "SmartSupply — QR Inventory & AI Forecasting System",
        "short": "Supply chain and inventory platform combining QR-based item tracking, automated stock workflows, and real-time analytics.",
        "description": (
            "Helps organizations eliminate manual stock ledgers with QR check-in/out scanning, "
            "low-stock forecasting, and instant inventory reporting."
        ),
        "tech": ["Django", "QR Codes", "AI Forecasting", "Analytics"],
        "status": "completed",
        "image": "projects/smartsupply-real.png",
        "live_url": "",
        "repo_url": "https://github.com/lanzy-lanzy/smartqr",
        "is_featured": False,
    },
]


class Command(BaseCommand):
    help = "Seed the portfolio with portfolio projects and verified live screenshots."

    def handle(self, *args, **options):
        active_slugs = []

        for index, project in enumerate(PROJECTS, start=1):
            slug = slugify(project["title"])
            active_slugs.append(slug)

            Project.objects.update_or_create(
                slug=slug,
                defaults={
                    "title": project["title"],
                    "short_description": project["short"],
                    "description": project.get("description", project["short"]),
                    "tech_stack": project["tech"],
                    "status": project["status"],
                    "image": project["image"],
                    "live_url": project.get("live_url", ""),
                    "repo_url": project.get("repo_url", ""),
                    "order": index,
                    "is_featured": project.get("is_featured", True),
                },
            )

        removed, _ = Project.objects.exclude(slug__in=active_slugs).delete()

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {len(PROJECTS)} portfolio projects and removed {removed} old records."
            )
        )
