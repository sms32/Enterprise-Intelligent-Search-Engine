"""
Synthetic Enterprise Document Generator
Generates realistic enterprise documents for testing the search engine
"""

import random
from datetime import datetime, timedelta
import os

# Configuration
OUTPUT_DIR = "../data/documents"
NUM_DOCUMENTS = 15

# Document templates and content
DEPARTMENTS = ["Finance", "Legal", "HR", "Engineering", "Marketing", "Operations"]

AUTHORS = [
    "John Smith", "Sarah Johnson", "Michael Chen", "Emily Davis",
    "David Wilson", "Lisa Anderson", "Robert Taylor", "Jennifer Lee",
    "James Brown", "Maria Garcia", "William Martinez", "Jessica Rodriguez"
]

QUARTERS = ["Q1", "Q2", "Q3", "Q4"]
YEARS = ["2023", "2024"]

# Content templates
FINANCIAL_TERMS = [
    "revenue", "expenses", "budget", "profit", "loss", "ROI", "forecast",
    "allocation", "expenditure", "cost", "investment", "returns", "EBITDA",
    "cash flow", "margin", "growth", "decline", "variance", "projection"
]

MARKETING_TERMS = [
    "campaign", "engagement", "conversion", "impressions", "click-through rate",
    "social media", "email marketing", "brand awareness", "lead generation",
    "customer acquisition", "retention", "analytics", "metrics", "ROI",
    "strategy", "channels", "audience", "targeting", "optimization"
]

ENGINEERING_TERMS = [
    "API", "architecture", "database", "framework", "deployment", "testing",
    "authentication", "authorization", "security", "performance", "scalability",
    "microservices", "infrastructure", "documentation", "specification",
    "implementation", "integration", "development", "production", "staging"
]

HR_TERMS = [
    "policy", "benefits", "compensation", "recruitment", "onboarding",
    "performance review", "training", "development", "workplace", "employees",
    "culture", "retention", "engagement", "satisfaction", "compliance",
    "diversity", "inclusion", "wellness", "leave", "vacation"
]

LEGAL_TERMS = [
    "contract", "agreement", "terms", "conditions", "liability", "indemnification",
    "compliance", "regulations", "obligations", "termination", "renewal",
    "intellectual property", "confidentiality", "non-disclosure", "arbitration",
    "jurisdiction", "warranty", "damages", "breach", "enforcement"
]

OPERATIONS_TERMS = [
    "procedure", "process", "workflow", "efficiency", "optimization",
    "inventory", "supply chain", "logistics", "quality", "standards",
    "audit", "compliance", "guidelines", "protocols", "improvement",
    "metrics", "KPI", "monitoring", "reporting", "documentation"
]


def generate_date():
    """Generate random date between 2023 and 2024"""
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 12, 31)
    
    time_between = end_date - start_date
    random_days = random.randrange(time_between.days)
    
    return start_date + timedelta(days=random_days)


def generate_financial_report():
    """Generate a financial report document"""
    quarter = random.choice(QUARTERS)
    year = random.choice(YEARS)
    department = random.choice(DEPARTMENTS)
    author = random.choice(AUTHORS)
    
    revenue = random.randint(15, 35) * 100000  # $1.5M - $3.5M
    expenses = int(revenue * random.uniform(0.6, 0.8))
    profit = revenue - expenses
    growth = random.randint(-5, 25)
    
    content = f"""{quarter} {year} Financial Report - {department} Department

Author: {author}
Date: {generate_date().strftime('%B %d, %Y')}

Executive Summary:
The {quarter} {year} financial performance {'exceeded' if growth > 10 else 'met'} expectations with {'revenue growth' if growth > 0 else 'revenue decline'} of {abs(growth)}% compared to the previous quarter. Total revenue reached ${revenue/1000000:.1f}M, driven primarily by {random.choice(['strong sales', 'market expansion', 'new product launches', 'client acquisition'])}.

Financial Highlights:
- Revenue: ${revenue/1000000:.1f}M ({'+' if growth > 0 else ''}{growth}% QoQ)
- Operating expenses: ${expenses/1000000:.1f}M
- Net profit: ${profit/1000000:.1f}M
- Budget utilization: {random.randint(85, 98)}%
- ROI: {random.randint(15, 35)}%

Key Metrics:
The {random.choice(FINANCIAL_TERMS)} analysis shows {random.choice(['positive', 'stable', 'improving'])} trends. The {department} team recommends {random.choice(['increasing', 'maintaining', 'optimizing'])} the {random.choice(QUARTERS)} {int(year)+1} budget allocation by {random.randint(5, 15)}% to sustain {random.choice(['growth momentum', 'operational efficiency', 'market position'])}.

Forecast:
Based on current {random.choice(FINANCIAL_TERMS)} trends, we project {random.choice(['continued growth', 'stable performance', 'improved margins'])} in the coming quarters. The {random.choice(FINANCIAL_TERMS)} strategy focuses on {random.choice(['cost optimization', 'revenue diversification', 'market expansion'])}.
"""
    
    return content, f"doc_financial_{quarter}_{year}_{department.lower()}.txt"


