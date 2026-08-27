#!/usr/bin/env python3
"""Run Ebay extractor Tool"""
from src.app import run

if __name__ == "__main__":
    import asyncio
    asyncio.run(run())
