<!-- Source: PHP Documentation, php/doc-en, reference/libxml/functions/libxml-get-external-entity-loader.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

libxml_get_external_entity_loader

Get the current external entity loader

# Description

    callable libxml_get_external_entity_loader()

Get external entity loader previously installed by `libxml_set_external_entity_loader`.

# Parameters

# Return Values

The external entity loader previously installed by `libxml_set_external_entity_loader`. If that function was never called, or if it was called with `null`, `null` will be returned.

# See Also

libxml_set_external_entity_loader
