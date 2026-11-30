<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/getName.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::getName

Gets the name of the XML element

# Description

    string SimpleXMLElement::getName()

Gets the name of the XML element.

# Parameters

# Return Values

The `getName` method returns as a `string` the name of the XML tag referenced by the SimpleXMLElement object.

# Examples

> [!NOTE]
> Listed examples may include `examples/simplexml-data.php`, which refers to the XML string found in the first example of the [basic usage](#simplexml.examples-basic) guide.

<div class="example">

<div class="title">

Get XML element names

</div>

```
<?php
include 'examples/simplexml-data.php';
$sxe = new SimpleXMLElement($xmlstr);

echo $sxe->getName() . "\n";

foreach ($sxe->children() as $child)
{
    echo $child->getName() . "\n";
}

?>

    
```

    movies
    movie

        

</div>
