import os
import shutil

import pytest
from playwright.sync_api import sync_playwright

from utils.testdata_manager import TestDataManager
from utils.yaml_reader import read_yaml
from utils.logger import setup_logger


@pytest.fixture(scope="session")
def logger():
    return setup_logger()


@pytest.fixture(scope="session")
def config():
    cfg = read_yaml("config/config.yaml")
    env = cfg["default"]["env"]
    return {**cfg["default"], **cfg["environments"][env]}

@pytest.fixture(scope="session")
def get_test_data(file_name):
    env = os.getenv("ENV", "dev")
    return read_yaml(f"testdata/{env}/{file_name}.yaml")

@pytest.fixture(scope="session")
def testdata():
    return TestDataManager()

@pytest.fixture(scope="session")
def browser_context(config):
    with sync_playwright() as p:
        browser = getattr(p, config["browser"]).launch(headless=config["headless"])
        context = browser.new_context()
        yield context
        context.close()
        browser.close()


@pytest.fixture(scope="function")
def page(browser_context, config, locale, logger, request,testdata):
    page = browser_context.new_page()
    page.locale = locale
    page.logger = logger
    page.testdata = testdata
    _attach_event_listeners(page, logger)

    # --- Trace Setup ---
    trace_path = os.path.join("artifacts", "traces")
    if os.path.exists(trace_path):
        shutil.rmtree(trace_path)
    os.makedirs(trace_path, exist_ok=True)
    trace_file = os.path.join(trace_path, f"{request.node.name}.zip")
    page.context.tracing.start(
        name=request.node.name,
        screenshots=True,
        snapshots=True,
        sources=True,
    )

    page.goto(config["base_url"])
    yield page
    page.context.tracing.stop(path=trace_file)
    page.close()


@pytest.fixture(scope="session")
def locale(config):
    language = config["language"]
    return read_yaml(f"locale/{language}.yaml")

def _attach_event_listeners(page, logger):
    """
    Attach Playwright event listeners to the page and log them.
    """
    # Console logs
    #page.on("console", lambda msg: logger.info(f"[Console] {msg.type}: {msg.text}"))
    # Page errors
    page.on("pageerror", lambda err: logger.error(f"[PageError] {err}"))
    # Requests
    # page.on("request", lambda req: logger.info(f"[Request] {req.method} {req.url}"))
    # # Responses
    # page.on("response", lambda res: logger.info(f"[Response] {res.status} {res.url}"))
    # Dialog
    page.on("dialog", lambda dialog: logger.info(f"[Dialog] {dialog.type}: {dialog.message}"))
    # Load
    page.on("load", lambda: logger.info("[Load] Page loaded"))
    # Close
    page.on("close", lambda: logger.info("[Close] Page closed"))
    # Frame attached
    page.on("frameattached", lambda frame: logger.info(f"[FrameAttached] {frame.url}"))
    # Frame navigated
    #page.on("framenavigated", lambda frame: logger.info(f"[FrameNavigated] {frame.url}"))