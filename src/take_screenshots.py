#!/usr/bin/env python3
"""
Take screenshots of HTML forms using Playwright.
"""

import os
import asyncio
from playwright.async_api import async_playwright

async def take_screenshots():
    """Take screenshots of all HTML forms."""
    screenshots_dir = "screenshots"
    html_files = [f for f in os.listdir(screenshots_dir) if f.endswith('.html')]
    
    print(f"Found {len(html_files)} HTML files to screenshot")
    
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1200, 'height': 1600})
        
        for html_file in sorted(html_files):
            html_path = os.path.join(screenshots_dir, html_file)
            screenshot_name = html_file.replace('.html', '.png')
            screenshot_path = os.path.join(screenshots_dir, screenshot_name)
            
            print(f"Taking screenshot of {html_file}...")
            
            # Open the HTML file
            await page.goto(f"file:///{os.path.abspath(html_path)}")
            
            # Wait for page to load
            await page.wait_for_load_state('networkidle')
            
            # Take screenshot
            await page.screenshot(path=screenshot_path, full_page=True)
            
            print(f"Saved {screenshot_name}")
        
        await browser.close()
    
    print(f"\nScreenshots saved to {screenshots_dir}/")
    print("Next: Run the Presidio image redactor on these screenshots")

if __name__ == "__main__":
    asyncio.run(take_screenshots())
