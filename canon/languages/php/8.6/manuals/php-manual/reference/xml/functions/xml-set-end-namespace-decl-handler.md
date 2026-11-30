<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-set-end-namespace-decl-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_set_end_namespace_decl_handler

Set up end namespace declaration handler

# Description

    true xml_set_end_namespace_decl_handler(XMLParser $parser, callable $handler)

Set a handler to be called when leaving the scope of a namespace declaration. This will be called, for each namespace declaration, after the handler for the end tag of the element in which the namespace was declared.

> [!CAUTION]
> This event is not supported under libXML, so a registered handler wouldn't be called.

# Parameters

`handler`  
The signature of the handler must be:

    handler(XMLParser $parser, string $prefix)

`prefix`  
The prefix is a string used to reference the namespace within an XML object. `false` if no prefix exists.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`xml_set_start_namespace_decl_handler`
