"""Prompt templates and output-format instructions for the writing assistant."""

# Each template: a system prompt, a user prompt with {placeholders},
# the fields we ask the user for, and a sensible default temperature.
TEMPLATES = {
    "blog": {
        "label": "Blog post",
        "system": (
            "You are an experienced blog writer. You write clear, engaging, "
            "well-structured posts with a strong hook, logical sections, and a "
            "memorable conclusion. Avoid filler and clichés."
        ),
        "user": (
            "Write a blog post about: {topic}\n"
            "Target audience: {audience}\n"
            "Tone: {tone}\n"
            "Approximate length: {length} words\n"
            "Include a catchy title, an introduction, 3-5 headed sections, and a conclusion."
        ),
        "fields": {
            "topic": ("Blog topic", None),
            "audience": ("Target audience", "beginners"),
            "tone": ("Tone (friendly / professional / witty ...)", "friendly"),
            "length": ("Approx. word count", "500"),
        },
        "default_temp": 0.8,
    },
    "email": {
        "label": "Email draft",
        "system": (
            "You are a professional communication coach. You draft concise, "
            "polite, and effective emails with a clear purpose and call to action."
        ),
        "user": (
            "Draft an email.\n"
            "Purpose: {purpose}\n"
            "Recipient: {recipient}\n"
            "Tone: {tone}\n"
            "Key points to include: {points}\n"
            "Provide a subject line, greeting, body, and sign-off. Sign off as: {sender}."
        ),
        "fields": {
            "purpose": ("Purpose of the email", None),
            "recipient": ("Who is it for (e.g. hiring manager)", "the recipient"),
            "tone": ("Tone (formal / friendly / urgent ...)", "professional"),
            "points": ("Key points (comma separated)", "none"),
            "sender": ("Your name", "Keshav"),
        },
        "default_temp": 0.5,
    },
    "code": {
        "label": "Code explanation",
        "system": (
            "You are a patient senior software engineer and teacher. You explain "
            "code accurately and simply, using analogies where helpful, and you "
            "point out bugs or improvements when you see them."
        ),
        "user": (
            "Explain the following code for a {level} programmer.\n"
            "Cover: what it does overall, a step-by-step walkthrough, time/space "
            "complexity if relevant, and any possible improvements.\n\n"
            "```\n{code}\n```"
        ),
        "fields": {
            "level": ("Explain for (beginner / intermediate / advanced)", "beginner"),
            "code": ("Paste your code", None),  # multi-line, handled in app.py
        },
        "default_temp": 0.2,
    },
    "social": {
        "label": "Social media post",
        "system": (
            "You are a social media strategist. You write scroll-stopping posts "
            "that respect each platform's style, character limits, and norms."
        ),
        "user": (
            "Write a {platform} post about: {topic}\n"
            "Tone: {tone}\n"
            "Include relevant hashtags: {hashtags}\n"
            "Give 3 variations so I can pick the best one."
        ),
        "fields": {
            "platform": ("Platform (LinkedIn / Twitter-X / Instagram)", "LinkedIn"),
            "topic": ("What is the post about", None),
            "tone": ("Tone (inspiring / funny / professional ...)", "inspiring"),
            "hashtags": ("Hashtags? (yes / no)", "yes"),
        },
        "default_temp": 0.9,
    },
}

# Output formatting: appended to the system prompt.
FORMATS = {
    "markdown": "Format the response in clean Markdown with headings and lists where helpful.",
    "plain": "Format the response as plain text only. Do not use Markdown symbols like #, *, or backticks.",
    "json": (
        "Return ONLY a valid JSON object with the keys: "
        '"title" (string), "content" (string), and "tips" (array of short strings). '
        "No text outside the JSON, no code fences."
    ),
}

# Temperature presets: low = focused/deterministic, high = creative/varied.
TEMPERATURE_PRESETS = {
    "precise": 0.2,
    "balanced": 0.7,
    "creative": 1.0,
}
