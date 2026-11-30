<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-set-character-data-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_set_character_data_handler

Set up character data handler

# Description

    true xml_set_character_data_handler(XMLParser $parser, callable $handler)

Sets the character data handler function for the XML parser `parser`.

# Parameters

`handler`  
The signature of the handler must be:

    void handler(XMLParser $parser, string $data)

`data`  
Character data as a string.

Character data handler is called for every piece of a text in the XML document. It can be called multiple times inside each fragment (e.g. for non-ASCII strings).

# Return Values

# Changelog

| Version | Description |
|---------|-------------|
