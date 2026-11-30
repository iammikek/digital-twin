<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/smushimages.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::smushImages

Takes all images from the current image pointer to the end of the image list and smushs them

# Description

    Imagick Imagick::smushImages(bool $stack, int $offset)

Takes all images from the current image pointer to the end of the image list and smushs them to each other top-to-bottom if the stack parameter is true, otherwise left-to-right.

# Parameters

`stack`  

`offset`  

# Return Values

The new smushed image.

# Examples

<div class="example">

<div class="title">

`Imagick::smushImages`

</div>

```
      
<?php
function smushImages($imagePath, $imagePath2) {

    $imagick = new \Imagick(realpath($imagePath));
    $imagick2 = new \Imagick(realpath($imagePath2));

    $imagick->addimage($imagick2);
    $smushed = $imagick->smushImages(false, 50);
    $smushed->setImageFormat('jpg');
    header("Content-Type: image/jpg");
    echo $smushed->getImageBlob();
}

?>

      
```

</div>
