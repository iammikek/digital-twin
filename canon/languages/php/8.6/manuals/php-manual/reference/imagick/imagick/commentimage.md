<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/commentimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::commentImage

Adds a comment to your image

# Description

    bool Imagick::commentImage(string $comment)

Adds a comment to your image.

# Parameters

`comment`  
The comment to add

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Using `Imagick::commentImage`:

</div>

Commenting an image and retrieving the comment:

```
<?php

/* Create new Imagick object */
$im = new imagick();

/* Create an empty image */
$im->newImage(100, 100, new ImagickPixel("red"));

/* Add comment to the image */
$im->commentImage("Hello World!");

/* Display the comment */
echo $im->getImageProperty("comment");

?>

    
```

</div>
