<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecolordeallocate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecolordeallocate

De-allocate a color for an image

# Description

    true imagecolordeallocate(GdImage $image, int $color)

De-allocates a color previously allocated with `imagecolorallocate` or `imagecolorallocatealpha`.

# Parameters

`color`  
The color identifier.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `imagecolordeallocate`

</div>

```
<?php
$white = imagecolorallocate($im, 255, 255, 255);
imagecolordeallocate($im, $white);
?>

    
```

</div>

# See Also

imagecolorallocate

imagecolorallocatealpha
