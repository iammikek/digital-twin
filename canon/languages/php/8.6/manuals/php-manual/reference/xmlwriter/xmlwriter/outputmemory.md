<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/outputmemory.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::outputMemory

xmlwriter_output_memory

Returns current buffer

# Description

    string XMLWriter::outputMemory([bool $flush = true])

    string xmlwriter_output_memory(XMLWriter $writer, [bool $flush = true])

Returns the current buffer.

# Parameters

`flush`  
Whether to flush the output buffer or not. Default is `true`.

# Return Values

Returns the current buffer as a string.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

XMLWriter::flush
