<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/gethighlightquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getHighlightQuery

Return the highlight query

# Description

    string SolrQuery::getHighlightQuery()

Returns previously set highlight query from the `hl.q` parameter. This parameter allows you to highlight different terms or fields than those being used to retrieve documents. See the [Highlighting](https://solr.apache.org/guide/solr/latest/query-guide/highlighting.html) section for more details.

# Parameters

# Return Values

Returns a string that contains the highlight query of the current `SolrQuery`, or `null` if highlight query is not set.

# See Also

SolrQuery::setHighlightQuery

SolrQuery::getHighlightFields

SolrQuery::setHighlightFields
