PROJECTS = {
    "calendar-agent": {
        "tags": ('Scheduling', 'Constraint solving'),
        "title": "Course Schedule Pilot",
        "summary": "A UW course planner for comparing conflict-free schedules around existing commitments.",
        "live": "https://courseschedulepilot.vercel.app",
        "github": "https://github.com/yuzew0924/Course-Schedule-Pilot",
        "approach": "I built a React and FastAPI planner that filters class section combinations for conflicts, availability, and course dependencies. It ranks valid schedules by start times, gaps between classes, and compactness.",
        "tradeoff": "These two illustrative schedules use the same three courses. Two campus days leave longer gaps between meetings. Placing meetings closer together requires a third campus day.",
    },
    "uw-major-advisor": {
        "tags": ('LLM', 'RAG', 'UW data'),
        "title": "UW Major Advisor",
        "summary": "A UW admissions and degree-planning assistant with answers grounded in cited sources.",
        "live": "https://uw-major-advisor.streamlit.app/",
        "github": "https://github.com/yuzew0924/uw-major-advisor",
        "approach": "I collect official UW admissions and requirements pages, split them into passages, and index them with FAISS. The assistant retrieves relevant passages and sends them to GPT-4o mini as context for a cited answer.",
        "tradeoff": "The assistant answers from the retrieved passages. When they do not support a reliable answer, the prompt asks it to say so. Inline citations let students check the wording and exceptions on the official page.",
    },
    "jobfolio": {
        "tags": ('Web app', 'Supabase'),
        "title": "Jobfolio",
        "summary": "A tracker that keeps job applications organized in one place.",
        "live": "https://jobfolio-tracker.vercel.app/",
        "github": "https://github.com/yuzew0924/JobTracker",
        "approach": "I model each application as a job record with a status, notes, and optional résumé and cover-letter attachments. The job detail view includes a document preview.",
        "tradeoff": "The app requires an authenticated session for job actions. Supabase row-level security scopes records to their owner, and job files live in a private storage bucket.",
    },
    "study-spot": {
        "tags": ("UW campus", "Study spaces"),
        "title": "Study Spot",
        "summary": "A project for finding study spaces on the University of Washington campus.",
        "approach": "Study Spot helps UW students find campus study locations that fit their preferences.",
    },
    "lunar-phase-classification": {
        "tags": ('CNN', 'ResNet-18', 'Image classification'),
        "title": "Lunar Phase Classification",
        "summary": "A comparison of a custom CNN and ResNet-18 across seven lunar phases.",
        "github": "https://github.com/yuzew0924/lunar-phase-classification",
        "approach": "I compared a CNN trained from scratch with fine-tuned ResNet-18 on stratified splits of 1,297 images. The seven labels are first quarter, full moon, gibbous moon, last quarter, new moon, waning crescent, and waxing crescent.",
        "tradeoff": "ResNet-18 reached 87.18% test accuracy, versus 64.10% for the custom CNN. ResNet-18 predicted full moon for 28% of waning crescents and 11% of gibbous moons in the test split. The photograph above was scored separately with the custom CNN checkpoint.",
    },
    "heart-disease-analysis": {
        "tags": ('Exploratory analysis', 'Classification'),
        "title": "Heart Disease Analysis",
        "summary": "Exploratory data analysis and model comparison using clinical variables.",
        "github": "https://github.com/yuzew0924/heart-disease-analysis",
        "approach": "I explored patterns in the dataset and compared classification models on the prediction task.",
    },
}

SCHEDULES = (
    {
        "title": "Fewer campus days",
        "note": "2 campus days · longer breaks",
        "rows": (
            ("9 AM", "CS", "", "CS", "", ""),
            ("10 AM", "", "", "", "", ""),
            ("11 AM", "", "", "", "", ""),
            ("12 PM", "Math", "", "Math", "", ""),
            ("1 PM", "", "", "", "", ""),
            ("2 PM", "", "", "", "", ""),
            ("3 PM", "", "", "Lab", "", ""),
        ),
    },
    {
        "title": "Fewer gaps",
        "note": "3 campus days · back-to-back lectures",
        "rows": (
            ("9 AM", "CS", "", "CS", "", ""),
            ("10 AM", "Math", "", "Math", "", ""),
            ("11 AM", "", "", "", "", ""),
            ("12 PM", "", "", "", "", ""),
            ("1 PM", "", "", "", "", ""),
            ("2 PM", "", "", "", "", ""),
            ("3 PM", "", "", "", "", "Lab"),
        ),
    },
)
