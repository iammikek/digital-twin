<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/identifyformat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::identifyFormat

Formats a string with image details

# Description

    string Imagick::identifyFormat(string $embedText)

Replaces any embedded formatting characters with the appropriate image property and returns the interpreted text. See http://www.imagemagick.org/script/escape.php for escape sequences.

# Parameters

`embedText`  
A string containing formatting sequences e.g. "Trim box: %@ number of unique colors: %k".

# Return Values

Returns format.

# Examples

<div class="example">

<div class="title">

`Imagick::identifyFormat`

</div>

```
      
<?php
        $output = "Output of 'Trim box: %@ number of unique colors: %k' is: <br/>";
        $imagick = new \Imagick(realpath("./images/artifact/mask.png"));
        $output .= $imagick->identifyFormat("Trim box: %@ number of unique colors: %k");

?>

      
```

</div>
