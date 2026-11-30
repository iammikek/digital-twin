<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-set-default-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_set_default_handler

Set up default handler

# Description

    true xml_set_default_handler(XMLParser $parser, callable $handler)

Sets the default handler function for the XML parser `parser`.

# Parameters

`handler`  
The signature of the handler must be:

    void handler(XMLParser $parser, string $data)

`data`  
`data` contains the character data. This may be the XML declaration, document type declaration, entities or other data for which no other handler exists.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|
