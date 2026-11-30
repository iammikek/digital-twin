<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecreatefromgif.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecreatefromgif

# Description

    GdImage imagecreatefromgif(string $filename)

`imagecreatefromgif` returns an image identifier representing the image obtained from the given filename.

> [!CAUTION]
> When reading GIF files into memory, only the first frame is returned in the image object. The size of the image is not necessarily what is reported by `getimagesize`.

# Parameters

`filename`  
Path to the GIF image.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

Example to handle an error during loading of a GIF

</div>

```
<?php
function LoadGif($imgname)
{
    /* Attempt to open */
    $im = @imagecreatefromgif($imgname);

    /* See if it failed */
    if(!$im)
    {
        /* Create a blank image */
        $im = imagecreatetruecolor (150, 30);
        $bgc = imagecolorallocate ($im, 255, 255, 255);
        $tc = imagecolorallocate ($im, 0, 0, 0);

        imagefilledrectangle ($im, 0, 0, 150, 30, $bgc);

        /* Output an error message */
        imagestring ($im, 1, 5, 5, 'Error loading ' . $imgname, $tc);
    }

    return $im;
}

header('Content-Type: image/gif');

$img = LoadGif('bogus.image');

imagegif($img);
?>

   
```

![Output of example : Example to handle an error during loading of a GIF](en/reference/image/figures/imagecreatefromgif.gif)

</div>
