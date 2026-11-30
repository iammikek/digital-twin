<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/gethighlightalternatefield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getHighlightAlternateField

Returns the highlight field to use as backup or default

# Description

    string SolrQuery::getHighlightAlternateField([string $field_override])

Returns the highlight field to use as backup or default. It accepts an optional override.

# Parameters

`field_override`  
The name of the field

# Return Values

Returns a string on success and `null` if not set.
