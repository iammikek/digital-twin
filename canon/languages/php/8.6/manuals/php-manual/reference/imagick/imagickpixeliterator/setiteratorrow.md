<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickpixeliterator/setiteratorrow.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickPixelIterator::setIteratorRow

Set the pixel iterator row

# Description

    bool ImagickPixelIterator::setIteratorRow(int $row)

Set the pixel iterator row.

# Parameters

`row`  

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickPixelIterator::setIteratorRow`

</div>

```
      
<?php
function setIteratorRow($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imageIterator = $imagick->getPixelRegionIterator(200, 100, 200, 200);

    for ($x = 0; $x < 20; $x++) {        
        $imageIterator->setIteratorRow($x * 5);
        $pixels = $imageIterator->getCurrentIteratorRow();
        /* Loop through the pixels in the row (columns) */
        foreach ($pixels as $pixel) {
            /** @var $pixel \ImagickPixel */
            /* Paint every second pixel black*/
            $pixel->setColor("rgba(0, 0, 0, 0)"); 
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
