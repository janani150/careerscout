# careerscout

```text
AI-Career-Opportunity-Discovery/
│
├── frontend/                  # React Frontend
│   ├── public/
│   │   └── favicon.ico
│   │
│   ├── src/
│   │   ├── assets/
│   │   │   ├── images/
│   │   │   └── icons/
│   │   │
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   ├── JobCard.jsx
│   │   │   ├── JobList.jsx
│   │   │   ├── ResumeUpload.jsx
│   │   │   ├── MatchScore.jsx
│   │   │   ├── SkillGap.jsx
│   │   │   └── Loading.jsx
│   │   │
│   │   ├── pages/
│   │   │   ├── Login.jsx
│   │   │   ├── Register.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Jobs.jsx
│   │   │   ├── JobDetails.jsx
│   │   │   ├── Profile.jsx
│   │   │   ├── Resume.jsx
│   │   │   ├── Recommendations.jsx
│   │   │   └── Applications.jsx
│   │   │
│   │   ├── services/
│   │   │   └── api.js
│   │   │
│   │   ├── context/
│   │   │   └── AuthContext.jsx
│   │   │
│   │   ├── hooks/
│   │   │   └── useAuth.js
│   │   │
│   │   ├── routes/
│   │   │   └── AppRoutes.jsx
│   │   │
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   │
│   ├── package.json
│   └── vite.config.js
│
├── backend/                   # Flask Backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config/
│   │   │   └── config.py
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── job.py
│   │   │   ├── company.py
│   │   │   ├── resume.py
│   │   │   └── application.py
│   │   ├── routes/
│   │   │   ├── auth_routes.py
│   │   │   ├── user_routes.py
│   │   │   ├── job_routes.py
│   │   │   ├── resume_routes.py
│   │   │   ├── recommendation_routes.py
│   │   │   └── application_routes.py
│   │   ├── services/
│   │   │   ├── resume_service.py
│   │   │   ├── recommendation_service.py
│   │   │   └── application_service.py
│   │   ├── scraper/
│   │   │   ├── base_scraper.py
│   │   │   ├── company_scraper.py
│   │   │   ├── scraper_manager.py
│   │   │   └── cleaners.py
│   │   ├── ai/
│   │   │   ├── resume_parser.py
│   │   │   ├── skill_extractor.py
│   │   │   ├── job_matcher.py
│   │   │   └── skill_gap.py
│   │   ├── utils/
│   │   │   ├── auth.py
│   │   │   ├── validators.py
│   │   │   └── helpers.py
│   │   └── extensions.py
│   │
│   ├── migrations/
│   ├── tests/
│   ├── requirements.txt
│   ├── run.py
│   └── .env
│
├── database/
│   ├── schema.sql
│   └── seed_data.sql
│
├── scraper_data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   ├── project_report.docx
│   ├── literature_survey/
│   ├── diagrams/
│   │   ├── system_architecture.png
│   │   ├── use_case.png
│   │   ├── er_diagram.png
│   │   ├── data_flow_diagram.png
│   │   └── sequence_diagram.png
│   └── screenshots/
│
├── .gitignore
├── README.md
└── LICENSE
```




























```text



CareerScout-AI/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── context/
│   │   ├── hooks/
│   │   ├── utils/
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
│
├── backend/
│   │
│   ├── app/
│   │   │
│   │   ├── __init__.py
│   │   ├── config.py
│   │   │
│   │   ├── extensions/
│   │   │   ├── __init__.py
│   │   │   ├── mongo.py
│   │   │   └── jwt.py
│   │   │
│   │   ├── database/
│   │   │   ├── __init__.py
│   │   │   ├── indexes.py
│   │   │   ├── validators.py
│   │   │   └── seed.py
│   │   │
│   │   ├── documents/
│   │   │   ├── __init__.py
│   │   │   ├── user_document.py
│   │   │   ├── company_document.py
│   │   │   ├── job_document.py
│   │   │   ├── resume_document.py
│   │   │   ├── match_document.py
│   │   │   ├── application_document.py
│   │   │   └── scraping_source_document.py
│   │   │
│   │   ├── repositories/
│   │   │   ├── __init__.py
│   │   │   ├── user_repository.py
│   │   │   ├── company_repository.py
│   │   │   ├── job_repository.py
│   │   │   ├── resume_repository.py
│   │   │   ├── match_repository.py
│   │   │   ├── application_repository.py
│   │   │   └── scraping_source_repository.py
│   │   │
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── auth_routes.py
│   │   │   ├── user_routes.py
│   │   │   ├── company_routes.py
│   │   │   ├── job_routes.py
│   │   │   ├── resume_routes.py
│   │   │   ├── recommendation_routes.py
│   │   │   ├── application_routes.py
│   │   │   └── admin_routes.py
│   │   │
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py
│   │   │   ├── user_service.py
│   │   │   ├── company_service.py
│   │   │   ├── job_service.py
│   │   │   ├── resume_service.py
│   │   │   ├── recommendation_service.py
│   │   │   ├── application_service.py
│   │   │   └── scraping_service.py
│   │   │
│   │   ├── modules/
│   │   │   ├── scraper/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── source_checker.py
│   │   │   │   ├── robots_checker.py
│   │   │   │   ├── ethical_scraper.py
│   │   │   │   ├── requests_scraper.py
│   │   │   │   ├── playwright_scraper.py
│   │   │   │   ├── job_extractor.py
│   │   │   │   └── job_normalizer.py
│   │   │   │
│   │   │   ├── resume_parser/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── pdf_parser.py
│   │   │   │   ├── docx_parser.py
│   │   │   │   ├── text_cleaner.py
│   │   │   │   └── skill_extractor.py
│   │   │   │
│   │   │   └── ai_engine/
│   │   │       ├── __init__.py
│   │   │       ├── model_loader.py
│   │   │       ├── embeddings.py
│   │   │       ├── similarity.py
│   │   │       ├── skill_matcher.py
│   │   │       ├── recommendation.py
│   │   │       └── explanation.py
│   │   │
│   │   ├── middleware/
│   │   │   ├── __init__.py
│   │   │   ├── auth_middleware.py
│   │   │   └── admin_middleware.py
│   │   │
│   │   ├── utils/
│   │   │   ├── __init__.py
│   │   │   ├── serializers.py
│   │   │   ├── validators.py
│   │   │   ├── responses.py
│   │   │   ├── file_handler.py
│   │   │   └── constants.py
│   │   │
│   │   └── errors/
│   │       ├── __init__.py
│   │       └── handlers.py
│   │
│   ├── storage/
│   │   └── .gitkeep
│   │
│   ├── scripts/
│   │   ├── create_indexes.py
│   │   └── seed_database.py
│   │
│   ├── tests/
│   │   ├── conftest.py
│   │   ├── test_auth.py
│   │   ├── test_users.py
│   │   ├── test_jobs.py
│   │   ├── test_resumes.py
│   │   ├── test_recommendations.py
│   │   ├── test_applications.py
│   │   └── test_scraper.py
│   │
│   ├── .env
│   ├── .env.example
│   ├── .gitignore
│   ├── requirements.txt
│   ├── run.py
│   └── README.md
│
├── docs/
│   ├── database_schema.md
│   ├── api_documentation.md
│   ├── team_integration.md
│   └── scraping_ethics.md
│
└── README.md
```
