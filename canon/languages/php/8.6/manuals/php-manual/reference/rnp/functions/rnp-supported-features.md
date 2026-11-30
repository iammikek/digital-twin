<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-supported-features.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_supported_features

Get supported features in JSON format

# Description

    string rnp_supported_features(string $type)

Get the JSON formatted string containing array of supported rnp feature values (algorithms, curves, etc) by type.

# Parameters

`type`  
See RNP_FEATURE\_\* constants for supported values.

# Return Values

String containing JSON formatted array of supported algorithms, curves, etc.
