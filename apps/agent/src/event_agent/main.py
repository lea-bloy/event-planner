"""Agent entry point.

Stage 0: skeleton only. The first model call is built in stage 1, once
specs/001-setup/spec.md is approved.
"""

from event_agent import __version__


def main() -> int:
    print(f"event-agent {__version__} — skeleton only. Next: specs/000-product/tasks.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
