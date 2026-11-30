<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/setcsvcontrol.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::setCsvControl

Set the delimiter, enclosure and escape character for CSV

# Description

    void SplFileObject::setCsvControl([string $separator = ","], [string $enclosure = "\""], [string $escape = "\\"])

Sets the delimiter, enclosure and escape character for parsing CSV fields.

# Parameters

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.6.0 | This method has been deprecated. |
| 7.4.0 | The `escape` parameter now also accepts an empty string to disable the proprietary escape mechanism. |

# Examples

<div class="example">

<div class="title">

SplFileObject::setCsvControl example

</div>

```
<?php
$file = new SplFileObject("data.csv");
$file->setFlags(SplFileObject::READ_CSV);
$file->setCsvControl('|');
foreach ($file as $row) {
    list ($fruit, $quantity) = $row;
    // Do something with values
}
?>

    
```

Contents of data.csv

```
<?php
apples|20
bananas|14
cherries|87
?>

    
```

</div>

# See Also

SplFileObject::getCsvControl

SplFileObject::fgetcsv

SplFileObject::fputcsv

fputcsv

fgetcsv

str_getcsv
