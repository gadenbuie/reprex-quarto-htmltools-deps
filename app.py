import os

import htmltools
from shiny import App, ui


my_dependency = htmltools.HTMLDependency(
    name="special-text",
    version="1.2.3",
    source={"subdir": os.getcwd()},
    stylesheet={"href": "styles.css"},
)

my_special_tag = htmltools.tags.span(
    "This is some super special text!",
    my_dependency,
    class_="special-text",
)


app_ui = ui.page_fluid(
    my_special_tag
)


def server(input, output, session):
    pass

app = App(app_ui, server)
