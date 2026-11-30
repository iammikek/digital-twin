<!-- Source: PHP Documentation, php/doc-en, reference/dom/domcomment/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMComment::\_\_construct

Creates a new DOMComment object

# Description

<div data-wrapper="1" role="DOMComment">

public

</div>

<div data-wrapper="1" role="DOMComment">

DOMComment::\_\_construct

</div>

<div data-wrapper="1" role="DOMComment">

string

</div>

<div data-wrapper="1" role="DOMComment">

data

</div>

<div data-wrapper="1" role="DOMComment">

""

</div>

Creates a new `DOMComment` object. This object is read only. It may be appended to a document, but additional nodes may not be appended to this node until the node is associated with a document. To create a writeable node, use [???](#domdocument.createcomment).

# Parameters

`data`  
The value of the comment.

# Examples

<div class="example">

<div class="title">

Creating a new DOMComment

</div>

```
<?php

$dom = new DOMDocument('1.0', 'iso-8859-1');
$element = $dom->appendChild(new DOMElement('root'));
$comment = $element->appendChild(new DOMComment('root comment'));
echo $dom->saveXML(); /* <?xml version="1.0" encoding="iso-8859-1"?><root><!--root comment--></root> */

?>

    
```

</div>

# See Also

DOMDocument::createComment
