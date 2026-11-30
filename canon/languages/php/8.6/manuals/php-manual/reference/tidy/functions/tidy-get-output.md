<!-- Source: PHP Documentation, php/doc-en, reference/tidy/functions/tidy-get-output.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy_get_output

Return a string representing the parsed tidy markup

# Description

    string tidy_get_output(tidy $tidy)

Gets a string with the repaired html.

# Parameters

`tidy`  

# Return Values

Returns the parsed tidy markup.

# Examples

<div class="example">

<div class="title">

`tidy_get_output` example

</div>

```
<?php

$html = '<p>paragraph</i>';
$tidy = tidy_parse_string($html);

$tidy->cleanRepair();

echo tidy_get_output($tidy);
?>

    
```

    <html>
    <head>
    <title></title>
    </head>
    <body>
    <p>paragraph</p>
    </body>
    </html>

        

</div>

# See Also

tidy_parse_string

tidy_clean_repair

tidy_repair_string