def generate_marketing_campaign():
    """Generate a marketing campaign document"""
    quarter = random.choice(QUARTERS)
    year = random.choice(YEARS)
    author = random.choice(AUTHORS)
    campaign_name = random.choice([
        "Holiday Season", "Product Launch", "Brand Awareness", 
        "Customer Retention", "Summer Sale", "Back to School"
    ])
    
    open_rate = random.randint(20, 40)
    ctr = random.uniform(3, 10)
    conversion = random.uniform(2, 6)
    roi = random.randint(150, 350)
    
    content = f"""{quarter} {year} Marketing Campaign Results - {campaign_name}

Author: {author}
Date: {generate_date().strftime('%B %d, %Y')}

Campaign Overview:
The {quarter} {campaign_name} marketing campaign generated {'exceptional' if roi > 250 else 'strong'} engagement across all channels. Email open rates {'increased' if open_rate > 28 else 'remained stable'} at {open_rate}%, and social media impressions grew by {random.randint(20, 60)}%.

Performance Metrics:
- Email open rate: {open_rate}% (industry average: 21%)
- Click-through rate: {ctr:.1f}%
- Social media impressions: {random.uniform(0.8, 2.5):.1f}M
- Conversion rate: {conversion:.1f}%
- Customer engagement: {random.randint(8000, 25000)} interactions
- ROI: {roi}%

Channel Performance:
The campaign utilized multiple {random.choice(MARKETING_TERMS)} strategies including {random.choice(['email marketing', 'social media', 'content marketing', 'paid advertising'])}. The {random.choice(MARKETING_TERMS)} approach successfully positioned our brand during the {random.choice(['competitive', 'seasonal', 'emerging'])} market conditions.

Key Insights:
{random.choice(['Audience targeting', 'Content optimization', 'Channel selection'])} proved most effective in driving {random.choice(MARKETING_TERMS)}. The campaign demonstrated strong {random.choice(['brand awareness', 'customer acquisition', 'lead generation'])} with {random.choice(['higher', 'improved', 'increased'])} {random.choice(MARKETING_TERMS)} metrics.

Recommendations:
Continue investing in {random.choice(MARKETING_TERMS)} strategies, particularly {random.choice(['social media engagement', 'email campaigns', 'content creation'])}. Increase budget allocation for {random.choice(QUARTERS)} by {random.randint(10, 25)}% to capitalize on momentum.
"""
    
    return content, f"doc_marketing_{campaign_name.replace(' ', '_').lower()}_{quarter}_{year}.txt"


