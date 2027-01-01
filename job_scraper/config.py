"""Settings for the job search. Edit this file to change what gets searched."""
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = SCRIPT_DIR / "outputs"  # CSVs
RUN_DIR = OUTPUT_DIR / "runs"  # one small status file per run
LOG_PATH = OUTPUT_DIR / "server.log"
RUN_DIR.mkdir(parents=True, exist_ok=True)

# ---- JobSpy search ----
SITE_NAME = ["indeed", "linkedin"]  # also: "linkedin", "glassdoor", "google", ... (ZipRecruiter comes from Claude)
COUNTRY = "USA"
NUM_RESULTS = 30
HOURS_OLD = 72
PRIMARY_LOC = "Griffith, IN"
JOB_LOCATIONS = [PRIMARY_LOC]
SEARCH_REMOTE = True  # also run every title as a remote search
SEARCH_PAUSE_SECONDS = 3

JOB_TITLES = [
    "IT Support",
    "Help Desk",
    "Service Desk",
    "Desktop Support",
    "Technical Support",
    "Software Support",
    "Application Support",
    "Product Support",
    "Customer Support",
    "Implementation Specialist",
    "Onboarding Specialist",
    "Client Support",
    "Customer Service Representative",
    "Customer Experience Specialist",
    "Operations Analyst",
    "Business Analyst",
    "Process Improvement Analyst",
    "Sales Support Specialist",
]

# ---- Salary filter (yearly, all sites) ----
# A job stays if any part of its pay range fits, or if it lists no salary.
# Set either one to None to turn that limit off.
MIN_SALARY = 40_000
MAX_SALARY = 75_000

# ---- Title filter (all sites) ----
# A job is dropped if its title contains any of these as a whole word or phrase.
TITLE_DROP_WORDS = [
    "senior",
    "sr",
    "lead",
    "principal",
    "director",
    "vp",
    "vice president",
    "head",
    "intern",
    "internship",
]

# A job is dropped if its title contains the word on the left, unless it also contains one on the right.
TITLE_DROP_UNLESS = {
    "sales": ["support", "operations", "coordinator", "analyst", "assistant", "administrator", "pre-sales", "pre sales"],
}

# ---- Location filter (all sites) ----
# A job is dropped if the last part of its location ("Pune, Maharashtra, India") is in this list.
# Anything else stays, including places with no country, such as "Greater Chicago Area".
# Georgia is left out on purpose: "Atlanta, Georgia" is in the US.
OTHER_COUNTRIES = [
    "Afghanistan", "Albania", "Algeria", "Andorra", "Angola", "Argentina", "Armenia", "Australia",
    "Austria", "Azerbaijan", "Bahamas", "Bahrain", "Bangladesh", "Barbados", "Belarus", "Belgium",
    "Belize", "Benin", "Bhutan", "Bolivia", "Bosnia and Herzegovina", "Botswana", "Brazil",
    "Brunei", "Bulgaria", "Burkina Faso", "Burundi", "Cambodia", "Cameroon", "Canada", "Chile",
    "China", "Colombia", "Costa Rica", "Croatia", "Cuba", "Cyprus", "Czechia", "Czech Republic",
    "Denmark", "Dominican Republic", "Ecuador", "Egypt", "El Salvador", "Estonia", "Ethiopia",
    "Fiji", "Finland", "France", "Germany", "Ghana", "Greece", "Guatemala", "Guyana", "Haiti",
    "Honduras", "Hong Kong", "Hong Kong SAR", "Hungary", "Iceland", "India", "Indonesia", "Iran",
    "Iraq", "Ireland", "Israel", "Italy", "Jamaica", "Japan", "Jordan", "Kazakhstan", "Kenya",
    "Kosovo", "Kuwait", "Kyrgyzstan", "Laos", "Latvia", "Lebanon", "Libya", "Liechtenstein",
    "Lithuania", "Luxembourg", "Macau", "Macao SAR", "Madagascar", "Malaysia", "Maldives", "Malta",
    "Mauritius", "Mexico", "Moldova", "Monaco", "Mongolia", "Montenegro", "Morocco", "Mozambique",
    "Myanmar", "Namibia", "Nepal", "Netherlands", "New Zealand", "Nicaragua", "Nigeria",
    "North Macedonia", "Norway", "Oman", "Pakistan", "Panama", "Paraguay", "Peru", "Philippines",
    "Poland", "Portugal", "Qatar", "Romania", "Russia", "Rwanda", "Saudi Arabia", "Senegal",
    "Serbia", "Singapore", "Slovakia", "Slovenia", "South Africa", "South Korea", "Spain",
    "Sri Lanka", "Sudan", "Sweden", "Switzerland", "Syria", "Taiwan", "Tanzania", "Thailand",
    "Trinidad and Tobago", "Tunisia", "Turkey", "Türkiye", "Uganda", "UK", "Ukraine",
    "United Arab Emirates", "United Kingdom", "Uruguay", "Uzbekistan", "Venezuela", "Vietnam",
    "Yemen", "Zambia", "Zimbabwe",
    # Places LinkedIn has listed without a country
    "Greater Kuala Lumpur", "Greater São Paulo Area", "Hanoi Capital Region", "Jakarta Metropolitan Area",
    "Lisbon Metropolitan Area", "Metro Manila", "Monterrey Metropolitan Area", "Pune/Pimpri-Chinchwad Area",
    "Warsaw Metropolitan Area",
]

# ---- ZipRecruiter descriptions ----
HEADLESS = False  # True hides the Chrome window
PAGE_PAUSE_SECONDS = 10
PAGE_WAIT_SECONDS = 8  # how long to look for a description before giving up
MAX_PAGES = 10  # most pages to open at a time; the rest are recorded and can be finished later
BLOCK_COOLDOWN_HOURS = 0  # after a bot check, open no ZipRecruiter pages for this long

OUTPUT_COLUMNS = [
    "id",
    "site",
    "job_url",
    "job_url_direct",
    "title",
    "company",
    "location",
    "date_posted",
    "job_type",
    "interval",
    "min_amount",
    "max_amount",
    "is_remote",
    "emails",
    "description",
    "company_url_direct",
    "description_status",
]
