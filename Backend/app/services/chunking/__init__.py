# Lazy import chunking modules to avoid loading heavy dependencies on startup
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import fixed_chunker, semantic_chunker, dbscan_chunker

# Don't import at module level - will be imported only when needed
fixed_chunker = None
semantic_chunker = None
dbscan_chunker = None

__all__ = ["fixed_chunker", "semantic_chunker", "dbscan_chunker"]
