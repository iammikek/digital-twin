<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimageartifact.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImageArtifact

Set image artifact

# Description

    bool Imagick::setImageArtifact(string $artifact, string $value)

Associates an artifact with the image. The difference between image properties and image artifacts is that properties are public and artifacts are private.

# Parameters

`artifact`  
The name of the artifact

`value`  
The value of the artifact

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::setImageArtifact`

</div>

```
      
<?php
function setImageArtifact() {

    $src1 = new \Imagick(realpath("./images/artifact/source1.png"));
    $src2 = new \Imagick(realpath("./images/artifact/source2.png"));

    $src2->setImageVirtualPixelMethod(\Imagick::VIRTUALPIXELMETHOD_TRANSPARENT);
    $src2->setImageArtifact('compose:args', "1,0,-0.5,0.5");
    $src1->compositeImage($src2, Imagick::COMPOSITE_MATHEMATICS, 0, 0);
    
    $src1->setImageFormat('png');
    header("Content-Type: image/png");
    echo $src1->getImagesBlob();
}

?>

      
```

</div>

# See Also

`Imagick::getImageArtifact`, `Imagick::deleteImageArtifact`
