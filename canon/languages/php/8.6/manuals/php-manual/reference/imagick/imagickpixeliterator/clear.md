<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickpixeliterator/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickPixelIterator::clear

Clear resources associated with a PixelIterator

# Description

    bool ImagickPixelIterator::clear()

Clear resources associated with a PixelIterator.

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickPixelIterator::clear`

</div>

```
      
<?php
function clear($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));

    $imageIterator = $imagick->getPixelRegionIterator(100, 100, 250, 200);

    /* Loop through pixel rows */
    foreach ($imageIterator as $pixels) { 
        /** @var $pixel \ImagickPixel */
        /* Loop through the pixels in the row (columns) */
        foreach ($pixels as $column => $pixel) { 
            if ($column % 2) {
                /* Paint every second pixel black*/
                $pixel->setColor("rgba(0, 0, 0, 0)"); 
            }
        }
        /* Sync the iterator, this is important to do on each iteration */
        $imageIterator->syncIterator();
    }

    $imageIterator->clear();

    header("Content-Type: image/jpg");
    echo $imagick;
}

?>

      
```

</div>
