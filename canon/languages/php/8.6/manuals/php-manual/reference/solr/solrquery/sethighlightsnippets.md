<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/sethighlightsnippets.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setHighlightSnippets

Sets the maximum number of highlighted snippets to generate per field

# Description

    SolrQuery SolrQuery::setHighlightSnippets(int $value, [string $field_override])

Sets the maximum number of highlighted snippets to generate per field

# Parameters

`value`  
The maximum number of highlighted snippets to generate per field

`field_override`  
The name of the field.

# Return Values

Returns the current SolrQuery object, if the return value is used.
