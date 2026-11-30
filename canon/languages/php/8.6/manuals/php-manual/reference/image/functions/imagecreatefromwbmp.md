<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecreatefromwbmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecreatefromwbmp

# Description

    GdImage imagecreatefromwbmp(string $filename)

`imagecreatefromwbmp` returns an image identifier representing the image obtained from the given filename.

> [!NOTE]
> WBMP images are Wireless Bitmaps, not Windows Bitmaps. The latter can be loaded with `imagecreatefrombmp`.

# Parameters

`filename`  
Path to the WBMP image.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

Example to handle an error during loading of a WBMP

</div>

```
<?php
function LoadWBMP($imgname)
{
    /* Attempt to open */
    $im = @imagecreatefromwbmp($imgname);

    /* See if it failed */
    if(!$im)
    {
        /* Create a blank image */
        $im  = imagecreatetruecolor(150, 30);
        $bgc = imagecolorallocate($im, 255, 255, 255);
        $tc  = imagecolorallocate($im, 0, 0, 0);

        imagefilledrectangle($im, 0, 0, 150, 30, $bgc);

        /* Output an error message */
        imagestring($im, 1, 5, 5, 'Error loading ' . $imgname, $tc);
    }

    return $im;
}

header('Content-Type: image/vnd.wap.wbmp');

$img = LoadWBMP('bogus.image');

imagewbmp($img);
?>

   
```

</div>
