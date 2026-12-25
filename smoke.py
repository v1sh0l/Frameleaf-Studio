"""Run with Python 3 and Playwright. No network access during tests."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os
from playwright.sync_api import sync_playwright
import sys,json
root=Path(__file__).resolve().parents[1]
with sync_playwright() as pw, TemporaryDirectory() as temp:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN'))
    p=browser.new_page(viewport=dict(width=1440,height=1000),offline=True)
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('dialog',lambda d:d.accept())
    p.goto((root/'index.html').as_uri())
    p.wait_for_selector('#render:enabled')
    p.set_input_files('#project',root/'examples/journey.json')
    p.wait_for_function("document.querySelector('#seconds').value==='3'")
    assert p.input_value('#scope')=='all'
    with p.expect_download() as dl:
        p.click('#save')
    saved=Path(temp)/'saved.json'
    dl.value.save_as(saved)
    assert [v['sec'] for v in json.loads(saved.read_text())['scenes']]==[3,4,3]
    p.click('#add')
    p.set_input_files('#project',saved)
    p.wait_for_function("document.querySelector('#seconds').value==='3'")
    p.select_option('#quality','720' if '--demo' in sys.argv else '360')
    p.select_option('#format','webm')
    if '--demo' in sys.argv:
        p.evaluate("window.scrollTo(0,0)")
        p.screenshot(path=root/'docs/editor.png')
    p.click('#render')
    p.wait_for_selector('#download[href^="blob:"]',timeout=120000)
    with p.expect_download() as dl:
        p.click('#download')
    video=Path(temp)/'video.webm'
    dl.value.save_as(video)
    assert video.read_bytes()[:4]==bytes.fromhex('1a45dfa3')
    p.wait_for_function("Math.abs(document.querySelector('#movie').duration-10)<0.15")
    if '--demo' in sys.argv:
        dl.value.save_as(root/'docs/journey.webm')
    p.set_viewport_size(dict(width=390,height=844))
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    single=Path(temp)/"single.json"
    obj=json.loads(saved.read_text())
    obj["scope"]="shot"
    single.write_text(json.dumps(obj))
    p.set_input_files("#project",single)
    p.wait_for_function("document.querySelector('#quick').textContent.endsWith('3s')")
    assert not errors,errors
    print('PASS: offline load, JSON round trip, WebM download, duration and mobile width')
    browser.close()
