<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/getelementbyid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::getElementById

Searches for an element with a certain id

# Description

    DOMElement DOMDocument::getElementById(string $elementId)

This function is similar to [???](#domdocument.getelementsbytagname) but searches for an element with a given id.

For this function to work, you will need either to set some ID attributes with [???](#domelement.setidattribute) or a DTD which defines an attribute to be of type ID. In the latter case, you will need to validate your document with [???](#domdocument.validate) or [DOMDocument::\$validateOnParse](#domdocument.props.validateonparse) before using this function.

# Parameters

`elementId`  
The unique id value for an element.

# Return Values

Returns the `DOMElement` or `null` if the element is not found.

# Examples

<div class="example">

<div class="title">

DOMDocument::getElementById() Example

</div>

```
<?php

$doc = new DomDocument;

// We need to validate our document before referring to the id
$doc->validateOnParse = true;
$doc->load('examples/book.xml');

echo "The element whose id is 'php-basics' is: " . $doc->getElementById('php-basics')->tagName . "\n";

?>

   
```

    The element whose id is 'php-basics' is: book 

       

</div>

# See Also

DOMDocument::getElementsByTagName
