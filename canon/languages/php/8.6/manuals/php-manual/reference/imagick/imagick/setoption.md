<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setoption.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setOption

Set an option

# Description

    bool Imagick::setOption(string $key, string $value)

Associates one or more options with the wand.

# Parameters

`key`  

`value`  

# Return Values

# Examples

<div class="example">

<div class="title">

Attempt to reach '\$extent' size`Imagick::setOption`

</div>

```
      
<?php
    function renderJPG($extent) {
        $imagePath = $this->control->getImagePath();
        $imagick = new \Imagick(realpath($imagePath));
        $imagick->setImageFormat('jpg');
        $imagick->setOption('jpeg:extent', $extent);
        header("Content-Type: image/jpg");
        echo $imagick->getImageBlob();
    }

?>

      
```

</div>

<div class="example">

<div class="title">

`Imagick::setOption`

</div>

```
      
<?php
    function renderPNG($imagePath, $format) {

        $imagick = new \Imagick(realpath($imagePath));
        $imagick->setImageFormat('png');
        $imagick->setOption('png:format', $format);
        header("Content-Type: image/png");
        echo $imagick->getImageBlob();
    }
    
    //Save as 64bit PNG.
    renderPNG($imagePath, 'png64');

?>

      
```

</div>

<div class="example">

<div class="title">

`Imagick::setOption`

</div>

```
      
<?php
    function renderCustomBitDepthPNG() {
        $imagePath = $this->control->getImagePath();
        $imagick = new \Imagick(realpath($imagePath));
        $imagick->setImageFormat('png');
        
        $imagick->setOption('png:bit-depth', '16');
        $imagick->setOption('png:color-type', 6);
        header("Content-Type: image/png");
        $crash = true;
        if ($crash) {
            echo $imagick->getImageBlob();
        }
        else {
            $tempFilename = tempnam('./', 'imagick');
            $imagick->writeimage(realpath($tempFilename));
            echo file_get_contents($tempFilename);
        }
    }

?>

      
```

</div>
