<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getiteratorindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getIteratorIndex

Gets the index of the current active image

# Description

    int Imagick::getIteratorIndex()

Returns the index of the current active image within the Imagick object.

# Parameters

# Return Values

Returns an integer containing the index of the image in the stack.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Using `Imagick::getIteratorIndex`:

</div>

Create images, set and get the iterator index

```
<?php
$im = new Imagick();
$im->newImage(100, 100, new ImagickPixel("red"));
$im->newImage(100, 100, new ImagickPixel("green"));
$im->newImage(100, 100, new ImagickPixel("blue"));

$im->setIteratorIndex(1);
echo $im->getIteratorIndex();
?>

    
```

</div>

# See Also

`Imagick::setIteratorIndex`, `Imagick::getImageIndex`, `Imagick::setImageIndex`
