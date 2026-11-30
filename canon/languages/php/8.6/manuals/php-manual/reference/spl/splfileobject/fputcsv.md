<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/fputcsv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::fputcsv

Write a field array as a CSV line

# Description

    int SplFileObject::fputcsv(array $fields, [string $separator = ","], [string $enclosure = "\""], [string $escape = "\\"], [string $eol = "\n"])

Writes the `fields` array to the file as a CSV line.

# Parameters

`fields`  
An array of values.

`eol`  
The optional `eol` parameter sets a custom End of Line sequence.

> [!NOTE]
> If an `enclosure` character is contained in a field, it will be escaped by doubling it, unless it is immediately preceded by an `escape`.

# Return Values

Returns the length of the written string.

# Changelog

| Version | Description |
|----|----|
| 8.6.0 | This method has been deprecated. |
| 8.1.0 | The optional `eol` parameter has been added. |
| 7.4.0 | The `escape` parameter now also accepts an empty string to disable the proprietary escape mechanism. |

# Examples

<div id="splfileobject.fputcsv.examples.basic" class="example">

<div class="title">

SplFileObject::fputcsv example

</div>

```
<?php

$list = array (
    array('aaa', 'bbb', 'ccc', 'dddd'),
    array('123', '456', '789'),
    array('"aaa"', '"bbb"')
);

$file = new SplFileObject('file.csv', 'w');

foreach ($list as $fields) {
    $file->fputcsv($fields, ',', '"', '');
}

?>

    
```

The above example will write the following to `file.csv`:

    aaa,bbb,ccc,dddd
    123,456,789
    """aaa""","""bbb"""


        

</div>

# See Also

SplFileObject::fgetcsv

SplFileObject::setCsvControl

SplFileObject::getCsvControl

fputcsv

fgetcsv

str_getcsv
