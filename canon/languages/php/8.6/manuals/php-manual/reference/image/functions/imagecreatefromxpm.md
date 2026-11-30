<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecreatefromxpm.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecreatefromxpm

# Description

    GdImage imagecreatefromxpm(string $filename)

`imagecreatefromxpm` returns an image identifier representing the image obtained from the given filename.

# Parameters

`filename`  
Path to the XPM image.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

Creating an image instance using `imagecreatefromxpm`

</div>

```
<?php
// Check for XPM support
if(!(imagetypes() & IMG_XPM))
{
    die('Support for xpm was not found!');
}

// Create the image instance
$xpm = imagecreatefromxpm('./example.xpm');

// Do image operations here

// PHP has no support for writing xpm images
// so in this case we save the image as a 
// jpeg file with 100% quality
imagejpeg($xpm, './example.jpg', 100);
?>

    
```

</div>
