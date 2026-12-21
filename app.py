"""
Festive B.Des Product Design Portfolio — Flask Backend
-------------------------------------------------------
A cheerful, Christmas-themed personal brand & B.Des Product Design
application portfolio powered by Python and Flask.

HOW TO CUSTOMIZE:
Edit the PROFILE dictionary below — every page (homepage, project case
studies, design essays, printable CV, standalone index.html, and
/api/portfolio) updates automatically.
"""

import os
from datetime import datetime
from flask import (
    Flask,
    abort,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)

app = Flask(__name__)

# Required for Flask flash messages (e.g. "Message Sent!" confirmation).
app.secret_key = os.environ.get("SECRET_KEY", "christmas-bdes-portfolio-dev-2026")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MESSAGES_FILE = os.path.join(DATA_DIR, "messages.txt")


# ==============================================================================
# PORTFOLIO DATA (Edit everything in this single section!)
# ==============================================================================

PROFILE = {
    # --- Identity & B.Des Positioning ---
    "name": "Suruthi Manju Venkatesh",
    "monogram": "SMV",
    "headline": "Designing joyful objects, purposeful forms, and everyday magic.",
    "role": "Aspiring Product Designer · B.Des Applicant · Maker",
    "class_year": "Class of 2027",
    "school": "[Your School Name]",
    "grade": "Grade 12 · Design Portfolio Track",
    "location": "[Your City, Country]",
    "intended_majors": "B.Des in Product Design (Industrial & Human-Centered Design)",
    "availability": "Preparing Portfolio for B.Des 2027 Admissions & Design Studios",
    "season_badge": "Season's Greetings · Holiday Portfolio Edition 2026",

    # --- Hero Summary ---
    "hero_intro": (
        "I am an aspiring product designer preparing to pursue a Bachelor of Design "
        "(B.Des) in Product Design. I love observing how people interact with everyday "
        "things, sketching bold concepts, and turning simple materials into thoughtful, "
        "delightful prototypes."
    ),

    # --- Interactive Gifts Placed Under the Christmas Tree ---
    "christmas_gifts": [
        {
            "id": "gift-empathy",
            "title": "Human Empathy",
            "color": "red",
            "message": "Every good product starts with listening closely to real people and noticing small daily frustrations.",
        },
        {
            "id": "gift-form",
            "title": "Form & Craft",
            "color": "green",
            "message": "Curves, proportions, and textures should feel effortless in the hand and bring quiet joy to a room.",
        },
        {
            "id": "gift-proto",
            "title": "Rapid Prototyping",
            "color": "cream",
            "message": "Cardboard, clay, foam, and quick sketches teach faster than waiting for the first model to be perfect.",
        },
        {
            "id": "gift-sustain",
            "title": "Sustainable Thinking",
            "color": "berry",
            "message": "Designing modular, repairable objects means less waste and products people treasure for years.",
        },
    ],

    # --- Snapshot Highlights (Quick Signals for B.Des Admissions Juries) ---
    "highlights": [
        {"value": "10+", "label": "Prototypes Made", "note": "Physical & digital concepts"},
        {"value": "4", "label": "Case Studies", "note": "Sketch to working model"},
        {"value": "120+", "label": "Sketchbook Pages", "note": "Form, light & ergonomics"},
        {"value": "B.Des", "label": "Product Design", "note": "2027 Admissions Goal"},
    ],

    # --- About / Design Philosophy ---
    "about_lead": (
        "Great product design feels like a thoughtful gift—surprising at first glance, "
        "and deeply useful every single day."
    ),
    "about_paragraphs": [
        (
            "Ever since I started taking apart everyday objects to see how hinges, grips, "
            "and lids worked, I knew I wanted to design things people actually touch and "
            "use. Preparing for a B.Des in Product Design brings together everything I love: "
            "sketching, problem-solving, visual storytelling, and hands-on making."
        ),
        (
            "My design process begins away from the screen—watching how classmates carry "
            "bottles, organize small desks, or wrap gifts during the holidays. From there "
            "I sketch rapidly, test quick cardboard and clay mockups, gather honest feedback, "
            "and refine proportions until form, comfort, and delight click together."
        ),
    ],

    # --- Core Design Pillars ---
    "pillars": [
        {
            "index": "01",
            "title": "User Empathy",
            "description": (
                "Observing real routines, hand ergonomics, and moments of friction before "
                "drawing the very first line."
            ),
        },
        {
            "index": "02",
            "title": "Form & Function",
            "description": (
                "Balancing playful visual character—color, rhythm, and silhouette—with "
                "practical everyday usability."
            ),
        },
        {
            "index": "03",
            "title": "Material Curiosity",
            "description": (
                "Exploring wood, recycled plastics, paperboard, fabric, and modular joins "
                "that make products repairable and lasting."
            ),
        },
        {
            "index": "04",
            "title": "Iterative Making",
            "description": (
                "Treating every rough model as a question—testing early, learning fast, "
                "and improving with each revision."
            ),
        },
    ],

    # --- Featured Product Design Projects (Full case studies at /projects/<slug>) ---
    "projects": [
        {
            "slug": "ecosip-modular-tumbler",
            "index": "01",
            "title": "EcoSip Modular Tumbler",
            "subtitle": "Ergonomic insulated bottle with swappable grip sleeves and easy-clean lid.",
            "category": "Industrial",
            "year": "2026",
            "role": "Product Designer (Concept & Mockup)",
            "team": "Solo Portfolio Project",
            "duration": "5 Weeks",
            "image": "images/project-ecosip.svg",
            "summary": (
                "Redesigned the student water bottle with a contoured two-finger carry loop, "
                "a washable twist-apart cap that traps zero grime, and festive interchangeable "
                "silicone grip sleeves."
            ),
            "impact": "Tested with 15 student commuters · 93% grip comfort rating",
            "tech_stack": ["Sketching", "Ergonomics", "Clay Mockup", "Color Systems", "CAD Basics"],
            "demo_url": "https://example.com/ecosip-lookbook",
            "github_url": "https://github.com/yourusername/ecosip-design",
            "featured": True,
            "case_study": {
                "problem": (
                    "Most insulated bottles are slippery with cold winter hands, hard to clip "
                    "onto crowded school bags, and hide mold inside tiny flip-straw crevices."
                ),
                "approach": (
                    "I mapped grip pressure points using quick clay cylinders and interviewed "
                    "15 classmates about how they carried and washed their bottles. I then "
                    "sketched 20 silhouette variations before developing a modular 3-piece lid "
                    "and tactile ribbed sleeve."
                ),
                "highlights": [
                    "Added a tapered neck so small and large hands both get a secure grip.",
                    "Replaced narrow straws with a wide twist-open spout that cleans in 10 seconds.",
                    "Designed seasonal sleeve colorways (Holly Red, Pine Green, Frost White).",
                ],
                "outcome": (
                    "Built full-scale foam and clay prototypes for hand-fit reviews. 14 of 15 "
                    "testers preferred the EcoSip grip loop and lid action over their current bottle."
                ),
                "reflection": (
                    "Even a tiny radius change on a handle changes how friendly an object feels. "
                    "Holding physical mockups revealed insights no flat sketch could show."
                ),
            },
        },
        {
            "slug": "deskbloom-organizer",
            "index": "02",
            "title": "DeskBloom Study Organizer",
            "subtitle": "Flat-pack modular bamboo desk caddy for compact student study tables.",
            "category": "Furniture & Space",
            "year": "2026",
            "role": "Industrial & Spatial Designer",
            "team": "Solo Studio Build",
            "duration": "4 Weeks",
            "image": "images/project-deskbloom.svg",
            "summary": (
                "A cheerful, glue-free interlocking desk organizer crafted from thin laser-cut "
                "bamboo sheets that stores sketch pens, sticky notes, cables, and a phone at "
                "the ideal reading angle."
            ),
            "impact": "Assembles in under 90 seconds · Zero screws or glue",
            "tech_stack": ["Paperboard Model", "Orthographic Views", "Joinery", "Bamboo Craft", "Packaging"],
            "demo_url": "https://example.com/deskbloom",
            "github_url": "https://github.com/yourusername/deskbloom-plans",
            "featured": True,
            "case_study": {
                "problem": (
                    "Compact bedroom desks fill up quickly with pens, chargers, and reference "
                    "cards, yet bulky plastic organizers eat up precious drawing space and ship "
                    "in wasteful foam boxes."
                ),
                "approach": (
                    "I studied traditional slot-joinery and tested 6 cardboard templates to "
                    "eliminate fasteners. The angled tray doubles as a phone stand while rear "
                    "notches keep charging cords neatly separated."
                ),
                "highlights": [
                    "Flat-packs into a slim envelope-sized box—cutting shipping volume by ~68%.",
                    "Layered stepped pockets keep tall rulers and short erasers visible at once.",
                    "Designed a joyful festive sleeve so it doubles as a ready-to-gift study kit.",
                ],
                "outcome": (
                    "Exhibited the working scaled prototype at our school Design & Craft Showcase, "
                    "earning enthusiastic feedback from art faculty and parents."
                ),
                "reflection": (
                    "Thinking about packaging at the same time as the product taught me how "
                    "clever geometry saves both materials and user frustration."
                ),
            },
        },
        {
            "slug": "lumistep-lantern",
            "index": "03",
            "title": "LumiStep Bedside Lantern",
            "subtitle": "Warm winter-inspired touch lamp designed for calm nighttime routines.",
            "category": "Interaction",
            "year": "2025",
            "role": "Product & Lighting Concept Designer",
            "team": "Team of 2 (School Design Sprint)",
            "duration": "3 Weeks",
            "image": "images/project-lumistep.svg",
            "summary": (
                "A soft glowing lantern inspired by cozy holiday window lights. Tilt gently "
                "to dim, lift to activate a warm path light, and charge via a magnetic coaster "
                "base—built with zero tiny buttons."
            ),
            "impact": "Finalist · Regional Young Makers Exhibition",
            "tech_stack": ["Storyboarding", "Interaction Design", "Lighting Study", "CMF Board", "Figma"],
            "demo_url": "https://example.com/lumistep",
            "github_url": "https://github.com/yourusername/lumistep-concept",
            "featured": True,
            "case_study": {
                "problem": (
                    "Tiny dark switches on bedside lamps frustrate both sleepy kids and older "
                    "adults trying to turn on a gentle light at night without waking everyone."
                ),
                "approach": (
                    "Inspired by warm Christmas lanterns, I created a weighted frosted diffuser "
                    "with an intuitive gesture: gently press the top dome for warm glow, or tilt "
                    "slightly for a softer amber nightlight."
                ),
                "highlights": [
                    "Crafted a Color-Material-Finish (CMF) board pairing frosted glass, pine base, and red cord.",
                    "Drew step-by-step usage storyboards showing effortless one-handed night use.",
                    "Prototyped translucent paper diffusers to test cozy shadow patterns.",
                ],
                "outcome": (
                    "Selected as a finalist at the Regional Young Makers Exhibition and praised "
                    "for combining emotional warmth with accessible ergonomics."
                ),
                "reflection": (
                    "Product design isn't just about what an object does—it's about how peaceful "
                    "or joyful it makes a moment feel."
                ),
            },
        },
        {
            "slug": "foldkit-solar-light",
            "index": "04",
            "title": "FoldKit Gift Lantern",
            "subtitle": "Origami-inspired flat-folding solar study lamp and gift packaging.",
            "category": "Social Impact",
            "year": "2025",
            "role": "Lead Designer & Community Organizer",
            "team": "Design Club Project (Team of 4)",
            "duration": "6 Weeks",
            "image": "images/project-foldkit.svg",
            "summary": (
                "An affordable foldable paper-and-polymer lantern combining a small solar strip "
                "with origami pleats so it ships completely flat, unfolds in 5 seconds, and "
                "brightens evening study hours."
            ),
            "impact": "40 handmade kits gifted during our Holiday Charity Drive",
            "tech_stack": ["Origami Geometry", "Packaging Design", "Low-Cost Materials", "User Testing"],
            "demo_url": "https://example.com/foldkit",
            "github_url": "https://github.com/yourusername/foldkit-templates",
            "featured": True,
            "case_study": {
                "problem": (
                    "During winter evenings, many younger students in our community drive wanted "
                    "a fun, safe, portable reading light that didn't rely on disposable batteries."
                ),
                "approach": (
                    "Our design club folded 12 origami lampshade structures to find one that "
                    "resisted tearing, diffused LED glare evenly, and tucked flat inside a "
                    "greeting-card-sized festive gift sleeve."
                ),
                "highlights": [
                    "Used bright red-and-green festive folds so each lamp felt special as a holiday gift.",
                    "Created pictorial zero-text folding instructions readable by any age group.",
                    "Organized a weekend wrapping workshop with 22 student volunteers.",
                ],
                "outcome": (
                    "Gifted 40 assembled FoldKit lanterns during our school's Holiday Charity "
                    "Drive, sparking joyful feedback from kids and community coordinators."
                ),
                "reflection": (
                    "Seeing a child's eyes light up when a flat card unfolded into a glowing "
                    "lantern cemented my desire to study Product Design at university."
                ),
            },
        },
    ],

    # --- Design Journal & Essays (Full articles at /writing/<slug>) ---
    "essays": [
        {
            "slug": "why-everyday-objects-feel-effortless",
            "title": "Why Great Everyday Objects Feel Effortless",
            "category": "Design Thinking",
            "date": "December 2026",
            "read_time": "4 min read",
            "excerpt": (
                "Noticing tiny details—mug handles, gift ribbons, and door latches—that "
                "quietly teach more about product design than any textbook."
            ),
            "pull_quote": (
                "When an object feels obvious to hold, it usually means a designer spent "
                "weeks solving a puzzle you never had to notice."
            ),
            "paragraphs": [
                (
                    "My sketchbook doesn't start with futuristic gadgets. It starts with "
                    "ordinary things: a ceramic winter mug that warms my palms evenly, a "
                    "zipper pull I can grab wearing gloves, or a spice jar that pours without "
                    "spilling."
                ),
                (
                    "The more I look closely, the more I realize effortless usability is "
                    "never accidental. It comes from caring about finger clearances, visual "
                    "cues, balance, and emotional comfort."
                ),
                (
                    "Pursuing a B.Des in Product Design excites me because it turns that daily "
                    "curiosity into a disciplined craft—combining ergonomics, sketching, "
                    "materials, and empathy to build objects worth keeping."
                ),
            ],
        },
        {
            "slug": "holiday-wrapping-and-packaging-design",
            "title": "What Christmas Gift Wrapping Taught Me About Packaging Design",
            "category": "Packaging & Materials",
            "date": "December 2026",
            "read_time": "3 min read",
            "excerpt": (
                "Unboxing joy, minimal tape, and sustainable folds—why holiday wrapping "
                "is really a joyful studio exercise in structural packaging."
            ),
            "pull_quote": (
                "The first smile happens before the gift is even opened—packaging sets "
                "the emotional tone of a product."
            ),
            "paragraphs": [
                (
                    "Every December, our living room turns into an accidental packaging studio. "
                    "While wrapping odd-shaped presents for friends, I started experimenting "
                    "with folded kraft sleeves and paper ribbons that needed almost no plastic tape."
                ),
                (
                    "That small holiday habit revealed three timeless lessons in product "
                    "packaging: protection, clarity, and delight. A box should keep its object "
                    "safe, unfold intuitively, and leave behind a sense of care—not a pile of "
                    "unrecyclable clutter."
                ),
                (
                    "Good color storytelling matters too. A crisp trio of red, white, and "
                    "evergreen instantly communicates warmth and celebration before a single "
                    "word is printed."
                ),
            ],
        },
        {
            "slug": "from-rough-sketch-to-working-model",
            "title": "From Rough Napkin Sketch to Working Cardboard Model",
            "category": "Prototyping",
            "date": "November 2026",
            "read_time": "3 min read",
            "excerpt": (
                "Why letting go of perfection in early sketches unlocked faster creativity, "
                "better proportions, and stronger design storytelling."
            ),
            "pull_quote": (
                "Ten messy five-minute prototypes will always beat one timid sketch you "
                "are afraid to erase."
            ),
            "paragraphs": [
                (
                    "When I began building my B.Des portfolio, I tried to make every single "
                    "page look like a finished magazine poster. It slowed me down and kept me "
                    "stuck on safe ideas."
                ),
                (
                    "Everything changed the afternoon I grabbed scrap cardboard, masking tape, "
                    "and a bright red marker to mock up DeskBloom in twenty minutes. Holding "
                    "it on my real desk immediately exposed a wobbly tray angle I had missed "
                    "in hours of drawing."
                ),
                (
                    "Now I celebrate visible process: loose ideation sheets, annotated "
                    "ergonomic studies, failed folds, and refined final forms—because design "
                    "is ultimately a conversation between hands, eyes, and people."
                ),
            ],
        },
    ],

    # --- Leadership & Creative Community ---
    "leadership": [
        {
            "period": "2025 — Present",
            "role": "President & Studio Lead",
            "organization": "School Art, Craft & Product Design Club",
            "summary": (
                "Leading 50+ student makers in weekly sketching jams, cardboard prototyping "
                "challenges, color-theory critiques, and our annual Design & Craft Showcase."
            ),
            "impact": "50+ active makers · 14 studio sessions",
        },
        {
            "period": "2024 — Present",
            "role": "Lead Organizer",
            "organization": "Holiday Gift & Handmade Kit Charity Drive",
            "summary": (
                "Coordinated student volunteers to design, wrap, and deliver 40+ festive "
                "study & craft kits (including FoldKit lanterns) to younger students in our community."
            ),
            "impact": "40+ holiday kits gifted",
        },
        {
            "period": "2025 — 2026",
            "role": "Peer Mentor — Sketching & Visualization",
            "organization": "Student Creative Commons",
            "summary": (
                "Helping beginners gain confidence with perspective drawing, shading, "
                "moodboards, and assembling their first B.Des / design portfolio layouts."
            ),
            "impact": "80+ mentoring hours",
        },
    ],

    # --- Academics & B.Des Preparation ---
    "academics": {
        "gpa": "B.Des Product Design Track · 2027 Applicant",
        "standing": "Preparing for NID / UCEED & Global Design Studio Portfolios",
        "coursework": [
            "Fine Arts & Visual Design",
            "Physics (Mechanics & Materials)",
            "Mathematics & Geometry",
            "Drafting & Perspective",
            "English & Storytelling",
            "Computer Applications",
        ],
        "interests": [
            "Industrial & Consumer Products",
            "Ergonomics & Human Factors",
            "Sustainable Gift & Packaging Design",
            "Lighting, Furniture & Spatial Forms",
        ],
    },

    # --- Honors & Recognition ---
    "honors": [
        {"year": "2026", "title": "Best Prototype & Craftsmanship", "org": "School Design & Craft Showcase", "scope": "School"},
        {"year": "2026", "title": "Community Holiday Drive Award", "org": "Student Service Council", "scope": "Community"},
        {"year": "2025", "title": "Finalist — Young Makers Exhibition", "org": "Regional Creative Youth Forum", "scope": "Regional"},
        {"year": "2025", "title": "Excellence in Sketchbook Observation", "org": "Visual Arts Department", "scope": "School"},
        {"year": "2024", "title": "Merit Prize — Eco Packaging Challenge", "org": "Inter-School Design Fest", "scope": "Inter-School"},
    ],

    # --- Grouped Product Design Capabilities ---
    "skill_groups": [
        {
            "title": "Design Thinking & Research",
            "description": "Turning everyday observations into clear product opportunities.",
            "skills": ["User Interviews", "Empathy Mapping", "Ergonomic Study", "Journey Mapping", "Problem Framing", "Moodboarding"],
        },
        {
            "title": "Sketching, Form & Prototyping",
            "description": "Bringing ideas alive with hands-on models and 3D thinking.",
            "skills": ["Product Sketching", "Perspective Views", "Cardboard Mockups", "Clay & Foam Models", "Origami / Packaging", "Basic CAD / Blender"],
        },
        {
            "title": "Visual, Color & Digital Craft",
            "description": "Presenting concepts with strong colour harmony and clarity.",
            "skills": ["Color Theory (CMF)", "Typography", "Storyboarding", "Figma Basics", "Portfolio Layouts", "HTML / CSS / Flask"],
        },
    ],

    # --- Social & Contact ---
    "socials": {
        "email": "suruthi.design@example.com",
        "github": "https://github.com/yourusername",
        "linkedin": "https://linkedin.com/in/yourusername",
    },

    "year": datetime.now().year,
}


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================

