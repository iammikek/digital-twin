<!-- Source: PHP Documentation, php/doc-en, reference/dom/domattr/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMAttr::\_\_construct

Creates a new

DOMAttr

object

# Description

<div data-wrapper="1" role="DOMAttr">

public

</div>

<div data-wrapper="1" role="DOMAttr">

DOMAttr::\_\_construct

</div>

<div data-wrapper="1" role="DOMAttr">

string

</div>

<div data-wrapper="1" role="DOMAttr">

name

</div>

<div data-wrapper="1" role="DOMAttr">

string

</div>

<div data-wrapper="1" role="DOMAttr">

value

</div>

<div data-wrapper="1" role="DOMAttr">

""

</div>

Creates a new DOMAttr object. This object is read only. It may be appended to a document, but additional nodes may not be appended to this node until the node is associated with a document. To create a writable node, use [???](#domdocument.createattribute).

# Parameters

`name`  
The tag name of the attribute.

`value`  
The value of the attribute.

# Examples

<div class="example">

<div class="title">

Creating a new `DOMAttr` object

</div>

```
<?php

$dom = new DOMDocument('1.0', 'utf-8');
$element = $dom->appendChild(new DOMElement('root'));
$attr = $element->setAttributeNode(new DOMAttr('attr', 'attrvalue'));
echo $dom->saveXML(); 

?>

    
```

    <?xml version="1.0" encoding="utf-8"?>
    <root attr="attrvalue"/>

        

</div>

# See Also

DOMDocument::createAttribute
