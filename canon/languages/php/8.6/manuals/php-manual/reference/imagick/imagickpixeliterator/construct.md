<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickpixeliterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickPixelIterator::\_\_construct

The ImagickPixelIterator constructor

# Description

    ImagickPixelIterator::__construct(Imagick $wand)

The ImagickPixelIterator constructor

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickPixelIterator::construct`

</div>

```
      
<?php
function construct($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imageIterator = new \ImagickPixelIterator($imagick);

    /* Loop through pixel rows */
    foreach ($imageIterator as $pixels) { 
        /* Loop through the pixels in the row (columns) */
        foreach ($pixels as $column => $pixel) { 
            /** @var $pixel \ImagickPixel */
            if ($column % 2) {
                /* Paint every second pixel black*/
                $pixel->setColor("rgba(0, 0, 0, 0)");
            }
        }
        /* Sync the iterator, this is important to do on each iteration */
        $imageIterator->syncIterator();
    }

    header("Content-Type: image/jpg");
    echo $imagick;
}

?>

      
```

</div>