def generate_engineering_spec():
    """Generate an engineering specification document"""
    author = random.choice(AUTHORS)
    project = random.choice([
        "User Authentication", "API Gateway", "Database Migration",
        "Microservices Architecture", "Cloud Infrastructure", "CI/CD Pipeline"
    ])
    version = f"{random.randint(1, 3)}.{random.randint(0, 9)}"
    
    content = f"""{project} System - Technical Specification

Version: {version}
Author: {author} (Engineering Team)
Date: {generate_date().strftime('%B %d, %Y')}

Overview:
This document outlines the technical specifications for the {project.lower()} system implementing {random.choice(['modern', 'enterprise-grade', 'scalable'])} {random.choice(ENGINEERING_TERMS)} standards.

Architecture:
- Framework: {random.choice(['React', 'Next.js', 'Node.js', 'Python Django', 'FastAPI'])}
- Database: {random.choice(['PostgreSQL', 'MongoDB', 'MySQL', 'Redis'])}
- Authentication: {random.choice(['JWT', 'OAuth 2.0', 'SAML', 'Session-based'])}
- Hosting: {random.choice(['AWS', 'Google Cloud', 'Azure', 'Kubernetes'])}
- API Protocol: {random.choice(['REST', 'GraphQL', 'gRPC'])}

Technical Requirements:
- Response time: < {random.randint(100, 500)}ms
- Uptime: {random.uniform(99.5, 99.99):.2f}%
- Concurrent users: {random.randint(1000, 10000)}
- Data encryption: {random.choice(['AES-256', 'RSA-2048', 'TLS 1.3'])}
- Backup frequency: {random.choice(['Daily', 'Hourly', 'Real-time'])}

Security Features:
- {random.choice(ENGINEERING_TERMS)}: {random.choice(['Implemented', 'Required', 'Enhanced'])}
- Rate limiting: {random.randint(50, 200)} requests/minute
- Failed login lockout: {random.randint(3, 7)} attempts
- Session timeout: {random.randint(15, 60)} minutes
- Two-factor authentication: {'Required' if random.random() > 0.5 else 'Optional'}

Implementation Details:
The {random.choice(ENGINEERING_TERMS)} implementation follows industry best practices for {random.choice(ENGINEERING_TERMS)} and {random.choice(ENGINEERING_TERMS)}. The system architecture ensures {random.choice(['scalability', 'reliability', 'maintainability'])} through {random.choice(['microservices', 'modular design', 'containerization'])}.

Timeline:
- Phase 1 (Development): {random.randint(2, 4)} weeks
- Phase 2 (Testing): {random.randint(1, 2)} weeks
- Phase 3 (Deployment): {random.randint(1, 3)} weeks
- Total: {random.randint(4, 9)} weeks

Testing Strategy:
Comprehensive {random.choice(ENGINEERING_TERMS)} testing including unit tests, integration tests, and performance benchmarks. Code coverage target: {random.randint(80, 95)}%.
"""
    
    return content, f"doc_engineering_{project.replace(' ', '_').lower()}_v{version.replace('.', '_')}.txt"


def generate_hr_policy():
    """Generate an HR policy document"""
    author = random.choice(AUTHORS)
    policy_name = random.choice([
        "Remote Work", "Vacation", "Professional Development",
        "Code of Conduct", "Performance Review", "Benefits Enrollment"
    ])
    
    content = f"""{policy_name} Policy - Human Resources

Author: {author} (HR Department)
Date: {generate_date().strftime('%B %d, %Y')}
Effective Date: {generate_date().strftime('%B %d, %Y')}

Policy Overview:
This document outlines the company's {policy_name.lower()} policy for all employees. The policy is designed to {random.choice(['promote', 'ensure', 'support'])} {random.choice(HR_TERMS)} while maintaining {random.choice(['compliance', 'fairness', 'consistency'])} across the organization.

Key Guidelines:
- Eligibility: All {random.choice(['full-time', 'permanent', 'regular'])} employees
- Duration: {random.choice(['Ongoing', 'Annual', 'Quarterly'])} review
- Compliance: Mandatory for all {random.choice(['departments', 'teams', 'staff'])}
- Documentation: Required for {random.choice(HR_TERMS)}

Employee Responsibilities:
Employees are expected to {random.choice(['adhere to', 'follow', 'comply with'])} the {policy_name.lower()} guidelines. This includes {random.choice(['timely notification', 'proper documentation', 'manager approval'])} for any {random.choice(HR_TERMS)} related activities.

Benefits and Support:
The company provides comprehensive {random.choice(HR_TERMS)} support including:
- {random.choice(HR_TERMS)}: {random.choice(['Available', 'Provided', 'Offered'])}
- {random.choice(HR_TERMS)}: {random.choice(['Included', 'Comprehensive', 'Enhanced'])}
- {random.choice(HR_TERMS)}: {random.choice(['Supported', 'Encouraged', 'Facilitated'])}

Management Guidelines:
Managers should ensure {random.choice(['fair implementation', 'consistent application', 'clear communication'])} of the {policy_name.lower()} policy. Regular {random.choice(HR_TERMS)} reviews help maintain {random.choice(['employee satisfaction', 'workplace harmony', 'organizational effectiveness'])}.

Amendments:
This policy may be updated {random.choice(['annually', 'quarterly', 'as needed'])} based on {random.choice(['business needs', 'regulatory changes', 'employee feedback'])}. All employees will be notified of any changes to the {random.choice(HR_TERMS)} policy.
"""
    
    return content, f"doc_hr_{policy_name.replace(' ', '_').lower()}_policy.txt"


