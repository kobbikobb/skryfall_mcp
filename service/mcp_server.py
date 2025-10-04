"""
MCP Server for finding MTG cards
"""

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import TextContent, Tool

from service.scryfall import find_card

mcp_server = Server("skryfall-mtg-finder")


@mcp_server.list_tools()
async def list_tools() -> list[Tool]:
    """
    List available tools for the MCP server
    """
    return [
        Tool(
            name="find_mtg_card",
            description="Find Magic: The Gathering card information including prices",
            inputSchema={
                "type": "object",
                "properties": {
                    "card_name": {
                        "type": "string",
                        "description": "The name of the MTG card to search for",
                    }
                },
                "required": ["card_name"],
            },
        )
    ]


@mcp_server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """
    Handle tool calls from the MCP client
    """
    if name != "find_mtg_card":
        raise ValueError(f"Unknown tool: {name}")

    card_name = arguments.get("card_name")
    if not card_name:
        raise ValueError("card_name is required")

    card = find_card(card_name)
    if card is None:
        return [TextContent(type="text", text=f"Card '{card_name}' not found")]

    response = f"Card: {card.name}\n"
    response += f"Price usd: ${card.price_usd}\n"
    response += f"Set: {card.card_set}\n"

    for store, link in card.purchase_links.items():
        response += f"{store}: {link}\n"

    return [TextContent(type="text", text=response)]


async def mcp_server_entry():
    """
    Entry point for the MCP server
    """
    async with stdio_server() as (read_stream, write_stream):
        await mcp_server.run(
            read_stream, write_stream, mcp_server.create_initialization_options()
        )
