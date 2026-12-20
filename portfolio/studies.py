"""Editorial content for the project walkthroughs, keyed by the seeded project slug."""

STUDIES = {
    "municipality-of-dumingag-egov": {
        "name": "Dumingag eGov",
        "lead": "A resident looking for a municipal rule may know the topic but have no idea which office published it. I built two ways into the same public information.",
        "role": "I developed and deployed the municipal website and its Django content management system. I built the public interface with Django templates, Tailwind CSS, HTMX and Alpine.js.",
        "decision": "The municipal assistant searches published sources before generating an answer. Residents can follow the official links to check the information. For a precise lookup, the ordinance archive lets them combine a keyword or ordinance number with a category and year.",
        "review": "I checked that the assistant opens from the public homepage and the ordinance archive loads without a staff account. The key design choice was keeping official records directly searchable even when a generated answer is incomplete.",
        "screens": [
            ("assistant.webp", "The municipal AI assistant offers starting questions about services, public offices and local concerns."),
            ("ordinances.webp", "Municipal Ordinances search with keyword, category and year filters."),
        ],
        "extra_url": "https://dumingag.com/ordinances/",
        "extra_label": "Search ordinances",
    },
    "dacstar-trucking": {
        "name": "Dacstar Trucking",
        "lead": "A dispatcher records a trip, billing staff prepare the invoice and a manager checks the week’s totals. Each person needs a different view of the same work.",
        "role": "I developed and deployed the trucking management application. I built the dispatch, billing and reporting workflows around Django and Django REST Framework.",
        "decision": "The trip record connects the truck, crew, route and client. Client billing groups trips for invoicing, while weekly reports summarize payments and expenses. This lets office staff trace totals back to individual trips.",
        "review": "I ran a local copy with five demo trucks, five trips and five invoices. I followed the same week across dispatch, billing and reporting. The browser walkthrough below uses fictional records so that the operating company’s data stays private.",
        "video": "dacstar-tour.mp4",
        "screens": [
            ("dashboard.webp", "The dashboard summarizes fleet activity and the week’s financial totals."),
            ("dispatch.webp", "Dispatchers review each trip, assigned truck, route and billing status."),
            ("invoices.webp", "Billing staff review trips by client and check existing invoices."),
            ("reports.webp", "The weekly report brings billing, expenses and payments together."),
        ],
    },
    "tomatoscan-ai-tomato-leaf-disease-detection": {
        "name": "TomatoScan",
        "lead": "A grower in a field should be able to inspect a tomato leaf even when mobile coverage drops.",
        "role": "I built the Kotlin Android scanner, trained a model for six leaf conditions and exported TensorFlow Lite models for mobile inference.",
        "decision": "CameraX supplies the image. A local YOLO model identifies five disease classes and healthy leaves. Jetpack Compose displays results and Room stores scan history. Online reporting is optional, so it can fail independently of the scan.",
        "review": "The offline workflow has three checks. Capture a leaf with networking disabled, review the local prediction and reopen the saved scan after restarting the app. Separating these steps makes it easier to distinguish an image-processing error from a storage failure.",
        "screens": [("tomatoscan-real.png", "The Android scan workflow and leaf analysis interface.")],
    },
    "farmtrack-farm-operations-livestock-platform": {
        "name": "FarmTrack",
        "lead": "Farm workers need to record feeding and health events near the animals. Office staff need to review those same records on the web.",
        "role": "I built the web platform and companion Kotlin Multiplatform app for livestock records, feed logs and animal health events.",
        "decision": "The Django API handles accounts, permissions and farm records. Android and iOS share Compose screens, validation and API access. Keeping the form rules together reduces the risk of the two clients accepting different inputs.",
        "review": "The integration check starts with a development farm. Record a feeding event on mobile, open the same animal on the web and compare the quantity and date. A second account with limited permissions provides a separate check on access boundaries.",
        "screens": [("farmtrack-real.png", "FarmTrack’s web workspace for farm records.")],
    },
}
