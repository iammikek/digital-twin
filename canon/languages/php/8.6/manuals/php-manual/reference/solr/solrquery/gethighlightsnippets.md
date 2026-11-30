<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/gethighlightsnippets.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getHighlightSnippets

Returns the maximum number of highlighted snippets to generate per field

# Description

    int SolrQuery::getHighlightSnippets([string $field_override])

Returns the maximum number of highlighted snippets to generate per field. Accepts an optional field override

# Parameters

`field_override`  
The name of the field

# Return Values

Returns an integer on success and `null` if not set.
