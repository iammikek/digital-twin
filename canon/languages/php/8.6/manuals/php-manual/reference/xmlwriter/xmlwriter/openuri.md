<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/openuri.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::openUri

xmlwriter_open_uri

Create new xmlwriter using source uri for output

# Description

    bool XMLWriter::openUri(string $uri)

    XMLWriter xmlwriter_open_uri(string $uri)

Creates a new `XMLWriter` using `uri` for the output.

# Parameters

`uri`  
The URI of the resource for the output.

# Return Values

:

: Returns a new `XMLWriter` instance for later use with the xmlwriter functions on success, .

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function returns now an `XMLWriter` instance on success. Previously, a `resource` has been returned in this case. |

# Examples

<div id="xmlwriter-open-uri.example.basic" class="example">

<div class="title">

Direct output of XML

</div>

It is possible to directly output XML by using the [php://output stream wrapper](#wrappers.php.output).

```
<?php
$out =new XMLWriter();
$out->openURI('php://output');
?>

   
```

</div>

# Notes

> [!NOTE]
> On Windows, files opened with this function are locked until the writer is released.

# See Also

XMLWriter::openMemory
