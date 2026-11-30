<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::\_\_construct

Creates a new SimpleXMLElement object

# Description

<div data-wrapper="1" role="SimpleXMLElement">

public

</div>

<div data-wrapper="1" role="SimpleXMLElement">

SimpleXMLElement::\_\_construct

</div>

<div data-wrapper="1" role="SimpleXMLElement">

string

</div>

<div data-wrapper="1" role="SimpleXMLElement">

data

</div>

<div data-wrapper="1" role="SimpleXMLElement">

int

</div>

<div data-wrapper="1" role="SimpleXMLElement">

options

</div>

<div data-wrapper="1" role="SimpleXMLElement">

0

</div>

<div data-wrapper="1" role="SimpleXMLElement">

bool

</div>

<div data-wrapper="1" role="SimpleXMLElement">

dataIsURL

</div>

<div data-wrapper="1" role="SimpleXMLElement">

false

</div>

<div data-wrapper="1" role="SimpleXMLElement">

string

</div>

<div data-wrapper="1" role="SimpleXMLElement">

namespaceOrPrefix

</div>

<div data-wrapper="1" role="SimpleXMLElement">

""

</div>

<div data-wrapper="1" role="SimpleXMLElement">

bool

</div>

<div data-wrapper="1" role="SimpleXMLElement">

isPrefix

</div>

<div data-wrapper="1" role="SimpleXMLElement">

false

</div>

Creates a new `SimpleXMLElement` object.

# Parameters

`data`  
A well-formed XML string or the path or URL to an XML document if `dataIsURL` is `true`.

`options`  
Optionally used to specify [additional Libxml parameters](#libxml.constants), which affect reading of XML documents. Options which affect the output of XML documents (e.g. `LIBXML_NOEMPTYTAG`) are silently ignored.

> [!NOTE]
> It may be necessary to pass `LIBXML_PARSEHUGE` to be able to process deeply nested XML or very large text nodes.

`dataIsURL`  
By default, `dataIsURL` is `false`. Use `true` to specify that `data` is a path or URL to an XML document instead of `string` data.

`namespaceOrPrefix`  
Namespace prefix or URI.

`isPrefix`  
`true` if `namespaceOrPrefix` is a prefix, `false` if it's a URI; defaults to `false`.

# Errors/Exceptions

Produces an `E_WARNING` error message for each error found in the XML data and additionally throws an `Exception` if the XML data could not be parsed.

> [!TIP]
> Use `libxml_use_internal_errors` to suppress all XML errors, and `libxml_get_errors` to iterate over them afterwards.

# Examples

> [!NOTE]
> Listed examples may include `examples/simplexml-data.php`, which refers to the XML string found in the first example of the [basic usage](#simplexml.examples-basic) guide.

<div class="example">

<div class="title">

Create a SimpleXMLElement object

</div>

```
<?php

include 'examples/simplexml-data.php';

$sxe = new SimpleXMLElement($xmlstr);
echo $sxe->movie[0]->title;

?>

    
```

    PHP: Behind the Parser

        

</div>

<div class="example">

<div class="title">

Create a SimpleXMLElement object from a URL

</div>

```
<?php

$sxe = new SimpleXMLElement('http://example.org/document.xml', 0, true);
echo $sxe->asXML();

?>

    
```

</div>

# See Also

[???](#simplexml.examples-basic), `simplexml_load_string`, `simplexml_load_file`, [???](#simplexml.examples-errors), `libxml_use_internal_errors`, `libxml_set_streams_context`
