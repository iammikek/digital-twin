<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/htmldocument/savehtmlfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\HTMLDocument::saveHtmlFile

Serializes the document as an

HTML

file

# Description

    int Dom\HTMLDocument::saveHtmlFile(string $filename)

Serializes the document as an HTML file.

# Parameters

`filename`  
The path to the file to save to.

# Return Values

The number of bytes written on success, or `false` on failure.

# Errors/Exceptions

- Throws a ValueError if `filename` is an empty string or contains any null bytes.

# Examples

<div id="dom-htmldocument.savehtmlfile.example.basic" class="example">

<div class="title">

Dom\HTMLDocument::saveHtmlFile example

</div>

Serializes a document to an HTML file.

```
<?php
$dom = Dom\HTMLDocument::createFromString('<p>Hello, world!</p>');
$bytes = $dom->saveHtmlFile('/path/to/output.html');
echo "Saved $bytes bytes\n";
var_dump($bytes);
?>

   
```

    Saved 74 bytes
    int(74)

       

</div>

# See Also

Dom\HTMLDocument::saveHtml

Dom\HTMLDocument::saveXmlFile