def generate_legal_contract():
    """Generate a legal contract document"""
    author = random.choice(AUTHORS)
    vendor = random.choice([
        "TechVendor Inc", "CloudServices Ltd", "DataSolutions Corp",
        "SecureIT Systems", "GlobalTech Partners", "Enterprise Solutions"
    ])
    
    content = f"""{vendor} Service Agreement - Legal Contract

Author: {author} (Legal Department)
Date: {generate_date().strftime('%B %d, %Y')}
Contract Number: CTR-{random.randint(1000, 9999)}

Agreement Overview:
This Service Agreement ("Agreement") is entered into between the Company and {vendor} for the provision of {random.choice(['software services', 'consulting services', 'cloud infrastructure', 'technical support'])}.

Terms and Conditions:
- Contract Duration: {random.randint(12, 36)} months
- Service Level: {random.choice(['Premium', 'Standard', 'Enterprise'])}
- Payment Terms: {random.choice(['Monthly', 'Quarterly', 'Annual'])} billing
- Contract Value: ${random.randint(50, 500)}K annually

Obligations and Responsibilities:
Both parties agree to fulfill their {random.choice(LEGAL_TERMS)} as outlined in this agreement. {vendor} shall provide {random.choice(['continuous support', 'regular updates', 'technical assistance'])} in accordance with the specified {random.choice(LEGAL_TERMS)}.

Liability and Indemnification:
The {random.choice(LEGAL_TERMS)} provisions protect both parties from {random.choice(['damages', 'losses', 'claims'])} arising from {random.choice(['service disruptions', 'data breaches', 'contract violations'])}. Maximum liability is limited to {random.randint(100, 500)}% of annual contract value.

Termination Clause:
Either party may terminate this agreement with {random.randint(30, 90)} days written notice. Early {random.choice(LEGAL_TERMS)} may result in {random.choice(['penalties', 'fees', 'obligations'])} as specified in Section {random.randint(5, 10)}.

Confidentiality:
All {random.choice(LEGAL_TERMS)} related to this agreement shall remain confidential. Both parties agree to {random.choice(['protect', 'safeguard', 'maintain'])} proprietary information and {random.choice(LEGAL_TERMS)}.

Renewal and Amendment:
This agreement may be renewed for additional {random.randint(12, 24)} month periods subject to mutual {random.choice(LEGAL_TERMS)}. Any amendments require written approval from both parties.

Governing Law:
This agreement is governed by the laws of {random.choice(['California', 'New York', 'Delaware'])}. Any disputes shall be resolved through {random.choice(LEGAL_TERMS)} in accordance with {random.choice(LEGAL_TERMS)} procedures.
"""
    
    return content, f"doc_legal_{vendor.replace(' ', '_').lower()}_contract.txt"


def main():
    """Generate synthetic documents"""
    
    # Create output directory if it doesn't exist
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    print(f"Generating {NUM_DOCUMENTS} synthetic documents...")
    print(f"Output directory: {OUTPUT_DIR}")
    print("-" * 60)
    
    generators = [
        generate_financial_report,
        generate_marketing_campaign,
        generate_engineering_spec,
        generate_hr_policy,
        generate_legal_contract
    ]
    
    generated_count = 0
    
    for i in range(NUM_DOCUMENTS):
        # Randomly select a generator
        generator = random.choice(generators)
        
        try:
            content, filename = generator()
            filepath = os.path.join(OUTPUT_DIR, filename)
            
            # Write to file
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            
            generated_count += 1
            print(f"✓ Generated: {filename}")
            
        except Exception as e:
            print(f"✗ Error generating document {i+1}: {e}")
    
    print("-" * 60)
    print(f"Successfully generated {generated_count}/{NUM_DOCUMENTS} documents")
    print(f"\nTo rebuild the index with new documents:")
    print("1. Delete: data/indexes/main_index.pkl")
    print("2. Restart: python -m uvicorn app.main:app --reload")


if __name__ == "__main__":
    main()
