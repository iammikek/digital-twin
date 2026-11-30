<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/htmldocument/savexmlfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\HTMLDocument::saveXmlFile

Serializes the document as an

XML

file

# Description

    int Dom\HTMLDocument::saveXmlFile(string $filename, [int $options = 0])

Serializes the document as an XML file.

# Parameters

`filename`  
The path to the file to save to.

`options`  

# Return Values

The number of bytes written on success, or `false` on failure.

# Errors/Exceptions

- Throws a ValueError if `filename` is an empty string or contains any null bytes.

# Examples

<div id="dom-htmldocument.savexmlfile.example.basic" class="example">

<div class="title">

Dom\HTMLDocument::saveXmlFile example

</div>

Serializes a document to an XML file.

```
<?php
$dom = Dom\HTMLDocument::createFromString('<p>Hello, world!</p>');
$bytes = $dom->saveXmlFile('/path/to/output.xml');
echo "Saved $bytes bytes\n";
var_dump($bytes);
?>

   
```

    Saved 168 bytes
    int(168)

       

</div>

# See Also

Dom\HTMLDocument::saveXml

Dom\HTMLDocument::saveHtmlFile
