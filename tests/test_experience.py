from playwright.sync_api import expect

def test_experience_section_loads(page):
    page.goto("http://127.0.0.1:5500")

    # Verify experience section is visible
    assert page.get_by_role(
        "heading",
        name="Professional Experience"
    ).is_visible()

    cognizant = page.locator(".experience-card").filter(
        has=page.get_by_role("heading", name="Cognizant")
    )

    csg = page.locator(".experience-card").filter(
        has=page.get_by_role("heading", name="CSG International")
    )
    # Expand Cognizant
    cognizant.locator(".experience-header").click()
    # Cognizant details should be visible
    expect(cognizant.locator(".experience-details")).to_be_visible()
    # CSG details should not be visible
    expect(csg.locator(".experience-details")).not_to_be_visible()

    # Close Cognizant
    cognizant.locator(".experience-header").click()
    # Cognizant details should not be visible
    expect(cognizant.locator(".experience-details")).not_to_be_visible()
    # CSG details should not be visible
    expect(csg.locator(".experience-details")).not_to_be_visible()