<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-set-notation-decl-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_set_notation_decl_handler

Set up notation declaration handler

# Description

    true xml_set_notation_decl_handler(XMLParser $parser, callable $handler)

Sets the notation declaration handler function for the XML parser `parser`.

A notation declaration is part of the document's DTD and has the following format:

```
<!NOTATION <parameter>name</parameter>
{ <parameter>systemId</parameter> | <parameter>publicId</parameter>?>

   
```

See [section 4.7 of the XML 1.0 spec](https://www.w3.org/TR/1998/REC-xml-19980210#Notations) for the definition of notation declarations.

# Parameters

`handler`  
The signature of the handler must be:

    void handler(XMLParser $parser, string $notation_name, string $base, string $system_id, string $public_id)

`notation_name`  
This is the notation's name, as per the notation format described above.

`base`  
This is the base for resolving the system identifier (`system_id`) of the notation declaration.

`system_id`  
System identifier of the external notation declaration.

`public_id`  
Public identifier of the external notation declaration.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|
