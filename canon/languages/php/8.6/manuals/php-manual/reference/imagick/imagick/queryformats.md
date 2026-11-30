<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/queryformats.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::queryFormats

Returns formats supported by Imagick

# Description

    array Imagick::queryFormats([string $pattern = "*"])

Returns formats supported by Imagick.

# Parameters

`pattern`  

# Return Values

Returns an array containing the formats supported by Imagick.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::queryFormats`

</div>

```
      
<?php
    function render() {
        $output = "";
        $input = \Imagick::queryformats();
        $columns = 6;

        $output .= "<table border='2'>";

        for ($i=0; $i < count($input); $i += $columns) {
            $output .= "<tr>";
            for ($c=0; $c<$columns; $c++) {
                $output .= "<td>";
                if (($i + $c) <  count($input)) {
                    $output .= $input[$i + $c];
                }
                $output .= "</td>";
            }
            $output .= "</tr>";
        }

        $output .= "</table>";

        return $output;
    }

?>

      
```

</div>
