<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/asXML.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::asXML

Return a well-formed XML string based on SimpleXML element

# Description

    string SimpleXMLElement::asXML([string $filename = null])

The `asXML` method formats the parent object's data in XML version 1.0.

# Parameters

`filename`  
If a `string` value is provided, the function writes the data to the file rather than returning it.

# Return Values

If the `filename` isn't specified, this function returns a `string` on success and `false` on error. If the parameter is specified, it returns `true` if the file was written successfully and `false` otherwise.

# Changelog

| Version | Description                 |
|---------|-----------------------------|
| 8.0.0   | `filename` is nullable now. |

# Examples

<div class="example">

<div class="title">

Get XML

</div>

```
<?php
$string = <<<XML
<a>
 <b>
  <c>text</c>
  <c>stuff</c>
 </b>
 <d>
  <c>code</c>
 </d>
</a>
XML;

$xml = new SimpleXMLElement($string);

echo $xml->asXML();

?>

    
```

    <?xml version="1.0"?>
    <a>
     <b>
      <c>text</c>
      <c>stuff</c>
     </b>
     <d>
      <c>code</c>
     </d>
    </a>

        

</div>

`asXML` also works on Xpath results:

<div class="example">

<div class="title">

Using asXML() on SimpleXMLElement::xpath results

</div>

```
<?php
$string = <<<XML
<a>
 <b>
  <c>text</c>
  <c>stuff</c>
 </b>
 <d>
  <c>code</c>
 </d>
</a>
XML;

$xml = new SimpleXMLElement($string);

/* Search for <a><b><c> */
$result = $xml->xpath('/a/b/c');

foreach ($result as $node) {
    echo $node->asXML();
}
?>

    
```

    <c>text</c><c>stuff</c>

        

</div>

# See Also

SimpleXMLElement::\_\_toString, [???](#simplexml.examples-basic)
