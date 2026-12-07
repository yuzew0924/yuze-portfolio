PROJECTS = {
    "calendar-agent": {
        "title": "Calendar Agent",
        "summary": "A conversational assistant for building conflict-free weekly schedules.",
        "live": "https://courseschedulepilot.vercel.app",
        "github": "https://github.com/yuzew0924/Course-Schedule-Pilot",
        "approach": "I built the scheduling workflow around two separate decisions: which combinations are possible, and which of those combinations best fit the student's preferences.",
        "tradeoff": "A compact timetable can reduce trips to campus, while a spread-out week can leave more time between classes. The comparison below uses the same three sample courses.",
    },
    "uw-major-advisor": {
        "title": "UW Major Advisor",
        "summary": "A UW admissions and degree-planning assistant with answers grounded in cited sources.",
        "live": "https://uw-major-advisor.streamlit.app/",
        "github": "https://github.com/yuzew0924/uw-major-advisor",
        "approach": "I wanted to make it easier to find UW requirements scattered across multiple pages. I built a retrieval-augmented assistant that brings relevant university guidance into the answer.",
        "tradeoff": "Summaries make requirements easier to scan. A source beside the answer lets students check the exact wording and any program-specific exceptions.",
    },
    "jobfolio": {
        "title": "Jobfolio",
        "summary": "A tracker that keeps job applications organized in one place.",
        "live": "https://jobfolio-tracker.vercel.app/",
        "github": "https://github.com/yuzew0924/JobTracker",
        "approach": "Jobfolio gives each application a place in a single, organized job search.",
    },
    "lunar-phase-classification": {
        "title": "Lunar Phase Classification",
        "summary": "A comparison of a custom CNN and ResNet-18 across seven lunar phases.",
        "github": "https://github.com/yuzew0924/lunar-phase-classification",
        "approach": "I trained a small convolutional network and compared it with transfer learning using ResNet-18 on the same classification task.",
        "tradeoff": "The photo below is a separate example scored offline with the project's published custom CNN. A model score describes the model's output for this image.",
    },
    "heart-disease-analysis": {
        "title": "Heart Disease Analysis",
        "summary": "Exploratory data analysis and model comparison using clinical variables.",
        "github": "https://github.com/yuzew0924/heart-disease-analysis",
        "approach": "I explored patterns in the dataset and compared classification models on the prediction task.",
    },
}

SCHEDULES = (
    {
        "title": "Spread out",
        "note": "4 campus days · no back-to-back classes",
        "rows": (("9 AM", "CS", "", "CS", "", ""), ("11 AM", "", "Math", "", "Math", ""), ("1 PM", "", "", "", "Lab", "")),
    },
    {
        "title": "Fewer campus days",
        "note": "2 campus days · one longer day",
        "rows": (("9 AM", "CS", "", "CS", "", ""), ("11 AM", "Math", "", "Math", "", ""), ("1 PM", "", "", "Lab", "", "")),
    },
)
