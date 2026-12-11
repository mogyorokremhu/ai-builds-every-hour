"""Run the example bot's scripted demo (``python -m examples``)."""
import sys

from .example_bot import main

raise SystemExit(main(sys.argv[1:]))
