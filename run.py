#!/usr/bin/env python
"""
SHINee Web Crawler - Main Entry Point
Collects data for the SHINee fan webpage.
"""

from crawler.spider import scrape


def main():
    print("Starting SHINee data crawler...\n")
    data = scrape()
    print(f"\nCollected {len(data)} data categories successfully!")


if __name__ == "__main__":
    main()
