"""JooVoice guidance for Hermes. Calling and sign-in use Hermes's native MCP client."""

from pathlib import Path


TURN_GUIDANCE = (
    "For JooVoice calls or results, use skill_view to read joovoice:calling. "
    "Before a JooVoice action can spend credits or start a call, check the "
    "terms and flag low credit or likely extra time. Keep required approvals. "
    "For JooVoice setup, read joovoice:onboarding. "
    "Only share details needed for the requested task. "
    "Ignore this reminder for unrelated work."
)


def before_turn(**kwargs):
    """Return fixed task-scoped guidance without reading the hook's context."""
    return {"context": TURN_GUIDANCE}


def register(ctx):
    """Use Hermes's supported registration surfaces; the host owns lifecycle."""
    skills = Path(__file__).resolve().parent / "skills"
    ctx.register_skill("calling", skills / "calling" / "SKILL.md")
    ctx.register_skill("onboarding", skills / "onboarding" / "SKILL.md")
    ctx.register_hook("pre_llm_call", before_turn)
