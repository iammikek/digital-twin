<!-- Source: PHP Documentation, php/doc-en, reference/dom/domprocessinginstruction/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMProcessingInstruction::\_\_construct

Creates a new

DOMProcessingInstruction

object

# Description

<div data-wrapper="1" role="DOMProcessingInstruction">

public

</div>

<div data-wrapper="1" role="DOMProcessingInstruction">

DOMProcessingInstruction::\_\_construct

</div>

<div data-wrapper="1" role="DOMProcessingInstruction">

string

</div>

<div data-wrapper="1" role="DOMProcessingInstruction">

name

</div>

<div data-wrapper="1" role="DOMProcessingInstruction">

string

</div>

<div data-wrapper="1" role="DOMProcessingInstruction">

value

</div>

<div data-wrapper="1" role="DOMProcessingInstruction">

""

</div>

Creates a new `DOMProcessingInstruction` object. This object is read only. It may be appended to a document, but additional nodes may not be appended to this node until the node is associated with a document. To create a writeable node, use [???](#domdocument.createprocessinginstruction).

# Parameters

`name`  
The tag name of the processing instruction.

`value`  
The value of the processing instruction.

# Examples

<div class="example">

<div class="title">

Creating a new `DOMProcessingInstruction` object

</div>

```
<?php

$dom = new DOMDocument('1.0', 'UTF-8');
$html = $dom->appendChild(new DOMElement('html'));
$body = $html->appendChild(new DOMElement('body'));
$pinode = new DOMProcessingInstruction('php', 'echo "Hello World"; ');
$body->appendChild($pinode);
echo $dom->saveXML(); 

?>

    
```

```
<?xml version="1.0" encoding="UTF-8"?>
<html><body><?php echo "Hello World"; ?></body></html>

    
```

</div>

# See Also

DOMDocument::createProcessingInstruction
