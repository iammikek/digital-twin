<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-set-object.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_set_object

Use XML Parser within an object

# Description

    true xml_set_object(XMLParser $parser, object $object)

This function allows to use `parser` inside `object`. All callback functions could be set with `xml_set_element_handler` etc and assumed to be methods of `object`.

# Parameters

`parser`  
A reference to the XML parser to use inside the object.

`object`  
The object where to use the XML parser.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | This function is now deprecated, instead pass proper `callable` values to `xml_set_` |

# Examples

<div class="example">

<div class="title">

`xml_set_object` example

</div>

```
<?php
class CustomXMLParser
{
    private $parser;

    function __construct() 
    {
        $this->parser = xml_parser_create();

        xml_set_object($this->parser, $this);
        xml_set_element_handler($this->parser, "tag_open", "tag_close");
        xml_set_character_data_handler($this->parser, "cdata");
    }

    function parse($data) 
    {
        xml_parse($this->parser, $data);
    }

    function tag_open($parser, $tag, $attributes) 
    {
        var_dump($tag, $attributes); 
    }

    function cdata($parser, $cdata) 
    {
        var_dump($cdata);
    }

    function tag_close($parser, $tag) 
    {
        var_dump($tag);
    }
}

$xml_parser = new CustomXMLParser();
$xml_parser->parse("<A ID='hallo'>PHP</A>");
?>

    
```

    string(1) "A"
    array(1) {
      ["ID"]=>
      string(5) "hallo"
    }
    string(3) "PHP"
    string(1) "A"

        

</div>
