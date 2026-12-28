from pathlib import Path

from streamlit.testing.v1 import AppTest


def button(app, label):
    return next(b for b in app.button if b.label == label)


def test_demo_focus_and_clear():
    app = AppTest.from_file(Path(__file__).parents[1] / "app.py", default_timeout=20).run()
    assert not app.exception
    assert app.metric[0].value == "11"
    app.selectbox[0].select("Vision station").run()
    assert not app.exception
    assert any("3 visible entities" in cap.value for cap in app.caption)
    app.checkbox[0].check().run()
    button(app, "Clear graph").click().run()
    assert not app.exception
    assert app.metric[0].value == "0"
    button(app, "Load sample graph").click().run()
    assert not app.exception
    assert app.metric[0].value == "11"


def test_add_relationship():
    app = AppTest.from_file(Path(__file__).parents[1] / "app.py", default_timeout=20).run()
    fields = {field.label: field for field in app.text_input}
    for label, value in [("Subject", "Research note"), ("Relation", "explains"), ("Object", "Test plan"), ("Source / provenance", "Page 1")]:
        fields[label].set_value(value)
    button(app, "Add relationship").click().run()
    assert not app.exception
    assert app.metric[0].value == "13"
