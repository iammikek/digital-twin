<!-- Source: PHP Documentation, php/doc-en, reference/dom/domentityreference/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMEntityReference::\_\_construct

Creates a new DOMEntityReference object

# Description

<div data-wrapper="1" role="DOMEntityReference">

public

</div>

<div data-wrapper="1" role="DOMEntityReference">

DOMEntityReference::\_\_construct

</div>

<div data-wrapper="1" role="DOMEntityReference">

string

</div>

<div data-wrapper="1" role="DOMEntityReference">

name

</div>

Creates a new `DOMEntityReference` object.

# Parameters

`name`  
The name of the entity reference.

# Examples

<div class="example">

<div class="title">

Creating a new DOMEntityReference

</div>

```
<?php

$dom = new DOMDocument('1.0', 'iso-8859-1');
$element = $dom->appendChild(new DOMElement('root'));
$entity = $element->appendChild(new DOMEntityReference('nbsp'));
echo $dom->saveXML(); /* <?xml version="1.0" encoding="iso-8859-1"?><root></root> */

?>

    
```

</div>

# See Also

DOMDocument::createEntityReference
