<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/queryfonts.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::queryFonts

Returns the configured fonts

# Description

    array Imagick::queryFonts([string $pattern = "*"])

Returns the configured fonts.

# Parameters

`pattern`  
The query pattern

# Return Values

Returns an array containing the configured fonts.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::queryFonts`

</div>

```
      
<?php
        $output = '';
        $output .= "Fonts that match 'Helvetica*' are:<br/>";

        $fontList = \Imagick::queryFonts("Helvetica*");
 
        foreach ($fontList as $fontName) {
            $output .= '<li>'. $fontName."</li>";
        }

        return $output;

?>

      
```

</div>
