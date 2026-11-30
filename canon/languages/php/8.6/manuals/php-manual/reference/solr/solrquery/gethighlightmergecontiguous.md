<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/gethighlightmergecontiguous.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getHighlightMergeContiguous

Returns whether or not the collapse contiguous fragments into a single fragment

# Description

    bool SolrQuery::getHighlightMergeContiguous([string $field_override])

Returns whether or not the collapse contiguous fragments into a single fragment. Accepts an optional field override.

# Parameters

`field_override`  
The name of the field

# Return Values

Returns a boolean on success and `null` if not set.
