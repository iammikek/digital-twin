<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagefontheight.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagefontheight

Get font height

# Description

    int imagefontheight(GdFont $font)

Returns the pixel height of a character in the specified font.

# Parameters

# Return Values

Returns the pixel height of the font.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `imagefontheight` on built-in fonts

</div>

```
<?php
echo 'Font height: ' . imagefontheight(4);
?>

    
```

    Font height: 16

        

</div>

<div class="example">

<div class="title">

Using `imagefontheight` together with `imageloadfont`

</div>

```
<?php
// Load a .gdf font
$font = imageloadfont('anonymous.gdf');

echo 'Font height: ' . imagefontheight($font);
?>

    
```

    Font height: 43

        

</div>

# See Also

imagefontwidth

imageloadfont
