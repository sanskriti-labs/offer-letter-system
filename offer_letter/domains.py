"""Domain-specific role mappings and responsibilities."""

from dataclasses import dataclass
from typing import List


@dataclass
class DomainConfig:
    """Configuration for each internship domain."""
    domain: str
    role_title: str
    short_role: str
    responsibilities: List[str]
    additional_responsibilities: List[str]


DOMAIN_CONFIGS: dict[str, DomainConfig] = {
    "Full Stack Development": DomainConfig(
        domain="Full Stack Development",
        role_title="Associate Full Stack Engineer",
        short_role="Full Stack Engineer",
        responsibilities=[
            "Design, develop, and maintain scalable web applications using modern frontend frameworks (React, Vue.js, Angular) and backend technologies (Node.js, Python, Java).",
            "Build responsive and intuitive user interfaces with HTML, CSS, JavaScript/TypeScript, and modern component libraries.",
            "Implement RESTful APIs and GraphQL endpoints to support frontend functionality and ensure seamless data flow.",
            "Design and optimize database schemas using SQL and NoSQL databases (PostgreSQL, MySQL, MongoDB, Redis) with efficient querying.",
            "Ensure application security, performance, and cross-platform compatibility through best practices and testing.",
            "Collaborate with cross-functional teams to define, design, and ship new features following agile methodologies.",
        ],
        additional_responsibilities=[
            "Optimize application performance through code splitting, lazy loading, and efficient state management.",
            "Stay updated with the latest full stack technologies, frameworks (Next.js, NestJS), and industry best practices.",
        ]
    ),

    "Data Science": DomainConfig(
        domain="Data Science",
        role_title="Associate Data Science Engineer",
        short_role="Data Science Engineer",
        responsibilities=[
            "Collect, clean, and preprocess large datasets from various sources to ensure data quality and integrity.",
            "Build and deploy machine learning models using Python, scikit-learn, TensorFlow, or PyTorch for predictive analytics.",
            "Perform exploratory data analysis (EDA) and statistical analysis to extract actionable insights and support decision-making.",
            "Create data visualizations and dashboards using tools like Matplotlib, Seaborn, Plotly, or Tableau to present findings.",
            "Implement data pipelines and ETL processes using SQL, Pandas, and Apache Spark for efficient data transformation.",
            "Document model development processes, assumptions, and results for reproducibility and knowledge sharing.",
        ],
        additional_responsibilities=[
            "Monitor model performance in production and implement retraining strategies to maintain accuracy over time.",
            "Stay updated with the latest data science techniques, algorithms, and tools in the rapidly evolving AI/ML landscape.",
        ]
    ),

    "AI / Machine Learning": DomainConfig(
        domain="AI / Machine Learning",
        role_title="Associate AI/ML Engineer",
        short_role="AI/ML Engineer",
        responsibilities=[
            "Design, train, and optimize machine learning models and deep neural networks using TensorFlow, PyTorch, or Keras.",
            "Implement natural language processing (NLP) solutions using transformers, BERT, GPT, or spaCy for text analysis and understanding.",
            "Build computer vision applications using OpenCV, CNNs, and pre-trained models for image classification, object detection, and segmentation.",
            "Develop and deploy AI-powered APIs and microservices using Flask, FastAPI, or Django for model serving.",
            "Optimize model inference performance through quantization, pruning, and efficient deployment strategies (TensorRT, ONNX).",
            "Conduct experiments and A/B testing to evaluate model performance and iterate on improvements systematically.",
        ],
        additional_responsibilities=[
            "Implement MLOps practices including version control (DVC), CI/CD pipelines, and monitoring for production ML systems.",
            "Stay updated with the latest research in AI/ML, including foundation models, prompt engineering, and edge deployment techniques.",
        ]
    ),

    "Software Development": DomainConfig(
        domain="Software Development",
        role_title="Associate Software Engineer",
        short_role="Software Engineer",
        responsibilities=[
            "Design, develop, and maintain software applications using modern programming languages (Python, Java, C++, JavaScript).",
            "Write clean, efficient, and well-documented code following software engineering best practices and design patterns.",
            "Implement software solutions across the full development lifecycle, from requirements gathering to deployment and maintenance.",
            "Build and consume APIs, integrate third-party services, and ensure proper error handling and logging.",
            "Perform code reviews, unit testing, and debugging to ensure software quality and reliability.",
            "Collaborate with teams in agile environments, participating in sprint planning, standups, and retrospectives.",
        ],
        additional_responsibilities=[
            "Optimize application performance, identify bottlenecks, and implement improvements for scalability and user experience.",
            "Stay updated with emerging software development trends, tools, and methodologies to continuously improve technical skills.",
        ]
    ),

    "Backend Development": DomainConfig(
        domain="Backend Development",
        role_title="Associate Backend Engineer",
        short_role="Backend Engineer",
        responsibilities=[
            "Design, develop, and maintain scalable server-side applications and RESTful APIs using modern backend technologies (Node.js, Python, Java, Go, etc.).",
            "Implement robust database solutions using SQL and NoSQL databases (PostgreSQL, MySQL, MongoDB, Redis) with optimized queries and data modeling.",
            "Build and maintain microservices architecture, ensuring high availability, fault tolerance, and system reliability.",
            "Write clean, efficient, and well-documented backend code following best practices, design patterns, and security standards.",
            "Implement authentication, authorization, and security mechanisms to protect APIs and sensitive data.",
            "Participate in code reviews, performance optimization, debugging, and troubleshooting of backend systems.",
        ],
        additional_responsibilities=[
            "Monitor application performance, implement logging solutions, and optimize server response times and database queries.",
            "Stay updated with the latest backend technologies, frameworks, and industry best practices.",
        ]
    ),

    "Frontend Development": DomainConfig(
        domain="Frontend Development",
        role_title="Associate Frontend Engineer",
        short_role="Frontend Engineer",
        responsibilities=[
            "Design and develop responsive, accessible user interfaces using modern frontend frameworks (React, Vue.js, Angular, Svelte).",
            "Implement pixel-perfect designs from Figma/Sketch using HTML, CSS (Tailwind, Styled Components), and JavaScript/TypeScript.",
            "Build reusable UI components, design systems, and component libraries for consistent user experience across applications.",
            "Optimize frontend performance through code splitting, lazy loading, caching strategies, and bundle size optimization.",
            "Integrate with backend APIs, handle state management (Redux, Zustand, Context), and ensure seamless data flow.",
            "Ensure cross-browser compatibility, mobile responsiveness, and accessibility (WCAG compliance) in all implementations.",
        ],
        additional_responsibilities=[
            "Implement testing strategies using Jest, Cypress, or Playwright to ensure UI stability and prevent regressions.",
            "Stay updated with the latest frontend technologies, performance optimization techniques, and UX/UI design trends.",
        ]
    ),

    "DevOps": DomainConfig(
        domain="DevOps",
        role_title="Associate DevOps Engineer",
        short_role="DevOps Engineer",
        responsibilities=[
            "Design, implement, and maintain CI/CD pipelines using Jenkins, GitLab CI, GitHub Actions, or similar tools for automated deployments.",
            "Manage cloud infrastructure on AWS, Azure, or GCP using Terraform, CloudFormation, or Pulumi for infrastructure as code.",
            "Containerize applications using Docker and orchestrate with Kubernetes for scalable, resilient deployments.",
            "Implement monitoring, logging, and alerting solutions using Prometheus, Grafana, ELK Stack, or Datadog.",
            "Automate provisioning, configuration management, and deployment processes using Ansible, Chef, or Puppet.",
            "Ensure system security, backup strategies, disaster recovery plans, and high availability across all environments.",
        ],
        additional_responsibilities=[
            "Optimize infrastructure costs, performance, and reliability through continuous monitoring and improvement initiatives.",
            "Stay updated with DevOps best practices, cloud-native technologies, and emerging infrastructure automation tools.",
        ]
    ),
}


def get_domain_config(domain: str) -> DomainConfig:
    """Get configuration for a specific domain.

    Args:
        domain: The internship domain name

    Returns:
        DomainConfig with role title and responsibilities
    """
    # Handle variations in domain naming
    domain_clean = domain.strip()

    # Try exact match first
    if domain_clean in DOMAIN_CONFIGS:
        return DOMAIN_CONFIGS[domain_clean]

    # Try partial match for variations
    for key, config in DOMAIN_CONFIGS.items():
        if key.lower() in domain_clean.lower() or domain_clean.lower() in key.lower():
            return config

    # Default to Software Development if no match
    return DOMAIN_CONFIGS["Software Development"]


def get_all_domains() -> list[str]:
    """Return list of all supported domains."""
    return list(DOMAIN_CONFIGS.keys())
