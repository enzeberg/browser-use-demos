"""Princeton 就业数据提取示例"""

import asyncio
from src import (
    validate_api_keys,
    create_agent,
    run_agent,
    PrincetonEmploymentResult,
)


async def main():
    """提取 Princeton University Class of 2024 Chemistry employment data."""
    if not validate_api_keys():
        return

    princeton_url = "https://tableaupublic.princeton.edu/t/CareerServices/views/First-destinationData/Employment?%3AisGuestRedirectFromVizportal=y&%3Aembed=y%5C"

    # Single space key press - extended wait times for Processing
    princeton_task = f"""
    1. Navigate to: {princeton_url}
    2. Wait 8 seconds for the Tableau dashboard to load completely.
    
    3. SELECT CLASS YEAR = 2024:
       a. Click the 'Class Year' dropdown to open it.
       b. Wait 3 seconds for the list to fully render.
       c. Find the '(All)' checkbox at the top of the list.
       d. Click it to focus.
       e. Press SPACE key ONCE to uncheck it.
       g. CRITICAL: Wait 10 seconds for "Processing" to complete. The page will become blank/empty.
       h. Scroll down in the dropdown list to ensure '2024' is visible.
       i. Find the '2024' checkbox and click it to focus.
       j. Press SPACE key ONCE to check it.
       l. CRITICAL: Wait 15 seconds for "Processing" and data loading to complete fully.
       m. Verify that data is now displayed on the page (not blank).
       n. Click OUTSIDE the dropdown (on a blank area of the page) to close it.
       o. Wait 5 seconds.
       p. VERIFY: The 'Class Year' dropdown should now display '2024'. If it shows '(None)' or '(All)', the selection failed.
    
    4. SELECT CONCENTRATION = Chemistry:
       a. Click the 'Concentration' dropdown to open it.
       b. Wait 3 seconds for the list to fully render.
       c. Find the '(All)' checkbox at the top of the list.
       d. Click it to focus.
       e. Press SPACE key ONCE to uncheck it.
       g. CRITICAL: Wait 10 seconds for "Processing" to complete. The page will become blank/empty.
       h. Scroll down in the dropdown list to find 'Chemistry' (it's alphabetically sorted, likely near the top).
       i. Find the 'Chemistry' checkbox and click it to focus.
       j. Press SPACE key ONCE to check it.
       l. CRITICAL: Wait 15 seconds for "Processing" and data loading to complete fully.
       m. Verify that data is now displayed on the page (not blank).
       n. Click OUTSIDE the dropdown to close it.
       o. Wait 5 seconds.
       p. VERIFY: The 'Concentration' dropdown should now display 'Chemistry'.
    
    5. FINAL VERIFICATION:
       - Confirm 'Class Year' displays '2024'.
       - Confirm 'Concentration' displays 'Chemistry'.
       - If either is incorrect, report the failure.
    
    6. EXTRACT DATA:
       - Extract all visible employment data from the dashboard.
       - Look for employment statistics, percentages, charts, employer names, salary data, etc.
       - Return as structured PrincetonEmploymentResult.
    """

    print("Starting Princeton data extraction...")
    agent = create_agent(
        task=princeton_task,
        output_model_schema=PrincetonEmploymentResult,
        generate_gif=True,
    )

    await run_agent(
        agent=agent,
        output_file="princeton_2024_chemistry.json",
        success_message="Princeton data extraction successful!",
    )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
