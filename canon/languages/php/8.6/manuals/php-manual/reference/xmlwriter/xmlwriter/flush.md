<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/flush.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::flush

xmlwriter_flush

Flush current buffer

# Description

    string XMLWriter::flush([bool $empty = true])

    string xmlwriter_flush(XMLWriter $writer, [bool $empty = true])

Flushes the current buffer.

# Parameters

`empty`  
Whether to empty the buffer or not. Default is `true`.

# Return Values

If you opened the writer in memory, this function returns the generated XML buffer, Else, if using URI, this function will write the buffer and return the number of written bytes.

# Changelog

| Version | Description                                 |
|---------|---------------------------------------------|
| 8.0.0   | This function can no longer return `false`. |
