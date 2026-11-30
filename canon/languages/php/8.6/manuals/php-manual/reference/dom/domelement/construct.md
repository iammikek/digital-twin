<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::\_\_construct

Creates a new DOMElement object

# Description

<div data-wrapper="1" role="DOMElement">

public

</div>

<div data-wrapper="1" role="DOMElement">

DOMElement::\_\_construct

</div>

<div data-wrapper="1" role="DOMElement">

string

</div>

<div data-wrapper="1" role="DOMElement">

qualifiedName

</div>

<div data-wrapper="1" role="DOMElement">

string

</div>

<div data-wrapper="1" role="DOMElement">

null

</div>

<div data-wrapper="1" role="DOMElement">

value

</div>

<div data-wrapper="1" role="DOMElement">

null

</div>

<div data-wrapper="1" role="DOMElement">

string

</div>

<div data-wrapper="1" role="DOMElement">

namespace

</div>

<div data-wrapper="1" role="DOMElement">

""

</div>

Creates a new `DOMElement` object. This object is read only. It may be appended to a document, but additional nodes may not be appended to this node until the node is associated with a document. To create a writeable node, use [???](#domdocument.createelement) or [???](#domdocument.createelementns).

# Parameters

`qualifiedName`  
The tag name of the element. When also passing in namespaceURI, the element name may take a prefix to be associated with the URI.

`value`  
The value of the element.

`namespace`  
A namespace URI to create the element within a specific namespace.

# Examples

<div class="example">

<div class="title">

Creating a new DOMElement

</div>

```
<?php

$dom = new DOMDocument('1.0', 'iso-8859-1');
$element = $dom->appendChild(new DOMElement('root'));
$element_ns = new DOMElement('pr:node1', 'thisvalue', 'http://xyz');
$element->appendChild($element_ns);
echo $dom->saveXML(); /* <?xml version="1.0" encoding="iso-8859-1"?>
<root><pr:node1 xmlns:pr="http://xyz">thisvalue</pr:node1></root> */

?>

    
```

</div>

# See Also

DOMDocument::createElement, DOMDocument::createElementNS
