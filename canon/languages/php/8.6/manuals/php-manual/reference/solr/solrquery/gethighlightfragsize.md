<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/gethighlightfragsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getHighlightFragsize

Returns the number of characters of fragments to consider for highlighting

# Description

    int SolrQuery::getHighlightFragsize([string $field_override])

Returns the number of characters of fragments to consider for highlighting. Zero implies no fragmenting. The entire field should be used.

# Parameters

`field_override`  
The name of the field

# Return Values

Returns an integer on success or `null` if not set.