def get_project_categories():
    """Return ordered unique project categories for the filter bar."""
    seen = []
    for project in PROFILE["projects"]:
        category = project["category"]
        if category not in seen:
            seen.append(category)
    return seen


def find_project(slug):
    """Return (project, next_project) tuple matching slug, or (None, None)."""
    projects = PROFILE["projects"]
    for i, project in enumerate(projects):
        if project["slug"] == slug:
            next_project = projects[(i + 1) % len(projects)]
            return project, next_project
    return None, None


def find_essay(slug):
    """Return (essay, next_essay) tuple matching slug, or (None, None)."""
    essays = PROFILE["essays"]
    for i, essay in enumerate(essays):
        if essay["slug"] == slug:
            next_essay = essays[(i + 1) % len(essays)]
            return essay, next_essay
    return None, None


@app.context_processor
def inject_profile():
    return {"profile": PROFILE}


# ==============================================================================
# ROUTES
# ==============================================================================

@app.route("/")
def home():
    """Render the festive B.Des Product Design portfolio homepage."""
    return render_template(
        "index.html",
        categories=get_project_categories(),
    )


@app.route("/projects/<slug>")
def project_detail(slug):
    """Render an in-depth Product Design case study page."""
    project, next_project = find_project(slug)
    if project is None:
        abort(404)
    return render_template(
        "project_detail.html",
        project=project,
        next_project=next_project,
    )


