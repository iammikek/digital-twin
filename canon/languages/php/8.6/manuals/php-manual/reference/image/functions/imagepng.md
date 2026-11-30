<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagepng.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagepng

Output a PNG image to either the browser or a file

# Description

    bool imagepng(GdImage $image, [resource $file = null], [int $quality = -1], [int $filters = -1])

Outputs or saves a PNG image from the given `image`.

# Parameters

`file`  
> [!NOTE]
> `null` is invalid if the `quality` and `filters` arguments are not used.

`quality`  
Compression level: from 0 (no compression) to 9. The default (`-1`) uses the zlib compression default. For more information see the [zlib manual](https://www.zlib.net/manual.html).

`filters`  
Allows reducing the PNG file size. It is a bitmask field which may be set to any combination of the `PNG_FILTER_*` constants. `PNG_NO_FILTER` or `PNG_ALL_FILTERS` may also be used to respectively disable or activate all filters. The default value (`-1`) disables filtering.

> [!CAUTION]
> The `filters` parameter only has an effect when PHP uses the bundled libgd. It is ignored when PHP is built against a system libgd. Check `GD_BUNDLED` or `gd_info` to see which one is in use.

# Return Values

# Errors/Exceptions

Throws a `ValueError` if `quality` is invalid.

# Changelog

| Version | Description                                        |
|---------|----------------------------------------------------|
| 8.4.0   | Now throws a `ValueError` if `quality` is invalid. |

# Examples

<div class="informalexample">

```
<?php
$im = imagecreatefrompng("test.png");

header('Content-Type: image/png');

imagepng($im);
?>

    
```

</div>

# See Also

imagegif

imagewbmp

imagejpeg

imagetypes

imagesavealpha
