<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/sethighlightquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setHighlightQuery

A query designated for highlighting

# Description

    SolrQuery SolrQuery::setHighlightQuery(string $q)

A query to use for highlighting and which will be set as the value of the Solr `hl.q` parameter. This parameter allows one to highlight different terms or fields than those being used to retrieve documents.

Default value when not set: the value of the request's `q` parameter.

See the [Highlighting](https://solr.apache.org/guide/solr/latest/query-guide/highlighting.html) section for more details about the Solr `hl.q` parameter.

# Parameters

`q`  
Highlight Query.

# Return Values

Returns the current `SolrQuery` object.

# See Also

SolrQuery::getHighlightQuery

SolrQuery::setHighlightFields

SolrQuery::getHighlightFields
