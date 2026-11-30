<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/getNamespaces.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::getNamespaces

Returns namespaces used in document

# Description

    array SimpleXMLElement::getNamespaces([bool $recursive = false])

Returns namespaces used in document

# Parameters

`recursive`  
If specified, returns all namespaces used in parent and child nodes. Otherwise, returns only namespaces used in root node.

# Return Values

The `getNamespaces` method returns an `array` of namespace names with their associated URIs.

# Examples

<div class="example">

<div class="title">

Get document namespaces in use

</div>

```
<?php

$xml = <<<XML
<?xml version="1.0" standalone="yes"?>
<people xmlns:p="http://example.org/ns" xmlns:t="http://example.org/test">
    <p:person id="1">John Doe</p:person>
    <p:person id="2">Susie Q. Public</p:person>
</people>
XML;
 
$sxe = new SimpleXMLElement($xml);

$namespaces = $sxe->getNamespaces(true);
var_dump($namespaces);

?>

    
```

    array(1) {
      ["p"]=>
      string(21) "http://example.org/ns"
    }

        

</div>

# See Also

SimpleXMLElement::getDocNamespaces, SimpleXMLElement::registerXPathNamespace
