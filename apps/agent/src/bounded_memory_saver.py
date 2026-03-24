"""
Bounded checkpoint storage for LangGraph agents.
"""

import logging
from collections import OrderedDict

from langgraph.checkpoint.memory import MemorySaver

logger = logging.getLogger(__name__)


class BoundedMemorySaver(MemorySaver):
    """MemorySaver that evicts oldest threads when exceeding max_threads."""

    def __init__(self, max_threads: int = 200):
        super().__init__()
        self.max_threads = max_threads
        self._insertion_order: OrderedDict[str, None] = OrderedDict()

    def put(self, config, checkpoint, metadata, new_versions):
        thread_id = config["configurable"]["thread_id"]
        self._insertion_order[thread_id] = None
        self._insertion_order.move_to_end(thread_id)

        result = super().put(config, checkpoint, metadata, new_versions)

        while len(self.storage) > self.max_threads:
            oldest_thread, _ = self._insertion_order.popitem(last=False)
            if oldest_thread in self.storage:
                logger.info(
                    "BoundedMemorySaver: evicting thread %s (%d threads stored)",
                    oldest_thread,
                    len(self.storage),
                )
                del self.storage[oldest_thread]
        return result
