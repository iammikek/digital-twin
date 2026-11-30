<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/savexml.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::saveXML

Dumps the internal XML tree back into a string

# Description

    string DOMDocument::saveXML([DOMNode $node = null], [int $options = 0])

Creates an XML document from the DOM representation. This function is usually called after building a new dom document from scratch as in the example below.

# Parameters

`node`  
Use this parameter to output only a specific node without XML declaration rather than the entire document.

`options`  

# Return Values

Returns the XML, or `false` if an error occurred.

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_WRONG_DOCUMENT_ERR`  
Raised if `node` is from another document.

# Changelog

| Version | Description                                             |
|---------|---------------------------------------------------------|
| 8.3.0   | [LIBXML_NOXMLDECL](#libxml.constants) is now supported. |

# Examples

<div class="example">

<div class="title">

Saving a DOM tree into a string

</div>

```
<?php

$doc = new DOMDocument('1.0');
// we want a nice output
$doc->formatOutput = true;

$root = $doc->createElement('book');
$root = $doc->appendChild($root);

$title = $doc->createElement('title');
$title = $root->appendChild($title);

$text = $doc->createTextNode('This is the title');
$text = $title->appendChild($text);

echo "Saving all the document:\n";
echo $doc->saveXML() . "\n";

echo "Saving only the title part:\n";
echo $doc->saveXML($title);

?>

    
```

    Saving all the document:
    <?xml version="1.0"?>
    <book>
      <title>This is the title</title>
    </book>

    Saving only the title part:
    <title>This is the title</title>

        

</div>

# See Also

DOMDocument::save, DOMDocument::load, DOMDocument::loadXML
