import importlib.metadata
import sys

try:
	__version__ = importlib.metadata.version("mem0ai")
except importlib.metadata.PackageNotFoundError:
	__version__ = "0"

# Allow importing the lightweight fork via `third_party.mem0` while keeping
# the package's internal absolute imports working unchanged.
sys.modules.setdefault("mem0", sys.modules[__name__])

from .memory.main import AsyncMemory, Memory  # noqa

__all__ = ["AsyncMemory", "Memory", "__version__"]
