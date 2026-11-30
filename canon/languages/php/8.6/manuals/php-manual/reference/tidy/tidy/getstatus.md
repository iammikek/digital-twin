<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/getstatus.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::getStatus

tidy_get_status

Get status of specified document

# Description

    int tidy::getStatus()

    int tidy_get_status(tidy $tidy)

Returns the status for the specified tidy `tidy`.

# Parameters

`tidy`  

# Return Values

Returns 0 if no error/warning was raised, 1 for warnings or accessibility errors, or 2 for errors.

# Examples

<div class="example">

<div class="title">

`tidy::getStatus` example

</div>

```
<?php
$html = '<p>paragraph</i>';
$tidy = new tidy();
$tidy->parseString($html);

$tidy2 = new tidy();
$html2 = '<bogus>test</bogus>';
$tidy2->parseString($html2);

echo $tidy->getStatus(); //1

echo $tidy2->getStatus(); //2
?>

    
```

</div>
