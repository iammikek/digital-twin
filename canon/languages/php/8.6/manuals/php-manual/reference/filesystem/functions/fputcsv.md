<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fputcsv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fputcsv

Format line as CSV and write to file pointer

# Description

    int fputcsv(resource $stream, array $fields, [string $separator = ","], [string $enclosure = "\""], [string $escape = "\\"], [string $eol = "\n"])

`fputcsv` formats a line (passed as a `fields` array) as CSV and writes it (terminated by a `eol`) to the specified `stream`.

# Parameters

`stream`  

`fields`  
An array of `string`s.

`eol`  
The optional `eol` parameter sets a custom End of Line sequence.

> [!NOTE]
> If an `enclosure` character is contained in a field, it will be escaped by doubling it, unless it is immediately preceded by an `escape`.

# Return Values

Returns the length of the written string .

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | The optional `eol` parameter has been added. |
| 7.4.0 | The `escape` parameter now also accepts an empty string to disable the proprietary escape mechanism. |

# Examples

<div class="example">

<div class="title">

`fputcsv` example

</div>

```
<?php

$list = [
    ['aaa', 'bbb', 'ccc', 'dddd'],
    ['123', '456', '789'],
    ['"aaa"', '"bbb"']
];

$fp = fopen('file.csv', 'w');

foreach ($list as $fields) {
    fputcsv($fp, $fields, ',', '"', '');
}

fclose($fp);
?>

    
```

The above example will write the following to `file.csv`:

    aaa,bbb,ccc,dddd
    123,456,789
    """aaa""","""bbb"""


        

</div>

# See Also

fgetcsv

str_getcsv

SplFileObject::fgetcsv

SplFileObject::fputcsv

SplFileObject::setCsvControl

SplFileObject::getCsvControl
