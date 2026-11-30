<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/save.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::save

Dumps the internal XML tree back into a file

# Description

    int DOMDocument::save(string $filename, [int $options = 0])

Creates an XML document from the DOM representation. This function is usually called after building a new dom document from scratch as in the example below.

# Parameters

`filename`  
The path to the saved XML document.

`options`  
Additional Options. Currently only [LIBXML_NOEMPTYTAG](#libxml.constants) is supported.

# Return Values

Returns the number of bytes written or `false` if an error occurred.

# Examples

<div class="example">

<div class="title">

Saving a DOM tree into a file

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

echo 'Wrote: ' . $doc->save("/tmp/test.xml") . ' bytes'; // Wrote: 72 bytes

?>

    
```

</div>

# See Also

DOMDocument::saveXML, DOMDocument::load, DOMDocument::loadXML
