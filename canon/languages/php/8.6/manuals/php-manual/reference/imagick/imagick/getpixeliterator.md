<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getpixeliterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getPixelIterator

Returns a MagickPixelIterator

# Description

    ImagickPixelIterator Imagick::getPixelIterator()

Returns a MagickPixelIterator.

# Parameters

# Return Values

Returns an ImagickPixelIterator on success.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::getPixelIterator`

</div>

```
      
<?php
function getPixelIterator($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imageIterator = $imagick->getPixelIterator();

    foreach ($imageIterator as $row => $pixels) { /* Loop through pixel rows */
        foreach ($pixels as $column => $pixel) { /* Loop through the pixels in the row (columns) */
            /** @var $pixel \ImagickPixel */
            if ($column % 2) {
                $pixel->setColor("rgba(0, 0, 0, 0)"); /* Paint every second pixel black*/
            }
        }
        $imageIterator->syncIterator(); /* Sync the iterator, this is important to do on each iteration */
    }

    header("Content-Type: image/jpg");
    echo $imagick;
}

?>

      
```

</div>
