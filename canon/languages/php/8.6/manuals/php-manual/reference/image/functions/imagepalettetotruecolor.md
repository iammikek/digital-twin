<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagepalettetotruecolor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagepalettetotruecolor

Converts a palette based image to true color

# Description

    bool imagepalettetotruecolor(GdImage $image)

Converts a palette based image, created by functions like `imagecreate` to a true color image, like `imagecreatetruecolor`.

# Parameters

# Return Values

Returns `true` if the conversion was complete, or if the source image already is a true color image, otherwise `false` is returned.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Converts any image object to true color

</div>

```
<?php
// Backwards compatibility
if(!function_exists('imagepalettetotruecolor'))
{
    function imagepalettetotruecolor(&$src)
    {
        if(imageistruecolor($src))
        {
            return(true);
        }

        $dst = imagecreatetruecolor(imagesx($src), imagesy($src));

        imagecopy($dst, $src, 0, 0, 0, 0, imagesx($src), imagesy($src));

        $src = $dst;

        return(true);
    }
}

// Helper closure
$typeof = function() use($im)
{
    echo 'typeof($im) = ' . (imageistruecolor($im) ? 'true color' : 'palette'), PHP_EOL;
};

// Create a palette based image
$im = imagecreate(100, 100);
$typeof();

// Convert it to true color
imagepalettetotruecolor($im);
$typeof();
?>

    
```

    typeof($im) = palette
    typeof($im) = true color

        

</div>

# See Also

imagecreatetruecolor

imageistruecolor
