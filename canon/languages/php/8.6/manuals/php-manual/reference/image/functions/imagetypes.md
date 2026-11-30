<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagetypes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagetypes

Return the image types supported by this PHP build

# Description

    int imagetypes()

Returns the image types supported by the current PHP installation.

# Parameters

# Return Values

Returns a bit-field corresponding to the image formats supported by the version of GD linked into PHP. The following bits are returned, `IMG_AVIF` \| `IMG_BMP` \| `IMG_GIF` \| `IMG_JPG` \| `IMG_PNG` \| `IMG_WBMP` \| `IMG_XPM` \| `IMG_WEBP`.

# Changelog

| Version | Description       |
|---------|-------------------|
| 8.1.0   | `IMG_AVIF` added. |
| 7.2.0   | `IMG_BMP` added.  |
| 7.0.10  | `IMG_WEBP` added. |

# Examples

<div class="example">

<div class="title">

Checking for PNG support

</div>

```
<?php
if (imagetypes() & IMG_PNG) {
    echo "PNG Support is enabled";
}
?>

    
```

</div>

# See Also

gd_info
