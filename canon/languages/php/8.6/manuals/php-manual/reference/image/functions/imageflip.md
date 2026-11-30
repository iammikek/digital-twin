<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imageflip.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imageflip

Flips an image using a given mode

# Description

    true imageflip(GdImage $image, int $mode)

Flips the `image` image using the given `mode`.

# Parameters

`mode`  
Flip mode, this can be one of the `IMG_FLIP_*` constants:

| Constant              | Meaning                                           |
|-----------------------|---------------------------------------------------|
| `IMG_FLIP_HORIZONTAL` | Flips the image horizontally.                     |
| `IMG_FLIP_VERTICAL`   | Flips the image vertically.                       |
| `IMG_FLIP_BOTH`       | Flips the image both horizontally and vertically. |

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Flips an image vertically

</div>

This example uses the `IMG_FLIP_VERTICAL` constant.

```
<?php
// File
$filename = 'phplogo.png';

// Content type
header('Content-type: image/png');

// Load
$im = imagecreatefrompng($filename);

// Flip it vertically
imageflip($im, IMG_FLIP_VERTICAL);

// Output
imagejpeg($im);
?>

    
```

![Output of example: Vertically flipped image](en/reference/image/figures/imageflipvertical.png)

</div>

<div class="example">

<div class="title">

Flips the image horizontally

</div>

This example uses the `IMG_FLIP_HORIZONTAL` constant.

```
<?php
// File
$filename = 'phplogo.png';

// Content type
header('Content-type: image/png');

// Load
$im = imagecreatefrompng($filename);

// Flip it horizontally
imageflip($im, IMG_FLIP_HORIZONTAL);

// Output
imagejpeg($im);
?>

    
```

![Output of example: Horizontally flipped image](en/reference/image/figures/imagefliphorizontal.png)

</div>