@app.route("/writing/<slug>")
def essay_detail(slug):
    """Render a clean reading page for a design reflection essay."""
    essay, next_essay = find_essay(slug)
    if essay is None:
        abort(404)
    return render_template(
        "essay_detail.html",
        essay=essay,
        next_essay=next_essay,
    )


@app.route("/resume")
def resume():
    """Render a print-ready B.Des Design Resume / CV page."""
    return render_template("resume.html")


@app.route("/api/portfolio")
def api_portfolio():
    """Expose a structured JSON representation of the portfolio."""
    return jsonify({
        "name": PROFILE["name"],
        "headline": PROFILE["headline"],
        "school": PROFILE["school"],
        "class_year": PROFILE["class_year"],
        "intended_majors": PROFILE["intended_majors"],
        "highlights": PROFILE["highlights"],
        "projects": [
            {
                "slug": p["slug"],
                "title": p["title"],
                "category": p["category"],
                "year": p["year"],
                "role": p["role"],
                "tech_stack": p["tech_stack"],
                "impact": p["impact"],
                "detail_url": url_for("project_detail", slug=p["slug"], _external=False),
            }
            for p in PROFILE["projects"]
        ],
        "essays": [
            {
                "slug": e["slug"],
                "title": e["title"],
                "category": e["category"],
                "date": e["date"],
                "read_time": e["read_time"],
                "detail_url": url_for("essay_detail", slug=e["slug"], _external=False),
            }
            for e in PROFILE["essays"]
        ],
        "honors": PROFILE["honors"],
    })


@app.route("/contact", methods=["POST"])
def contact():
    """Validate, log, and persist contact form submissions."""
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    topic = request.form.get("topic", "General Inquiry").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        flash("Please complete your name, email address, and message before sending.", "error")
        return redirect(url_for("home") + "#contact")

    if "@" not in email or "." not in email.split("@")[-1]:
        flash("Please enter a valid email address so I can reply to you.", "error")
        return redirect(url_for("home") + "#contact")

    if len(message) < 10:
        flash("Please share a brief note (at least 10 characters) so I have context.", "error")
        return redirect(url_for("home") + "#contact")

    os.makedirs(DATA_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"=== Contact Submission ({timestamp}) ===\n"
        f"Name:  {name}\n"
        f"Email: {email}\n"
        f"Topic: {topic}\n"
        f"Message:\n{message}\n"
        f"{'=' * 48}\n\n"
    )

    print("\n" + entry)
    with open(MESSAGES_FILE, "a", encoding="utf-8") as file:
        file.write(entry)

    flash(
        "Message Sent! Happy Holidays and thank you for reaching out — I'll reply soon!",
        "success",
    )
    return redirect(url_for("home") + "#contact")


@app.errorhandler(404)
def page_not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
