<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-set-start-namespace-decl-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_set_start_namespace_decl_handler

Set up start namespace declaration handler

# Description

    true xml_set_start_namespace_decl_handler(XMLParser $parser, callable $handler)

Set a handler to be called when a namespace is declared. Namespace declarations occur inside start tags. But the namespace declaration start handler is called before the start tag handler for each namespace declared in that start tag.

# Parameters

`handler`  
The signature of the handler must be:

    void handler(XMLParser $parser, string $prefix, string $uri)

`prefix`  
The prefix is a string used to reference the namespace within an XML object. `false` if no prefix exists.

`uri`  
Uniform Resource Identifier (URI) of namespace.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`xml_set_end_namespace_decl_handler`
