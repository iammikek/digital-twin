<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setiteratorindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setIteratorIndex

Set the iterator position

# Description

    bool Imagick::setIteratorIndex(int $index)

Set the iterator to the position in the image list specified with the index parameter.

# Parameters

`index`  
The position to set the iterator to

# Return Values

# Examples

<div class="example">

<div class="title">

Using `Imagick::setIteratorIndex`:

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

`Imagick::getIteratorIndex`, `Imagick::getImageIndex`, `Imagick::setImageIndex`
