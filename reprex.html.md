---
title: Reprex HTML Dependencies
format:
  html:
    keep-ipynb: true
    keep-md: true
---

## Reprex: HTML Dependencies

::: {#ee39c4b8 .cell execution_count=1}
``` {.python .cell-code}
import os

import htmltools

my_dependency = htmltools.HTMLDependency(
    name="special-text",
    version="1.2.3",
    source={"subdir":os.getcwd()},
    stylesheet={"href": "styles.css"}
)

my_special_tag = htmltools.tags.span(
    "This is some super special text!",
    my_dependency,
    class_="special-text"
)

my_special_tag
```

::: {.cell-output .cell-output-display execution_count=1}
```{=html}
<span class="special-text">This is some super special text!</span>
```
:::
:::


## Expected Dependencies

We expect the following dependencies to be included on the page:

::: {#a6ba42f0 .cell execution_count=2}
``` {.python .cell-code}
print("\n\n".join([str(x) for x in my_special_tag.get_dependencies()]))
```

::: {.cell-output .cell-output-stdout}
```
<link href="lib/special-text-1.2.3/styles.css" rel="stylesheet"/>
```
:::
:::


## Actual Dependencies

<div id="result"></div>

```{=html}
<script>
  const result = document.getElementById("result");
  // find a link tag with href containing "special-text"
  const links = document.querySelectorAll("link[href*='special-text']");
  if (links.length > 0) {
    result.innerHTML = "<p>Found the following relevant dependencies:</p><ul>" +
      Array.from(links).map(link => `<li>${link.outerHTML}</li>`).join("") +
      "</ul>";
  } else {
    result.innerHTML = "<p>No relevant dependencies found.</p>";
  }
</script>
```

