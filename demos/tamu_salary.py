"""TAMU 薪资数据提取示例"""
import asyncio
from src import (
    validate_api_keys,
    create_agent,
    run_agent,
    SalaryTableResult,
)

async def main():
    """提取 TAMU 2025年5月毕业生的薪资数据"""
    if not validate_api_keys():
        return
    
    url = "https://tableau.tamu.edu/t/StudentLifeStudies/views/CareerCenterSalarySurveyDashboardPUBLIC/SalaryTables?%3Aembed=y&%3AisGuestRedirectFromVizportal=y"
    
    # Critical: Tableau checkboxes require SPACE key press to confirm selection!
    task = f"""
    1. Navigate to: {url}
    2. Wait for the Tableau dashboard to load completely. Look for the 'Salary Data by Major' heading.
    3. Locate the 'Graduation Date' filter dropdown (currently showing '(All)'). Click it to open the selection list.
    4. CRITICAL CHECKBOX INTERACTION STEPS (Tableau requires space key to confirm):
       a. Click the '(All)' checkbox to focus it.
       b. Press the SPACE key to uncheck it. Wait 2 seconds.
       c. Verify that all items are now unchecked (or very few remain checked).
       d. Find 'May 2025' in the list. You may need to scroll down within the dropdown.
       e. Click the 'May 2025' checkbox to focus it.
       f. Press the SPACE key to check it. Wait 2 seconds.
       g. Verify that ONLY 'May 2025' is now checked.
       h. Click the 'Apply' button at the bottom of the dropdown window.
       i. Wait at least 5 seconds for the dashboard to refresh.
    5. VERIFICATION STEP - This is mandatory:
       - Look at the 'Graduation Date' dropdown box. It MUST now display 'May 2025' instead of '(All)'.
       - Check the table data: 'Ag Communications & Journ' Bachelor should show 10 salaries reported (not 67).
       - If verification fails, REPEAT step 4 from the beginning.
    6. Once verified that 'May 2025' is selected and the table has updated:
       - Extract all visible rows from the salary table.
       - Use headers: 'Major', 'Degree Level', 'Salaries Reported', 'Avg', 'Max', 'Min', 'St. Dev.', '25th P.', 'Median', '75th P.'
    7. Return the data as a structured SalaryTableResult.
    """
    
    print("Starting browser-use agent...")
    agent = create_agent(
        task=task,
        output_model_schema=SalaryTableResult,
        generate_gif=True,
    )
    
    await run_agent(
        agent=agent,
        output_file="tamu_May2025.json",
        success_message="Data extraction successful!",
    )

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
