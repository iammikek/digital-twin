<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/sethighlightformatter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setHighlightFormatter

Specify a formatter for the highlight output

# Description

    SolrQuery SolrQuery::setHighlightFormatter(string $formatter, [string $field_override])

Specify a formatter for the highlight output.

# Parameters

`formatter`  
Currently the only legal value is "simple"

`field_override`  
The name of the field.

# Return Values

Returns an instance of `SolrQuery`.
