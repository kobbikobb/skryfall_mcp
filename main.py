"""
MCP Server for Skyfall.
"""

import asyncio

from service.mcp_server import mcp_server_entry

if __name__ == "__main__":
    print("Skryfall MCP Server Running!")
    asyncio.run(mcp_server_entry())
