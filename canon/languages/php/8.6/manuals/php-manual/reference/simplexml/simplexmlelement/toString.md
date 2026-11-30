<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/toString.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::\_\_toString

Returns the string content

# Description

    string SimpleXMLElement::__toString()

Returns text content that is directly in this element. Does not return text content that is inside this element's children.

# Parameters

# Return Values

Returns the string content on success or an empty string on failure.

# Examples

<div class="example">

<div class="title">

Get string content

</div>

```
<?php
$xml = new SimpleXMLElement('<a>1 <b>2 </b>3</a>');
echo $xml;
?>

    
```

    1 3

        

</div>

# See Also

SimpleXMLElement::asXML
