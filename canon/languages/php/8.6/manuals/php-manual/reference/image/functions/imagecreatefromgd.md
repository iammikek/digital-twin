<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecreatefromgd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecreatefromgd

Create a new image from GD file or URL

# Description

    GdImage imagecreatefromgd(string $filename)

Create a new image from GD file or URL.

# Parameters

`filename`  
Path to the GD file.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

`imagecreatefromgd` example

</div>

```
<?php
// Load the gd image
$im = @imagecreatefromgd('./test.gd');

// Test if the image was loaded
if(!$im)
{
     die('Unable to load gd image!');
}

// Do image operations here

// Save the image
imagegd($im, './test_updated.gd');
?>

    
```

</div>

# Notes
