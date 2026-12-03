from datetime import datetime

# Display order for blog category filters (only categories with posts are shown).
BLOG_CATEGORY_ORDER = [
    'Software Architecture',
    'Cybersecurity',
    'Identity & Security',
    'Quality Engineering',
    'Artificial Intelligence',
    'Machine Learning',
    'Deep Learning',
]


def get_blog_categories(posts):
    """Return categories that have at least one post, in BLOG_CATEGORY_ORDER."""
    present = {post.category for post in posts if post.published}
    ordered = [category for category in BLOG_CATEGORY_ORDER if category in present]
    extras = sorted(present - set(ordered))
    return ordered + extras


BLOG_POSTS_DATA = [
    {
        'id': 'other-80-percent-1-roadmap-is-a-pipeline',
        'slug': 'other-80-percent-1-roadmap-is-a-pipeline',
        'title': 'The Roadmap Is a Model; the Work Is a Pipeline',
        'series_title': 'The Other 80%',
        'series_part': 'Part 1',
        'excerpt': 'AI roadmaps start with model picks and demos. Most calendar time still goes to ingestion, labels, lineage, and replay — the data plane that has to stay true before a token is generated.',
        'category': 'Artificial Intelligence',
        'tags': ['mlops', 'data engineering', 'machine learning', 'llm', 'data science', 'pipelines', 'staff engineer'],
        'featured': False,
        'content_file': 'other-80-percent-1-roadmap-is-a-pipeline.html',
        'image_url': '/static/images/blog/other-80-percent-1-roadmap-is-a-pipeline.png',
        'read_time': 8,
        'created_at': datetime(2026, 12, 3)
    },
    {
        'id': 'migration-without-lying-to-the-user',
        'slug': 'migration-without-lying-to-the-user',
        'title': 'Schema Changes and Cutovers When the Booking Is Still Pending',
        'excerpt': 'SLOs catch drift in the system you are running. They do not tell you how to deploy schema changes, swap admission rules, or move authorization checks while bookings sit in fan-out pending — without lying to the next customer in line.',
        'category': 'Software Architecture',
        'tags': ['system design', 'distributed systems', 'iam', 'oauth', 'event-driven architecture', 'sre', 'quality engineering', 'staff engineer', 'backend'],
        'featured': False,
        'content_file': 'migration-without-lying-to-the-user.html',
        'image_url': '/static/images/blog/migration-without-lying-to-the-user.png',
        'read_time': 13,
        'created_at': datetime(2026, 9, 29)
    },
    {
        'id': 'slo-stale-truth-write-path',
        'slug': 'slo-stale-truth-write-path',
        'title': 'When Lag Looks Healthy and the Booking Is Stale',
        'excerpt': 'Consumer lag can look fine while one booking sits for hours. After you design a Tier-1 write path across multiple services, this is how to measure it in production: what to SLO, what to put on the dashboard, what should page, and when the fix is design instead of runbook.',
        'category': 'Software Architecture',
        'tags': ['slo', 'sre', 'observability', 'distributed systems', 'event-driven architecture', 'quality engineering', 'staff engineer', 'backend'],
        'featured': False,
        'content_file': 'slo-stale-truth-write-path.html',
        'image_url': '/static/images/blog/lag-looks-healthy-and- booking-stale.jpeg',
        'read_time': 14,
        'created_at': datetime(2026, 8, 27)
    },
    {
        'id': 'tier-1-mutation-end-to-end-design',
        'slug': 'tier-1-mutation-end-to-end-design',
        'title': 'When Three Services Disagree: What Correct Means on a Tier-1 Write Path',
        'excerpt': 'Two services were each individually correct, and the gap between them became the incident. Action boundaries and idempotent consumers keep single steps honest — not the whole journey. How to draw sync boundaries, model partial failure as state, and make a shared partial-failure vocabulary a Center of Excellence artifact instead of a per-team guess.',
        'category': 'Software Architecture',
        'tags': ['system design', 'distributed systems', 'microservices', 'marketplace', 'staff engineer', 'event-driven architecture', 'quality engineering', 'backend'],
        'featured': False,
        'content_file': 'tier-1-mutation-end-to-end-design.html',
        'image_url': '/static/images/blog/tier-1-mutation-end-to-end-design.png',
        'read_time': 15,
        'created_at': datetime(2026, 8, 10)
    },
    {
        'id': 'quality-engineering-center-of-excellence',
        'slug': 'quality-engineering-center-of-excellence',
        'title': 'Quality Is an Architecture Decision, Not a Headcount Decision',
        'excerpt': 'Unweighted defect counts are noise. Why severity-weighted defect density, automation-first CI/CD gates, and design-time SDET practice are the same discipline whether it runs inside one team or scales into an organization-wide Quality Engineering Center of Excellence.',
        'category': 'Quality Engineering',
        'tags': ['quality engineering', 'sdet', 'test automation', 'shift left', 'ci/cd', 'engineering leadership', 'agentic ai', 'staff engineer'],
        'featured': False,
        'content_file': 'quality-engineering-center-of-excellence.html',
        'image_url': '/static/images/blog/quality-engineering-center-of-excellence.png',
        'read_time': 12,
        'created_at': datetime(2026, 7, 31)
    },
    {
        'id': 'at-least-once-idempotent-consumers',
        'slug': 'at-least-once-idempotent-consumers',
        'title': 'At-Least-Once Is the Default: Designing for Duplicate Events Without Lying to Users',
        'excerpt': 'Exactly-once delivery is a broker myth, not a system property. Why idempotent consumers, dedupe keys, and fail-closed handling are a design and quality-gate requirement — and why agentic test pipelines inherit the same duplicate-event risk they exist to catch.',
        'category': 'Software Architecture',
        'tags': ['event-driven architecture', 'idempotency', 'kafka', 'quality engineering', 'agentic ai', 'distributed systems', 'staff engineer', 'test automation'],
        'featured': False,
        'content_file': 'at-least-once-idempotent-consumers.html',
        'image_url': '/static/images/blog/at-least-once-idempotent-consumers.png',
        'read_time': 12,
        'created_at': datetime(2026, 7, 23)
    },
    {
        'id': 'api-action-boundaries',
        'slug': 'api-action-boundaries',
        'title': 'When the Caller Is an Agent: Action Boundaries for AI-Driven Backends',
        'excerpt': 'A confident model output is not admission to mutate Tier‑1 state. How to design action boundaries when callers are humans or agents — proposal vs admission, risk gates, idempotency, sync vs async, and fail-closed assurance.',
        'category': 'Software Architecture',
        'tags': ['agentic ai', 'system design', 'api design', 'backend', 'idempotency', 'risk gate', 'distributed systems', 'staff engineer', 'ml'],
        'featured': False,
        'content_file': 'api-action-boundaries.html',
        'image_url': '/static/images/blog/api-action-boundaries.png',
        'read_time': 13,
        'created_at': datetime(2026, 7, 10)
    },
    {
        'id': 'wire-fraud-deepfake-controls',
        'slug': 'wire-fraud-deepfake-controls',
        'title': 'When the CFO on the Call Wasn\'t Real: Wire Fraud Controls That Survive Deepfakes',
        'excerpt': 'After Hong Kong, the industry split: buy deepfake detection, or ask why a video call counted as authorization. Wire fraud after AI is an authorization design problem — dual control, out-of-band verification, step-up at the action, and custodian holds that hold when every channel is fake.',
        'category': 'Cybersecurity',
        'tags': ['wire fraud', 'deepfakes', 'bec', 'asset management', 'iam', 'cybersecurity', 'financial services', 'separation of duties'],
        'featured': False,
        'content_file': 'wire-fraud-deepfake-controls.html',
        'image_url': '/static/images/blog/wire-fraud-deepfake-controls.png',
        'read_time': 12,
        'created_at': datetime(2026, 6, 21)
    },
    {
        'id': 'asset-manager-security-reference-guide',
        'slug': 'asset-manager-security-reference-guide',
        'title': 'Asset Manager Security: Reference Architecture, IAM, Frameworks, and AI Risk',
        'excerpt': 'Complete reference guide for security and engineering teams at registered investment advisers — hybrid IAM, Reg S-P, attack catalog, case studies, and AI/ML threat and defense patterns.',
        'category': 'Identity & Security',
        'tags': ['asset management', 'iam', 'cybersecurity', 'financial services', 'identity management', 'ai security', 'reg s-p', 'architecture'],
        'featured': False,
        'content_file': 'asset-manager-security-reference-guide.html',
        'image_url': '/static/images/blog/asset-manager-security-reference-guide.png',
        'read_time': 20,
        'created_at': datetime(2025, 11, 15)
    },
    {
        'id': 'asset-manager-security-architecture',
        'slug': 'asset-manager-security-architecture',
        'title': 'The Quiet War on Asset Managers: AI, Deepfakes, and the Coming Quantum Reckoning',
        'excerpt': 'Asset managers are not just fighting yesterday\'s threats. AI has handed attackers capabilities that scale infinitely. Quantum computing is on the horizon. This is the story of what is actually changing, and what the financial industry needs to do before the window closes.',
        'category': 'Cybersecurity',
        'tags': ['asset management', 'cybersecurity', 'ai threats', 'quantum computing', 'deepfakes', 'financial security', 'identity', 'iam'],
        'featured': True,
        'content_file': 'asset-manager-security-architecture.html',
        'image_url': '/static/images/blog/asset-manager-security-architecture.png',
        'read_time': 18,
        'created_at': datetime(2026, 6, 20)
    },
    {
        'id': 'deepseek-enterprise-security-analysis',
        'slug': 'deepseek-enterprise-security-analysis',
        'title': 'DeepSeek and U.S. Enterprise AI: Why Companies Are Switching, and What the Security Tradeoffs Actually Are',
        'excerpt': 'Ramp data shows U.S. firms paying DeepSeek directly for cheaper inference — but hosted API use routes data to China under PRC law. A technical breakdown of cost pressure, documented risks, self-hosting nuance, and what security claims hold up.',
        'category': 'Artificial Intelligence',
        'tags': ['deepseek', 'ai security', 'data privacy', 'enterprise ai', 'llm', 'cloud security', 'ai governance'],
        'featured': True,
        'content_file': 'deepseek-enterprise-security-analysis.html',
        'image_url': '/static/images/blog/deepseek-enterprise-security-analysis.png',
        'read_time': 14,
        'created_at': datetime(2026, 6, 17)
    },
    {
        'id': 'gradient-descent-explained',
        'title': 'Understanding Gradient Descent: The Engine Behind Machine Learning', 
        'excerpt': 'When I first started learning machine learning, gradient descent was one of those concepts that seemed intimidating. Everyone talked about it like it was this magical thing that made models work, but nobody really explained what it actually does.',
        'category': 'Machine Learning',
        'tags': ['gradient descent', 'optimization', 'machine learning', 'algorithms', 'neural networks'],
        'featured': False,
        'content_file': 'gradient-descent-explained.html',
        'image_url': '/static/images/blog/gradient-descent.png',
        'read_time': 8,
        'created_at': datetime(2025, 10, 5)
    },
    {
        'id': 'transformer-architecture',
        'title': 'Understanding Transformer Architecture', 
        'excerpt': 'Learn about the attention mechanism and transformer architecture',
        'category': 'Deep Learning',
        'tags': ['transformers', 'attention', 'nlp'],
        'featured': False,
        'content_file': 'transformer-architecture.html',
        'image_url': '/static/images/blog/transformer-architecture.png',
        'read_time': 5,
        'created_at': datetime(2025, 8, 26)
    }
]
