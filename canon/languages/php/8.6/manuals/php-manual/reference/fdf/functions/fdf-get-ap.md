<!-- Source: PHP Documentation, php/doc-en, reference/fdf/functions/fdf-get-ap.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdf_get_ap

Get the appearance of a field

# Description

    bool fdf_get_ap(resource $fdf_document, string $field, int $face, string $filename)

Gets the appearance of a `field` (i.e. the value of the /AP key) and stores it in a file.

# Parameters

`fdf_document`  
The FDF document handle, returned by `fdf_create`, `fdf_open` or `fdf_open_string`.

`field`  

`face`  
The possible values are `FDFNormalAP`, `FDFRolloverAP` and `FDFDownAP`.

`filename`  
The appearance will be stored in this parameter.

# Return Values
