<!-- Source: PHP Documentation, php/doc-en, reference/tidy/functions/tidy-access-count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy_access_count

Returns the Number of Tidy accessibility warnings encountered for specified document

# Description

    int tidy_access_count(tidy $tidy)

`tidy_access_count` returns the number of accessibility warnings found for the specified document.

# Parameters

`tidy`  

# Return Values

Returns the number of warnings.

# Examples

<div class="example">

<div class="title">

`tidy_access_count` example

</div>

```
<?php

$html ='
<html><head><title>Title</title></head>
<body>

<p><img src="img.png"></p>

</body></html>';


// select the accessibility check level: 1, 2 or 3
$config = array('accessibility-check' => 3);

$tidy = new tidy();
$tidy->parseString($html, $config);
$tidy->cleanRepair();

echo tidy_access_count($tidy); //6

?>

    
```

</div>

# Notes

> [!NOTE]
> The `accessibility-check` option must be enabled when the document is parsed, or `tidy_access_count` will always return `0`. Calling `tidy_diagnose` is not required.

# See Also

`tidy_error_count`, `tidy_warning_count`
