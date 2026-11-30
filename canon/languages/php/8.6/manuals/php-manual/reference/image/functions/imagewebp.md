<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagewebp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagewebp

Output a WebP image to browser or file

# Description

    bool imagewebp(GdImage $image, [resource $file = null], [int $quality = -1])

Outputs or saves a WebP version of the given `image`.

# Parameters

`file`  

`quality`  
`quality` ranges from 0 (worst quality, smaller file) to 100 (best quality, biggest file). If `-1` is provided, the default value `80` is used.

# Return Values

# Errors/Exceptions

Throws a `ValueError` if `quality` is invalid.

# Changelog

| Version | Description                                        |
|---------|----------------------------------------------------|
| 8.4.0   | Now throws a `ValueError` if `quality` is invalid. |

# Examples

<div class="example">

<div class="title">

Saving an WebP file

</div>

```
<?php
// Create a blank image and add some text
$im = imagecreatetruecolor(120, 20);
$text_color = imagecolorallocate($im, 233, 14, 91);

imagestring($im, 1, 5, 5,  'WebP with PHP', $text_color);

// Save the image
imagewebp($im, 'php.webp');
?>

    
```

</div>
