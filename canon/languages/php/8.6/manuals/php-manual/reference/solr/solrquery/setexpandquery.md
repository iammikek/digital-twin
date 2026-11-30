<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/setexpandquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setExpandQuery

Sets the expand.q parameter

# Description

    SolrQuery SolrQuery::setExpandQuery(string $q)

Sets the expand.q parameter.

Overrides the main q parameter, determines which documents to include in the main group.

# Parameters

`q`  

# Return Values

`SolrQuery`

# See Also

SolrQuery::setExpand

SolrQuery::addExpandSortField

SolrQuery::removeExpandSortField

SolrQuery::setExpandRows

SolrQuery::addExpandFilterQuery

SolrQuery::removeExpandFilterQuery
