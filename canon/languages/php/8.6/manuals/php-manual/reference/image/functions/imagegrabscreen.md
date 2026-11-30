<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagegrabscreen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagegrabscreen

Captures the whole screen

# Description

    GdImage imagegrabscreen()

Grabs a screenshot of the whole screen.

> [!NOTE]
> This function is only available on Windows.

# Parameters

# Return Values

Returns an image object on success, `false` on failure.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

`imagegrabscreen` example

</div>

This example demonstrates how to take a screenshot of the current screen and save it as a png image.

```
<?php
$im = imagegrabscreen();
imagepng($im, "myscreenshot.png");
?>

    
```

</div>

# See Also

imagegrabwindow
