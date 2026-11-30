<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/cleanrepair.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::cleanRepair

tidy_clean_repair

Execute configured cleanup and repair operations on parsed markup

# Description

    bool tidy::cleanRepair()

    bool tidy_clean_repair(tidy $tidy)

This function cleans and repairs the given tidy `tidy`.

# Parameters

`tidy`  

# Return Values

# Examples

<div class="example">

<div class="title">

`tidy::cleanrepair` example

</div>

```
<?php
$html = '<p>test</I>';

$tidy = tidy_parse_string($html);
$tidy->cleanRepair();

echo $tidy;
?>

    
```

    <html>
    <head>
    <title></title>
    </head>
    <body>
    <p>test</p>
    </body>
    </html>

        

</div>

# See Also

tidy::repairFile

tidy::repairString
