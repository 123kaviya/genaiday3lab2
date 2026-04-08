from typing import TypedDict, Dict, Optional

class GraphState(TypedDict, total=False):
    input: str
    sentiment: Optional[Dict]
    response: Optional[str]