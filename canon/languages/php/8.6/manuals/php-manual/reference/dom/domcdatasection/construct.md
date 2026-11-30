<!-- Source: PHP Documentation, php/doc-en, reference/dom/domcdatasection/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMCdataSection::\_\_construct

Constructs a new DOMCdataSection object

# Description

<div data-wrapper="1" role="DOMCdataSection">

public

</div>

<div data-wrapper="1" role="DOMCdataSection">

DOMCdataSection::\_\_construct

</div>

<div data-wrapper="1" role="DOMCdataSection">

string

</div>

<div data-wrapper="1" role="DOMCdataSection">

data

</div>

Constructs a new CDATA node. This works like the `DOMText` class.

# Parameters

`data`  
The value of the CDATA node. If not supplied, an empty CDATA node is created.

# Examples

<div id="domcdatasection.construct.examples.basic" class="example">

<div class="title">

Creating a new DOMCdataSection object

</div>

```
<?php

$dom = new DOMDocument('1.0', 'utf-8');
$element = $dom->appendChild(new DOMElement('root'));
$text = $element->appendChild(new DOMCdataSection('root value'));
echo $dom->saveXML();

?>

    
```

    <?xml version="1.0" encoding="utf-8"?>
    <root><![CDATA[root value]]></root>

        

</div>

# See Also

DOMText::\_\_construct, DOMDocument::createTextNode
