<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::\_\_construct

Creates a new DOMDocument object

# Description

<div data-wrapper="1" role="DOMDocument">

public

</div>

<div data-wrapper="1" role="DOMDocument">

DOMDocument::\_\_construct

</div>

<div data-wrapper="1" role="DOMDocument">

string

</div>

<div data-wrapper="1" role="DOMDocument">

version

</div>

<div data-wrapper="1" role="DOMDocument">

"1.0"

</div>

<div data-wrapper="1" role="DOMDocument">

string

</div>

<div data-wrapper="1" role="DOMDocument">

encoding

</div>

<div data-wrapper="1" role="DOMDocument">

""

</div>

Creates a new `DOMDocument` object.

# Parameters

`version`  
The version number of the document as part of the XML declaration.

`encoding`  
The encoding of the document as part of the XML declaration.

# Examples

<div class="example">

<div class="title">

Creating a new DOMDocument

</div>

```
<?php

$dom = new DOMDocument('1.0', 'iso-8859-1');

echo $dom->saveXML(); /* <?xml version="1.0" encoding="iso-8859-1"?> */

?>

    
```

</div>

# See Also

DOMImplementation::createDocument
