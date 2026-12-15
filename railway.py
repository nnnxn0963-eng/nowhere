"""Railway entrypoint for the Nowhere MCP server."""

import os
from nowhere.server import mcp


def endpoint_path() -> str:
    token = os.environ.get("NOWHERE_PATH_TOKEN", "").strip()
    if not token:
        raise RuntimeError("NOWHERE_PATH_TOKEN is required")
    if "/" in token or token in {".", ".."}:
        raise RuntimeError("NOWHERE_PATH_TOKEN must be one URL-safe path segment")
    return f"/mcp/{token}"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=port,
        path=endpoint_path(),
    )
