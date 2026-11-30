<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagefontwidth.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagefontwidth

Get font width

# Description

    int imagefontwidth(GdFont $font)

Returns the pixel width of a character in font.

# Parameters

# Return Values

Returns the pixel width of the font.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `imagefontwidth` on built-in fonts

</div>

```
<?php
echo 'Font width: ' . imagefontwidth(4);
?>

    
```

    Font width: 8

        

</div>

<div class="example">

<div class="title">

Using `imagefontwidth` together with `imageloadfont`

</div>

```
<?php
// Load a .gdf font
$font = imageloadfont('anonymous.gdf');

echo 'Font width: ' . imagefontwidth($font);
?>

    
```

    Font width: 23

        

</div>

# See Also

imagefontheight

imageloadfont
