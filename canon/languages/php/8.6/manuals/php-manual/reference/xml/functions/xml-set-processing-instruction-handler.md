<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-set-processing-instruction-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_set_processing_instruction_handler

Set up processing instruction (PI) handler

# Description

    true xml_set_processing_instruction_handler(XMLParser $parser, callable $handler)

Sets the processing instruction (PI) handler function for the XML parser `parser`.

A processing instruction has the following format:

```
<?target
data
?>

   
```

> [!CAUTION]
> PHP code is delimited by the `<?php` processing instruction. As such it is possible to have PHP code within an XML document. However, the PI end tag (`?>`) must not be part of the data. If a PI end tag exists as part of the embedded PHP code, the rest of the PHP code and the "real" PI end tag, will be treated as character data.

# Parameters

`handler`  
The signature of the handler must be:

    void handler(XMLParser $parser, string $target, string $data)

`target`  
The processing instruction target.

`data`  
The processing instruction data.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|
