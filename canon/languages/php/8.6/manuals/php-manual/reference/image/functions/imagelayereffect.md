<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagelayereffect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagelayereffect

Set the alpha blending flag to use layering effects

# Description

    true imagelayereffect(GdImage $image, int $effect)

Set the alpha blending flag to use layering effects.

# Parameters

`effect`  
One of the following constants:

`IMG_EFFECT_REPLACE`  
Use pixel replacement (equivalent of passing `true` to `imagealphablending`)

`IMG_EFFECT_ALPHABLEND`  
Use normal pixel blending (equivalent of passing `false` to `imagealphablending`)

`IMG_EFFECT_NORMAL`  
Same as `IMG_EFFECT_ALPHABLEND`.

`IMG_EFFECT_OVERLAY`  
Overlay has the effect that black background pixels will remain black, white background pixels will remain white, but grey background pixels will take the colour of the foreground pixel.

`IMG_EFFECT_MULTIPLY`  
Overlays with a multiply effect.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 7.2.0 | Added `IMG_EFFECT_MULTIPLY` (requires system libgd \>= 2.1.1 or the bundled libgd). |

# Examples

<div class="example">

<div class="title">

`imagelayereffect` example

</div>

```
<?php
// Setup an image
$im = imagecreatetruecolor(100, 100);

// Set a background
imagefilledrectangle($im, 0, 0, 100, 100, imagecolorallocate($im, 220, 220, 220));

// Apply the overlay alpha blending flag
imagelayereffect($im, IMG_EFFECT_OVERLAY);

// Draw two grey ellipses
imagefilledellipse($im, 50, 50, 40, 40, imagecolorallocate($im, 100, 255, 100));
imagefilledellipse($im, 50, 50, 50, 80, imagecolorallocate($im, 100, 100, 255));
imagefilledellipse($im, 50, 50, 80, 50, imagecolorallocate($im, 255, 100, 100));

// Output
header('Content-type: image/png');

imagepng($im);
?>

   
```

![Output of example : imagelayereffect()](en/reference/image/figures/imagelayereffect.png)

</div>
