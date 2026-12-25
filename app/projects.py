PROJECTS = {
    "calendar-agent": {
        "title": "Course Schedule Pilot",
        "summary": "Compare conflict-free UW class schedules, ranked around the way you want your week to look.",
        "live": "https://courseschedulepilot.vercel.app",
        "github": "https://github.com/yuzew0924/Course-Schedule-Pilot",
        "role": "Solo developer",
        "stack": "React · TypeScript · FastAPI · OpenAI API",
        "kind": "Personal project",
        "overview": (
            "One UW course can come with several lectures, quiz sections, and labs, and some of them only "
            "work together. Comparing every combination by hand is slow, and it is easy to miss a conflict or "
            "a better option."
        ),
        "method": (
            "Students enter sections by hand or upload a screenshot, then describe their preferences in "
            "English or Chinese. AI turns both into structured data that students can review before anything "
            "is generated. A rule-based solver then removes conflicts, closed sections, and invalid pairings, "
            "and scores what is left on start time, time of day, gaps, and days off. AI reads the input, but "
            "it never decides which schedules are valid.",
        ),
        "flow": ("Courses + preferences", "Conflict check", "Ranked schedules"),
        "example": {
            "template": "schedule_sample.html",
            "heading": "Try the demo",
            "caption": "Schedule Options · repository sample data",
        },
    },
    "uw-major-advisor": {
        "title": "UW Major Advisor",
        "summary": (
            "Find answers to UW major admissions and prerequisite questions, with links to the original "
            "university sources."
        ),
        "live": "https://uw-major-advisor.streamlit.app/",
        "github": "https://github.com/yuzew0924/uw-major-advisor",
        "role": "Solo developer",
        "stack": "Python · FAISS · OpenAI API · Streamlit",
        "kind": "Personal project",
        "overview": (
            "UW admission requirements are spread across school and department pages. That makes it hard to "
            "compare majors, or to confirm whether one course counts toward a specific program. The advisor "
            "covers seven majors: Informatics, CSE, ACMS, HCDE, Statistics, AMATH, and Math."
        ),
        "method": (
            "I collect official UW admissions pages, split them into 109 short passages, and index them with "
            "FAISS. For each question, the app retrieves the most relevant passages and asks GPT-4o mini to "
            "answer only from them, with citations. If a question does not name a major, the app asks which "
            "one. If the sources do not settle the answer, it says so and points students to an advisor.",
        ),
        "flow": ("UW pages", "Retrieval", "Cited answer"),
        "example": {
            "template": "streamlit_embed.html",
            "heading": "Try the demo",
        },
    },
    "jobfolio": {
        "title": "Jobfolio",
        "summary": "Keep every job application, and the exact resume you sent with it, in one private place.",
        "live": "https://jobfolio-tracker.vercel.app/",
        "github": "https://github.com/yuzew0924/JobTracker",
        "role": "Developer",
        "stack": "Next.js · TypeScript · Supabase",
        "kind": "Personal project",
        "overview": (
            "When you tailor a resume for every application, it is easy to lose track of which version went "
            "where. Jobfolio keeps the status, notes, dates, and documents for each job together, so you can "
            "find what you sent before an interview."
        ),
        "method": (
            "Each application is a record with its own status, notes, resume, and cover letter. PostgreSQL "
            "row-level security limits every record to the person who created it. Files stay in a private "
            "storage bucket and open through links that expire, and both PDF and DOCX files can be previewed "
            "in the app.",
        ),
        "flow": ("Job record", "Attached documents", "Private preview"),
        "example": {
            "template": "jobfolio_sample.html",
            "heading": "Try the demo",
            "caption": "My Jobs and document cards · sample records",
        },
    },
    "study-spot": {
        "title": "Study Spot",
        "summary": "Describe the study space you need and get UW library spots that meet your requirements.",
        "live": "https://find-your-study-spot.streamlit.app/",
        "github": "https://github.com/ashkeyz-dev/search-rec-system",
        "role": "Search, ranking, and evaluation",
        "stack": "Python · BM25 · Streamlit",
        "kind": "Course project",
        "overview": (
            "Details such as capacity, outlets, screens, and opening hours are spread across several UW "
            "library pages. Study Spot brings 76 spaces from 12 library locations into one search, and "
            "separates what you need from what would be nice to have."
        ),
        "method": (
            "The app reads a plain-English request and pulls out the location, group size, and features. It "
            "removes spaces that miss a requirement, then ranks the rest by BM25 text relevance and matching "
            "preferences. Unknown details never count as a match.",
            "We compared three versions on 14 test scenarios. With keyword search alone, 41 of the 70 "
            "top-five results broke a requirement; with filtering, none did. On the four scenarios with "
            "preferences, ranking by preference raised the average match from 85% to 100%.",
        ),
        "flow": ("Request", "Required filters", "Preference ranking"),
        "example": {
            "template": "streamlit_embed.html",
            "heading": "Try the demo",
        },
    },
    "lunar-phase-classification": {
        "title": "Lunar Phase Classification",
        "summary": (
            "Can a neural network name the phase of the moon from a photo? I compared one built from scratch "
            "with a pretrained model."
        ),
        "github": "https://github.com/yuzew0924/lunar-phase-classification",
        "role": "Solo developer",
        "stack": "Python · PyTorch · scikit-learn",
        "kind": "Personal project",
        "overview": (
            "I photograph the night sky, so I wanted to see how well a model could tell lunar phases apart. "
            "The dataset has 1,297 images in seven classes, but it is uneven: 573 full moons and only 18 new "
            "moons."
        ),
        "method": (
            "Both models used the same 70/15/15 split. The custom CNN learned from scratch, while ResNet-18 "
            "started from ImageNet weights and gave rare phases more weight during training.",
            "The most useful result was a mistake. The CNN missed every waning crescent. Its training images "
            "were randomly flipped left to right, which makes a waning crescent look like a waxing one while "
            "keeping the old label. That likely contributed to the misses, and the ResNet-18 setup did not "
            "use flips.",
        ),
        "flow": ("Moon photos", "Two models", "Error analysis"),
        "example": {
            "template": "notebook_sample.html",
            "heading": "See the results",
            "caption": "Notebook output · held-out test set of 195 images",
            "figures": [
                (
                    "lunar-cnn.webp",
                    "Custom CNN confusion matrix",
                    "https://github.com/yuzew0924/lunar-phase-classification/blob/main/CNN.ipynb",
                ),
                (
                    "lunar-resnet18.webp",
                    "ResNet-18 normalized confusion matrix",
                    "https://github.com/yuzew0924/lunar-phase-classification/blob/main/ResNet18.ipynb",
                ),
            ],
            "headers": ("Metric", "Custom CNN", "ResNet-18"),
            "rows": [
                ("Test accuracy", "64.1%", "87.2%"),
                ("Waning crescents found", "0 of 18", "12 of 18"),
            ],
        },
    },
    "heart-disease-analysis": {
        "title": "Heart Disease Analysis",
        "summary": (
            "Which clinical measurements are most closely linked to heart disease, and how well can simple "
            "models use them?"
        ),
        "github": "https://github.com/yuzew0924/heart-disease-analysis",
        "role": "Data analysis",
        "stack": "Python · pandas · scikit-learn",
        "kind": "Data analysis",
        "overview": (
            "This project explores 270 patient records with 13 clinical variables, including age, chest pain "
            "type, and maximum heart rate. I looked for the variables most strongly associated with heart "
            "disease, then tested whether four common models could predict it."
        ),
        "method": (
            "I compared each variable between patients with and without heart disease, then trained four "
            "classifiers on 80% of the records. Three were tuned with five-fold cross-validation, and all "
            "four were tested on the remaining 20%.",
            "The linear SVM scored highest, but it classified only one more patient correctly than logistic "
            "regression. With 54 test patients, that is too close to call a clear winner.",
            "For learning only. Not for medical use.",
        ),
        "flow": ("Patient records", "Variable analysis", "Model comparison"),
        "example": {
            "template": "notebook_sample.html",
            "heading": "See the results",
            "caption": "Notebook output · held-out test set of 54 patients",
            "figures": [
                (
                    "heart-vessels.webp",
                    "Heart disease proportion by number of vessels seen on fluoroscopy",
                    "https://github.com/yuzew0924/heart-disease-analysis/blob/main/Heart_Disease.ipynb",
                ),
                (
                    "heart-roc.webp",
                    "ROC curve comparison for the four classifiers",
                    "https://github.com/yuzew0924/heart-disease-analysis/blob/main/Heart_Disease.ipynb",
                ),
            ],
            "headers": ("Model", "Accuracy", "Recall"),
            "rows": [
                ("SVM", "87.0%", "91.7%"),
                ("Logistic regression", "85.2%", "87.5%"),
                ("Decision tree", "81.5%", "87.5%"),
                ("Random forest", "81.5%", "83.3%"),
            ],
        },
    },
}
