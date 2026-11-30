<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecolorstotal.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecolorstotal

Find out the number of colors in an image's palette

# Description

    int imagecolorstotal(GdImage $image)

Returns the number of colors in an image palette.

# Parameters

# Return Values

Returns the number of colors in the specified image's palette or 0 for truecolor images.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Getting total number of colors in an image using `imagecolorstotal`

</div>

```
<?php
// Create image instance
$im = imagecreatefromgif('php.gif');

echo 'Total colors in image: ' . imagecolorstotal($im);
?>

    
```

    Total colors in image: 128

        

</div>

# See Also

imagecolorat

imagecolorsforindex

imageistruecolor
