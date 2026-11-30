<!-- Source: PHP Documentation, php/doc-en, reference/dom/domtext/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMText::\_\_construct

Creates a new

DOMText

object

# Description

<div data-wrapper="1" role="DOMText">

public

</div>

<div data-wrapper="1" role="DOMText">

DOMText::\_\_construct

</div>

<div data-wrapper="1" role="DOMText">

string

</div>

<div data-wrapper="1" role="DOMText">

data

</div>

<div data-wrapper="1" role="DOMText">

""

</div>

Creates a new `DOMText` object.

# Parameters

`data`  
The value of the text node. If not supplied an empty text node is created.

# Examples

<div class="example">

<div class="title">

Creating a new DOMText

</div>

```
<?php

$dom = new DOMDocument('1.0', 'iso-8859-1');
$element = $dom->appendChild(new DOMElement('root'));
$text = $element->appendChild(new DOMText('root value'));
echo $dom->saveXML(); /* <?xml version="1.0" encoding="iso-8859-1"?><root>root value</root> */

?>

    
```

</div>

# See Also

DOMDocument::createTextNode
