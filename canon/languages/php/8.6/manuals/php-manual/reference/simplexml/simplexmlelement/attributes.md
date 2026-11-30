<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/attributes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::attributes

Identifies an element's attributes

# Description

    SimpleXMLElement SimpleXMLElement::attributes([string $namespaceOrPrefix = null], [bool $isPrefix = false])

This function provides the attributes and values defined within an xml tag.

# Parameters

`namespaceOrPrefix`  
An optional namespace for the retrieved attributes

`isPrefix`  
Default to `false`

# Return Values

Returns a `SimpleXMLElement` object that can be iterated over to loop through the attributes on the tag.

Returns `null` if called on a `SimpleXMLElement` object that already represents an attribute and not a tag.

# Examples

<div class="example">

<div class="title">

Interpret an XML string

</div>

```
<?php
$string = <<<XML
<a>
 <foo name="one" game="lonely">1</foo>
</a>
XML;

$xml = simplexml_load_string($string);
foreach($xml->foo[0]->attributes() as $a => $b) {
    echo $a,'="',$b,"\"\n";
}
?>

    
```

    name="one"
    game="lonely"

        

</div>

# See Also

[???](#simplexml.examples-basic)
