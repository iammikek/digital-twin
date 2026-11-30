<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/getcsvcontrol.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::getCsvControl

Get the delimiter, enclosure and escape character for CSV

# Description

    array SplFileObject::getCsvControl()

Gets the delimiter, enclosure and escape character used for parsing CSV fields.

# Parameters

# Return Values

Returns an indexed array containing the delimiter, enclosure and escape character.

# Changelog

| Version | Description                                       |
|---------|---------------------------------------------------|
| 8.6.0   | This method has been deprecated.                  |
| 7.4.0   | The escape character can now be an empty string.  |
| 7.0.10  | Added the escape character to the returned array. |

# Examples

<div class="example">

<div class="title">

SplFileObject::getCsvControl example

</div>

```
<?php
$file = new SplFileObject("data.txt");
print_r($file->getCsvControl());
?>

    
```

    Array
    (
        [0] => ,
        [1] => "
        [2] => \
    )

        

</div>

# See Also

SplFileObject::setCsvControl

SplFileObject::fgetcsv

SplFileObject::fputcsv

fputcsv

fgetcsv

str_getcsv
