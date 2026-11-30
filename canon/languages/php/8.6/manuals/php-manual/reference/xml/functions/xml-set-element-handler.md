<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-set-element-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_set_element_handler

Set up start and end element handlers

# Description

    true xml_set_element_handler(XMLParser $parser, callable $start_handler, callable $end_handler)

Sets the element handler functions for the XML `parser`.

`start_handler` is called when a new XML element is opened. `end_handler` is called when an XML element is closed.

# Parameters

`start_handler`  
The signature of the handler must be:

    void start_element_handler(XMLParser $parser, string $name, array $attributes)

`name`  
Contains the name of the element for which this handler is called. If [case-folding](#xml.case-folding) is in effect for this parser, the element name will be in uppercase letters.

`attributes`  
An associative array with the element's attributes. The array is empty if the element has no attributes. The keys of this array are the attribute names, the values are the attribute values. Attribute names are [case-folded](#xml.case-folding) on the same criteria as element names. Attribute values are *not* case-folded.

The order in which `attributes` is traversed is identical to the order in which the attributes were declared.

`end_handler`  
The signature of the handler must be:

    void end_element_handler(XMLParser $parser, string $name)

`name`  
Contains the name of the element for which this handler is called. If [case-folding](#xml.case-folding) is in effect for this parser, the element name will be in uppercase letters.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|
