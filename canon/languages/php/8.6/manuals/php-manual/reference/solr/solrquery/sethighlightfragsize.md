<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/sethighlightfragsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setHighlightFragsize

The size of fragments to consider for highlighting

# Description

    SolrQuery SolrQuery::setHighlightFragsize(int $size, [string $field_override])

Sets the size, in characters, of fragments to consider for highlighting. "0" indicates that the whole field value should be used (no fragmenting).

# Parameters

`size`  
The size, in characters, of fragments to consider for highlighting

`field_override`  
The name of the field.

# Return Values

Returns the current SolrQuery object, if the return value is used.
