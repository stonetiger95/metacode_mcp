import json
from pathlib import Path

from fastmcp import FastMCP

mcp = FastMCP("Country Order Statistics")
DATA = json.loads(Path(__file__).with_name("country_orders.json").read_text(encoding="utf-8"))


def find_country(country: str) -> str | None:
    normalized = country.strip().casefold()
    return next((name for name in DATA if name.casefold() == normalized), None)


@mcp.tool
def list_countries(query: str) -> dict:
    """Search country names by case-insensitive substring; use returned names in order tools."""
    query = query.strip().casefold()
    return {"countries": [name for name in DATA if query in name.casefold()]}


@mcp.tool
def get_order_counts(country: str) -> dict:
    """Get all-time and 2023 distinct order counts for a country from list_countries."""
    name = find_country(country)
    if name is None:
        return {"ok": False, "error": "country_not_found", "country": country}
    record = DATA[name]
    return {
        "ok": True,
        "country": name,
        "total_orders": record["total_orders"],
        "orders_2023": record["orders_2023"],
    }


@mcp.tool
def get_order_status_counts(country: str) -> dict:
    """Get all-time distinct order counts by item status for a country from list_countries."""
    name = find_country(country)
    if name is None:
        return {"ok": False, "error": "country_not_found", "country": country}
    return {"ok": True, "country": name, "status_counts": DATA[name]["status_counts"]}


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
