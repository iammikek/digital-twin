<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/text.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::text

xmlwriter_text

Write text

# Description

    bool XMLWriter::text(string $content)

    bool xmlwriter_text(XMLWriter $writer, string $content)

Writes a text.

# Parameters

`content`  
The contents of the text. The characters `<`, `>`, `&` and `"` are written as entity references (i.e. `&lt;`, `&gt;`, `&amp;` and `&quot;`, respectively). All other characters including `'` are written literally. To write the special XML characters literally, or to write literal entity references, `xmlwriter_write_raw` has to be used.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|
