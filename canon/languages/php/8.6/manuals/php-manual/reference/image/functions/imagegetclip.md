<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagegetclip.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagegetclip

Get the clipping rectangle

# Description

    array imagegetclip(GdImage $image)

`imagegetclip` retrieves the current clipping rectangle, i.e. the area beyond which no pixels will be drawn.

# Parameters

# Return Values

The function returns an indexed array with the coordinates of the clipping rectangle which has the following entries:

- x-coordinate of the upper left corner

- y-coordinate of the upper left corner

- x-coordinate of the lower right corner

- y-coordinate of the lower right corner

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div id="imagegetclip.example.basic" class="example">

<div class="title">

`imagegetclip` example

</div>

Setting and retrieving the clipping rectangle.

```
<?php
$im = imagecreate(100, 100);
imagesetclip($im, 10,10, 89,89);
print_r(imagegetclip($im));

   
```

    Array
    (
        [0] => 10
        [1] => 10
        [2] => 89
        [3] => 89
    )

       

</div>

# See Also

imagesetclip
