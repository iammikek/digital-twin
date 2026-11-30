<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagesavealpha.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagesavealpha

Whether to retain full alpha channel information when saving images

# Description

    true imagesavealpha(GdImage $image, bool $enable)

`imagesavealpha` sets the flag which determines whether to retain full alpha channel information (as opposed to single-color transparency) when saving images. This is only supported for image formats which support full alpha channel information, i.e. `PNG`, `WebP` and `AVIF`.

> [!NOTE]
> `imagesavealpha` is only meaningful for `PNG` images, since the full alpha channel is always saved for `WebP` and `AVIF`. It is not recommended to rely on this behavior, as it may change in the future. Thus, `imagesavealpha` should be called deliberately also for `WebP` and `AVIF` images.

Alphablending has to be disabled (`imagealphablending($im, false)`) to retain the alpha-channel in the first place.

# Parameters

`enable`  
Whether to save the alpha channel or not. Defaults to `false`.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Basic `imagesavealpha` Usage

</div>

```
<?php
// Load a png image with alpha channel
$png = imagecreatefrompng('./alphachannel_example.png');

// Turn off alpha blending
imagealphablending($png, false);

// Do desired operations

// Set alpha flag
imagesavealpha($png, true);

// Output image to browser
header('Content-Type: image/png');

imagepng($png);
?>

    
```

</div>

# See Also

imagealphablending
