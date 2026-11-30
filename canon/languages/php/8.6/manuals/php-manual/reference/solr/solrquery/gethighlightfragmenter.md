<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/gethighlightfragmenter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getHighlightFragmenter

Returns the text snippet generator for highlighted text

# Description

    string SolrQuery::getHighlightFragmenter([string $field_override])

Returns the text snippet generator for highlighted text. Accepts an optional field override.

# Parameters

`field_override`  
The name of the field

# Return Values

Returns a string on success and `null` if not set.
