import sys
sys.path.insert(0, '/app/auto-mcp-upload/data/3625/src')
from androidtvmcp.cli import main
import asyncio

async def main_wrapper():
    from androidtvmcp.server import AndroidTVMCPServer
    import logging
    logging.basicConfig(level=logging.INFO)
    server = AndroidTVMCPServer()
    await server.run_stdio()

if __name__ == '__main__':
    asyncio.run(main_wrapper())
