<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagesetclip.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagesetclip

Set the clipping rectangle

# Description

    true imagesetclip(GdImage $image, int $x1, int $y1, int $x2, int $y2)

`imagesetclip` sets the current clipping rectangle, i.e. the area beyond which no pixels will be drawn.

# Parameters

`x1`  
The x-coordinate of the upper left corner.

`y1`  
The y-coordinate of the upper left corner.

`x2`  
The x-coordinate of the lower right corner.

`y2`  
The y-coordinate of the lower right corner.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

imagegetclip
