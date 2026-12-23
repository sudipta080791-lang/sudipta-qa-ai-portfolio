from playwright.sync_api import expect


def test_portfolio_homepage_loads(page):

    page.goto("http://127.0.0.1:5500")

    # Verify page title
    assert page.title() != ""

    # Verify homepage is visible
    assert page.locator("body").is_visible()

    # Verify portfolio heading
    assert page.get_by_role(
        "heading",
        name="Professional Experience"
    ).is_visible()

    # Verify company names
    assert page.get_by_role(
        "heading",
        name="CSG International"
    ).is_visible()

    assert page.get_by_role(
        "heading",
        name="Cognizant"
    ).is_visible()