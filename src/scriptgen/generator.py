"""Deterministic, template-based script generation."""

from dataclasses import dataclass


SCRIPT_TYPES = ("video", "podcast", "ad")


@dataclass(frozen=True)
class Script:
    """A generated script with presentation-ready sections."""

    title: str
    hook: str
    body: tuple[str, str, str]
    cta: str


def generate_script(prompt: str, script_type: str) -> Script:
    """Generate a deterministic script for a supported format.

    Args:
        prompt: The topic or idea to write about.
        script_type: One of ``video``, ``podcast``, or ``ad``.

    Raises:
        ValueError: If the prompt is blank or the script type is unsupported.
    """
    topic = prompt.strip()
    if not topic:
        raise ValueError("prompt must not be empty")
    if script_type not in SCRIPT_TYPES:
        supported = ", ".join(SCRIPT_TYPES)
        raise ValueError(f"unsupported script type {script_type!r}; choose from: {supported}")

    topic = topic.rstrip(".!? ")
    templates = {
        "video": {
            "title": f"{topic}: A Quick Video Guide",
            "hook": f"Want to know how to approach {topic.lower()}? Start here.",
            "body": (
                f"Set a clear goal for {topic.lower()} and keep the first step manageable.",
                "Choose one practical action and make time to try it today.",
                "Notice what works, adjust your approach, and build on your progress.",
            ),
            "cta": "Try the first step today, and share what works for you.",
        },
        "podcast": {
            "title": f"Let's Talk About {topic}",
            "hook": f"Today, we're exploring {topic.lower()} and the small choices that can make a difference.",
            "body": (
                f"First, define what {topic.lower()} means for you and what you hope to achieve.",
                "Next, consider a realistic action you can repeat in your everyday routine.",
                "Finally, reflect on the results and refine your plan as you learn.",
            ),
            "cta": "Think about one idea from today's conversation and put it into practice.",
        },
        "ad": {
            "title": f"Make {topic} Work for You",
            "hook": f"Ready for a simpler way to think about {topic.lower()}?",
            "body": (
                f"Bring your focus to {topic.lower()} with a clear, achievable first step.",
                "Keep your approach practical and make it fit your day.",
                "Stay consistent, track your progress, and celebrate each improvement.",
            ),
            "cta": "Get started today and take your next step with confidence.",
        },
    }
    content = templates[script_type]
    return Script(
        title=content["title"],
        hook=content["hook"],
        body=content["body"],
        cta=content["cta"],
    )
