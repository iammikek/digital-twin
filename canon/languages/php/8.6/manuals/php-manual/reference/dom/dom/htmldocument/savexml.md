<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/htmldocument/savexml.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\HTMLDocument::saveXml

Serializes the document as an

XML

string

# Description

    string Dom\HTMLDocument::saveXml([Dom\Node $node = null], [int $options = 0])

Serializes the document as an XML string.

# Parameters

`node`  
The node to serialize. If not provided, the entire document is serialized.

`options`  

# Return Values

The serialized XML document string in the current document encoding, or `false` on failure.

# Errors/Exceptions

# Examples

<div id="dom-htmldocument.savexml.example.basic" class="example">

<div class="title">

Dom\HTMLDocument::saveXml example

</div>

Serializes a document to an XML string.

```
<?php
$dom = Dom\HTMLDocument::createFromString('<p>Hello, world!</p>');
echo $dom->saveXml();
?>

   
```

    <?xml version="1.0" encoding="UTF-8" standalone="yes"?>

    <html xmlns="http://www.w3.org/1999/xhtml"><head></head><body><p>Hello, world!</p></body></html>

       

</div>

# See Also

Dom\HTMLDocument::saveXmlFile

Dom\XMLDocument::saveHtml
