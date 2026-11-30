<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/sethighlightregexslop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setHighlightRegexSlop

Sets the factor by which the regex fragmenter can stray from the ideal fragment size

# Description

    SolrQuery SolrQuery::setHighlightRegexSlop(float $factor)

The factor by which the regex fragmenter can stray from the ideal fragment size ( specfied by SolrQuery::setHighlightFragsize )to accommodate the regular expression

# Parameters

`factor`  
The factor by which the regex fragmenter can stray from the ideal fragment size

# Return Values

Returns the current SolrQuery object, if the return value is used.
