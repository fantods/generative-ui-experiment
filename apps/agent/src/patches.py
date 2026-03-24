"""
Patches for ag_ui_langgraph bugs. Remove once upstream fixes land.
"""

from ag_ui_langgraph.agent import LangGraphAgent

_original_prepare_stream = LangGraphAgent.prepare_stream
_original_get_checkpoint = LangGraphAgent.get_checkpoint_before_message
_original_set_message_in_progress = LangGraphAgent.set_message_in_progress


async def _patched_prepare_stream(self, input, agent_state, config):
    result = await _original_prepare_stream(
        self, input=input, agent_state=agent_state, config=config
    )
    if result is not None:
        return result
    agent_state = agent_state._replace(values={**agent_state.values, "messages": []})
    return await _original_prepare_stream(
        self, input=input, agent_state=agent_state, config=config
    )


async def _patched_get_checkpoint(self, message_id, thread_id):
    try:
        return await _original_get_checkpoint(self, message_id, thread_id)
    except ValueError:
        return None


def _patched_set_message_in_progress(self, run_id, data):
    current = self.messages_in_process.get(run_id) or {}
    self.messages_in_process[run_id] = {**current, **data}


def apply():
    """Apply all patches."""
    LangGraphAgent.prepare_stream = _patched_prepare_stream
    LangGraphAgent.get_checkpoint_before_message = _patched_get_checkpoint
    LangGraphAgent.set_message_in_progress = _patched_set_message_in_progress
