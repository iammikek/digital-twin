<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/lookupnamespace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::lookupNamespace

Lookup namespace for a prefix

# Description

    string XMLReader::lookupNamespace(string $prefix)

Lookup in scope namespace for a given prefix.

# Parameters

`prefix`  
String containing the prefix.

# Return Values

The value of the namespace, or `null` if no namespace exists.

# Changelog

| Version | Description                                 |
|---------|---------------------------------------------|
| 8.0.0   | This function can no longer return `false`. |
