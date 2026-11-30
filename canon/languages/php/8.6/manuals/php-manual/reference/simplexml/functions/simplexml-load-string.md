<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/functions/simplexml-load-string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

simplexml_load_string

Interprets a string of XML into an object

# Description

    SimpleXMLElement simplexml_load_string(string $data, [string $class_name = SimpleXMLElement::class], [int $options = 0], [string $namespace_or_prefix = ""], [bool $is_prefix = false])

Takes a well-formed XML string and returns it as an object.

# Parameters

`data`  
A well-formed XML string

`class_name`  
You may use this optional parameter so that `simplexml_load_string` will return an object of the specified class. That class should extend the `SimpleXMLElement` class.

`options`  

`namespace_or_prefix`  
Namespace prefix or URI.

`is_prefix`  
`true` if `namespace_or_prefix` is a prefix, `false` if it's a URI; defaults to `false`.

# Return Values

Returns an `object` of class `SimpleXMLElement` with properties containing the data held within the xml document,.

When `LIBXML_RECOVER` is set in `options` and the input is not empty but no root element can be recovered, an uninitialized `SimpleXMLElement` is returned instead of `false`.

# Errors/Exceptions

Produces an `E_WARNING` error message for each error found in the XML data.

> [!TIP]
> Use `libxml_use_internal_errors` to suppress all XML errors, and `libxml_get_errors` to iterate over them afterwards.

Throws a ValueError if `options` does not fit in an `int`.

# Changelog

| Version | Description                                                       |
|---------|-------------------------------------------------------------------|
| 8.0.0   | A ValueError is now thrown if `options` does not fit in an `int`. |

# Examples

<div class="example">

<div class="title">

Interpret an XML string

</div>

```
<?php
$string = <<<XML
<?xml version='1.0'?> 
<document>
 <title>Forty What?</title>
 <from>Joe</from>
 <to>Jane</to>
 <body>
  I know that's the answer -- but what's the question?
 </body>
</document>
XML;

$xml = simplexml_load_string($string);

print_r($xml);
?>

    
```

    SimpleXMLElement Object
    (
        [title] => Forty What?
        [from] => Joe
        [to] => Jane
        [body] =>
      I know that's the answer -- but what's the question?

    )

        

At this point, you can go about using `$xml->body` and such.

</div>

# See Also

`simplexml_load_file`, SimpleXMLElement::\_\_construct, [???](#simplexml.examples-errors), `libxml_use_internal_errors`, [???](#simplexml.examples-basic)
