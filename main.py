import re

import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {
            "width": 1920,
            "height": 1080,
        },
    }


def test_duckduckgo_search(page: Page):
    # Открываем главную страницу Duckduckgo
    page.goto("https://duckduckgo.com")

    # Находим поисковую строку и вводим запрос
    search_input = page.locator("[name='q']")
    search_input.fill("Playwright Python")
    search_input.press("Enter")

    # Проверяем, что заголовок вкладки теперь содержит наш запрос
    expect(page).to_have_title(re.compile("Playwright Python"))
    # И наличие списка результатов на странице
    results = page.locator("[data-testid='result']")
    expect(results.first).to_be_visible()


def test_duckduckgo_no_results(page: Page):
    page.goto("https://duckduckgo.com")

    # Вводим случайный набор символов, по которому не ожидаем результатов
    random_query = '?|"'
    search_input = page.locator("[name='q']")
    search_input.fill(random_query)
    search_input.press("Enter")

    # Проверяем, что на странице отображается сообщение об отсутствии результатов
    expect(page.locator("body")).to_contain_text(
        re.compile(f'No results found for {random_query}|'
                   f'По запросу «{random_query}» ничего не найдено.'
                   )
    )
    # И отсутсвие списка результатов
    results = page.locator("[data-testid='result']")
    expect(results).to_have_count(0)
