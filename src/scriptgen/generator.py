"""Deterministic, template-based script generation."""

from dataclasses import dataclass


SCRIPT_TYPES = ("video", "podcast", "ad")

# Prompts that start like a question are turned into an action phrase,
# so "How to build a morning routine" becomes "build a morning routine".
_ACTION_PREFIXES = ("how to ", "how do i ", "how do you ", "how can i ", "how can you ")


@dataclass(frozen=True)
class Script:
    """A generated script with presentation-ready sections."""

    title: str
    hook: str
    body: tuple[str, str, str]
    cta: str


def _topic_forms(prompt: str) -> tuple[str, str, str]:
    """Return the topic in the three forms the templates need.

    title:  original casing, first letter capitalised, for headings.
    about:  lower-cased, for use after "about" or "exploring".
    action: a verb phrase, for use after "want to" or "ready to".
    """
    topic = prompt.strip().rstrip(".!? ").strip()
    if not topic:
        raise ValueError("prompt must not be empty")

    title = topic[0].upper() + topic[1:]
    about = topic.lower()

    action = None
    for prefix in _ACTION_PREFIXES:
        if about.startswith(prefix):
            action = about[len(prefix):].strip()
            break
    if not action:
        action = f"get started with {about}"

    return title, about, action


def generate_script(prompt: str, script_type: str) -> Script:
    """Generate a deterministic script for a supported format.

    Args:
        prompt: The topic or idea to write about.
        script_type: One of ``video``, ``podcast``, or ``ad``.

    Raises:
        ValueError: If the prompt is blank or the script type is unsupported.
    """
    title, about, action = _topic_forms(prompt)
    if script_type not in SCRIPT_TYPES:
        supported = ", ".join(SCRIPT_TYPES)
        raise ValueError(f"unsupported script type {script_type!r}; choose from: {supported}")

    action_title = action[0].upper() + action[1:]

    templates = {
        "video": {
            "title": f"{title}: A Quick Video Guide",
            "hook": f"Want to {action}? Here's where to start.",
            "body": (
                f"Pick one clear reason you want to {action}, and write it down.",
                "Take the smallest step you can finish today, and keep it simple.",
                "After a week, review what worked, adjust, and repeat.",
            ),
            "cta": "Try step one today, and share how it goes in the comments.",
        },
        "podcast": {
            "title": f"Let's Talk About {title}",
            "hook": f"Today we're exploring {about}, and the small choices that make the biggest difference.",
            "body": (
                f"First, what does it actually mean to {action}, and what usually gets in the way?",
                "Next, one realistic habit you can repeat without overhauling your whole day.",
                "Finally, how to notice progress early and keep going when motivation dips.",
            ),
            "cta": "Pick one idea from this episode and try it before the next one.",
        },
        "ad": {
            "title": f"A Simpler Way to {action_title}",
            "hook": f"Ready to {action} without the overwhelm?",
            "body": (
                f"One clear first step, so you can {action} starting today.",
                "A practical plan that fits into your real schedule.",
                "Simple progress tracking, so every small win counts.",
            ),
            "cta": "Get started today. Your first step is waiting.",
        },
    }
    content = templates[script_type]
    return Script(
        title=content["title"],
        hook=content["hook"],
        body=content["body"],
        cta=content["cta"],
    )
