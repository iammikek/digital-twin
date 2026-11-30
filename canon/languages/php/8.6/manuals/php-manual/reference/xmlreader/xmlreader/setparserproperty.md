<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/setparserproperty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::setParserProperty

Set parser options

# Description

    bool XMLReader::setParserProperty(int $property, bool $value)

Set parser options. The options must be set after XMLReader::open or XMLReader::XML are called and before the first XMLReader::read call.

# Parameters

`property`  
One of the [parser option constants](#xmlreader.constants).

`value`  
If set to `true` the option will be enabled otherwise will be disabled.

# Return Values
