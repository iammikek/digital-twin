<!-- Source: PHP Documentation, php/doc-en, reference/fdf/functions/fdf-set-encoding.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdf_set_encoding

Sets FDF character encoding

# Description

    bool fdf_set_encoding(resource $fdf_document, string $encoding)

Sets the character encoding for the FDF document.

# Parameters

`fdf_document`  
The FDF document handle, returned by `fdf_create`, `fdf_open` or `fdf_open_string`.

`encoding`  
The encoding name. The following values are supported: "`Shift-JIS`", "`UHC`", "`GBK`" and "`BigFive`".

An empty string resets the encoding to the default `PDFDocEncoding/Unicode` scheme.

# Return Values
